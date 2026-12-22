# Check the finished video file itself, before FINAL READY. One line per check: PASS, FAIL, LOOK (a person decides) or
# NOT CHECKED (never counts as a pass), and review/final_check/report.html with pictures. Exit 1 on any FAIL.
#   shape     plays to the end; 1920x1080, 30 frames a second, as long as build/cues.json says, -16 LUFS within 1
#   words     every word of script/speech.txt is heard in the video's own sound (Whisper on 28 s pieces, $0.0002 to
#             $0.0009 each, inside the job's cap; a piece already heard is not paid for again)
#   jumps     single-frame jumps in drawn scenes, with the frames around each: planned ones look the same, so only LOOK;
#             it compares 120 px squares, so a thin line or a few words changing at once can be missed
#   codes     a scan code on screen holds the address in job.json "scan_code" (a string or a list); it is not opened
#   captions  out/<name>.srt has the script's words exactly, and no caption runs into the next
# usage: python3 lib/final_check.py out/<name>.mp4 [--no-listen] [--drawn 12.5-40 ...] [--cut 20.1 ...]
#   --drawn and --cut (seconds) are for a film whose scenes are not in build/stages.js: the drawn stretches, and the
#   planned cuts inside them.
import base64, concurrent.futures, difflib, glob, hashlib, html, json, os, re, shutil, subprocess, sys, tempfile
from common import FF, FFPROBE, check_budget, job_config, log_cost, post, run_ff
from speech import paragraphs, tokens

DIR = 'review/final_check'; MODEL = 'openai/whisper-large-v3'; PIECE, STEP = 28, 26
W, H, T = 160, 90, 10                       # small grey frames, judged in 10 px squares
clock = lambda t: '%d:%04.1f' % (int(round(t, 1) // 60), round(t, 1) % 60)

# ---------- decisions (plain data in, verdicts out; tested by scripts/test-gates.sh) ----------
def script_times(words):
    """The script's words with the second each is spoken, from the voice's word times (build/cues.json words)."""
    script = [t for p in paragraphs() for t in tokens(p)]; said = [(t, w['t'], w['e']) for w in words for t in tokens(w['w'])]
    at = [None] * len(script)
    for op, a1, a2, b1, b2 in difflib.SequenceMatcher(a=script, b=[s[0] for s in said], autojunk=False).get_opcodes():
        for k in range(a1, a2):
            if b2 > b1: s = said[min(b2 - 1, b1 + (k - a1) * (b2 - b1) // (a2 - a1))]; at[k] = (s[1], s[2])
    for k in range(len(at)): at[k] = at[k] or (at[k - 1] if k else (0, 0))
    return [(w, *t) for w, t in zip(script, at)]

def missing(script, heard):
    """Runs of script words not heard near their time: [(from, to, words, what was heard there)]."""
    near, runs = {}, []
    for w, t in heard: near.setdefault(w, []).append(t)
    miss = [not any(a - 1.5 <= t <= b + 1.5 for t in near.get(w, [])) for w, a, b in script]
    for k, m in enumerate(miss):
        if m and k and miss[k - 1]: runs[-1].append(k)
        elif m: runs.append([k])
    out = []
    for r in runs:
        a, b = script[r[0]][1], script[r[-1]][2]; words = [script[k][0] for k in r]
        known = [script[k] for k in range(max(0, r[0] - 6), min(len(script), r[-1] + 7)) if not miss[k]]
        got = []                            # pieces overlap by 2 s, so one word can be heard twice
        for w, t in sorted(heard, key=lambda x: x[1]):
            if a - .5 <= t <= b + .5 and w not in got and not any(w == q and x - .7 <= t <= y + .7 for q, x, y in known): got.append(w)
        if ''.join(got) != ''.join(words): out.append((a, b, words, got))
    return out

def words_verdict(script, heard):
    fails, looks = [], []
    for a, b, words, got in missing(script, heard):
        if len(words) > 3 or (not got and len(words) > 1): fails.append('%s "%s": %s' % (clock(a), ' '.join(words[:12]) + (' ...' if len(words) > 12 else ''), 'heard as "%s"' % ' '.join(got[:12]) if got else 'nothing heard'))
        else: looks.append('%s "%s" %s' % (clock(a), ' '.join(words), 'heard as "%s"' % ' '.join(got) if got else 'not heard: listen'))
    n = len(script) - sum(len(m[2]) for m in missing(script, heard))
    return ('FAIL' if fails else 'LOOK' if looks else 'PASS'), '%d of %d script words heard' % (n, len(script)), fails + looks

def captions_verdict(srt, paras, calls=(), length=None):
    """calls: the caption texts that come from a recorded call; they are not in the script and may overlap."""
    sec = lambda s: sum(float(x) * k for x, k in zip(s.strip().replace(',', '.').split(':'), (3600, 60, 1)))
    cues = []
    for block in re.split(r'\n\s*\n', srt.strip()):
        rows = block.split('\n'); a, b = rows[1].split('-->'); text = ' '.join(rows[2:])
        if text not in calls: cues.append((sec(a), sec(b), text))
    bad = []; want = ' '.join(paras).split(); have = [(w, c[0]) for c in cues for w in c[2].split()]
    for op, a1, a2, b1, b2 in difflib.SequenceMatcher(a=want, b=[h[0] for h in have], autojunk=False).get_opcodes():
        if op != 'equal': bad.append('%s script "%s", caption "%s"' % (clock(have[min(b1, len(have) - 1)][1]) if have else '', ' '.join(want[a1:a2][:10]), ' '.join(h[0] for h in have[b1:b2][:10])))
    bad += ['%s runs into the next caption' % clock(a[0]) for a, b in zip(cues, cues[1:]) if a[1] > b[0] + .001]
    if length and cues and cues[-1][1] > length + .1: bad.append('the last caption ends after the video')
    return ('FAIL' if bad else 'PASS'), '%d captions, %d words against %d in the script' % (len(cues), len(have), len(want)), bad

def codes_verdict(found, wanted):
    """found: {content: [seconds]}."""
    seen = ['%s to %s %s' % (clock(min(t)), clock(max(t)), c) for c, t in found.items()]
    if not wanted: return ('LOOK' if found else 'PASS'), 'a code that job.json "scan_code" does not list' if found else 'no code on screen, none listed', seen
    bad = ['not found on screen: ' + w for w in wanted if w not in found] + ['not listed: ' + s for s, c in zip(seen, found) if c not in wanted]
    return ('FAIL' if bad else 'PASS'), '%d listed, %d read' % (len(wanted), len(found)), bad or seen

class Jumps:
    """Feed small grey frames in order; hits are frames where a square changes far more than just before and after,
    or changes for one frame and goes back."""
    def __init__(self): self.f, self.d, self.hits = [], [], {}   # hits: {frame: how strong}
    @staticmethod
    def diff(a, b):
        out = [0] * ((W // T) * (H // T))
        for y in range(H):
            ra, rb = a[y * W:y * W + W], b[y * W:y * W + W]
            if ra != rb:
                for c in range(W // T):
                    p, q = ra[c * T:c * T + T], rb[c * T:c * T + T]
                    if p != q: out[y // T * (W // T) + c] += sum(map(abs, map(int.__sub__, p, q)))
        return [v / (T * T) for v in out]
    def feed(self, k, frame):
        if self.f and self.f[-1][0] != k - 1: self.end()
        if not self.f: self.f = [(k - 3 + i, frame) for i in range(3)]; self.d = [[0] * ((W // T) * (H // T))] * 2   # as if still before the first
        self.add(k, frame)
    def end(self):                          # as if still after the last
        for _ in range(3 if self.f else 0): self.add(self.f[-1][0] + 1, self.f[-1][1])
        self.f, self.d = [], []
    def add(self, k, frame):
        self.d.append(self.diff(self.f[-1][1], frame))
        self.f = self.f[-5:] + [(k, frame)]; self.d = self.d[-5:]
        if len(self.d) < 5: return
        a, b, c, d, e = self.d; at = self.f[-3][0]     # c is the change into frame at
        jump = [c[i] for i in range(len(c)) if c[i] > 10 and c[i] > 4 * max(a[i], b[i], d[i], e[i], .3)]
        if jump: self.hits[at] = max(jump); return
        flash = [i for i in range(len(c)) if c[i] > 10 and d[i] > 10]
        if flash:
            back = self.diff(self.f[-4][1], self.f[-2][1])
            flash = [c[i] for i in flash if back[i] < .35 * min(c[i], d[i])]
            if flash: self.hits[at] = max(flash)

# ---------- the checks ----------
def scenes(args):
    """Drawn stretches and the moments in them that are meant to jump: from --drawn and --cut, or from the page."""
    if args['--drawn']: return [tuple(map(float, d.split('-'))) for d in args['--drawn']], [(float(c), float(c)) for c in args['--cut']], ''
    if not os.path.exists('build/comp.html'): return [], [], 'no build/comp.html; give --drawn FROM-TO'
    r = subprocess.run(['node', 'build/render.js', 'scenes'], capture_output=True, text=True); m = re.search(r'^SCENES (.*)$', r.stdout, re.M)
    if not m: return [], [], 'build/render.js scenes did not answer; give --drawn FROM-TO: ' + (r.stderr.strip().split('\n') or [''])[0][:160]
    d = json.loads(m[1]); return [(s['from'], s['to']) for s in d], [tuple(e) for s in d for e in s['edges'] + [[s['from'], s['from']], [s['to'], s['to']]]] + [(float(c), float(c)) for c in args['--cut']], ''

def play(video, tmp, drawn, edges):
    """One pass over the file: every frame decoded and counted, the loudness, one picture a second, the jumps."""
    log = open(tmp + '/play.txt', 'w+'); j = Jumps(); n = 0; size = W * H
    p = subprocess.Popen([FF, '-nostdin', '-hide_banner', '-xerror', '-i', video, '-map', '0:v:0', '-vf', f'scale={W}:{H}:flags=area,format=gray', '-fps_mode', 'passthrough', '-f', 'rawvideo', 'pipe:1',
                          '-map', '0:v:0', '-vf', 'fps=1', '-q:v', '3', tmp + '/s_%05d.jpg', '-map', '0:a:0?', '-af', 'ebur128', '-f', 'null', '-'], stdout=subprocess.PIPE, stderr=log)
    while len(b := p.stdout.read(size)) == size:
        if any(a <= n / 30 <= z for a, z in drawn): j.feed(n, b)
        n += 1
    j.end(); code = p.wait(); log.seek(0); text = log.read(); loud = re.findall(r'^\s+I:\s+(-?[\d.]+|-inf) LUFS', text, re.M)
    hits = [(k / 30, v) for k, v in j.hits.items() if not any(a - .1 <= k / 30 <= z + .1 for a, z in edges)]; groups = []
    for h in hits:
        if groups and h[0] - groups[-1][-1][0] < .5: groups[-1].append(h)
        else: groups.append([h])
    errors = [l for l in text.split('\n') if re.search(r'error|invalid|corrupt|moov', l, re.I)]
    return n, code, errors, float(loud[-1]) if loud else None, groups

def shape(video, frames, code, errors, loud, total):
    d = json.loads(subprocess.run([FFPROBE, '-v', 'error', '-show_streams', '-show_format', '-of', 'json', video], capture_output=True, text=True).stdout or '{}'); st = d.get('streams', [])
    v = next((s for s in st if s['codec_type'] == 'video'), {}); a = next((s for s in st if s['codec_type'] == 'audio'), {}); bad = []
    if code or not frames: bad.append('does not play to the end: ' + (errors[-1][:160] if errors else 'the player stopped'))
    if (v.get('width'), v.get('height')) != (1920, 1080): bad.append('size %s x %s, not 1920 x 1080' % (v.get('width'), v.get('height')))
    up, down = map(int, v.get('avg_frame_rate', '0/1').split('/')); rate = up / down if down else 0
    if abs(rate - 30) > .01: bad.append('%.2f frames a second, not 30' % rate)
    if abs(frames / 30 - total) > .1: bad.append('%.2f s of picture, the plan is %.2f s' % (frames / 30, total))
    if not a: bad.append('no sound')
    elif abs(float(a.get('duration', 0)) - total) > .1: bad.append('%.2f s of sound, the plan is %.2f s' % (float(a.get('duration', 0)), total))
    if a and (loud is None or abs(loud + 16) > 1): bad.append('loudness %s LUFS, not within 1 of -16' % loud)
    return ('FAIL' if bad else 'PASS'), '%s x %s, %d frames, %.2f s, %s LUFS' % (v.get('width'), v.get('height'), frames, frames / 30, loud), bad

def listen(video, tmp, words, total):
    script = script_times(words); paid = []
    def hear(a, d):
        wav = '%s/p_%.2f.wav' % (tmp, a); run_ff(['-ss', '%.2f' % a, '-t', '%.2f' % d, '-i', video, '-vn', '-ac', '1', '-ar', '16000', wav])
        data = open(wav, 'rb').read(); kept = '%s/heard_%s.json' % (DIR, hashlib.md5(data).hexdigest()[:16])
        if not os.path.exists(kept):
            r = post('/audio/transcriptions', {'model': MODEL, 'input_audio': {'data': base64.b64encode(data).decode(), 'format': 'wav'}, 'response_format': 'verbose_json', 'timestamp_granularities': ['word', 'segment'], 'language': 'en'}, timeout=120, raw=True)
            got = json.loads(r.read()); paid.append((got.get('usage') or {}).get('cost') or 0); log_cost(MODEL, 'final check %s at %.0f s' % (os.path.basename(video), a), paid[-1], r.headers.get('X-Generation-Id')); json.dump(got.get('words', []), open(kept, 'w'))
        return [(t, a + (w['start'] + w['end']) / 2) for w in json.load(open(kept)) for t in tokens(w['word'])]
    def many(pieces):
        check_budget(.001 * len(pieces))
        with concurrent.futures.ThreadPoolExecutor(5) as ex: return [w for ws in ex.map(lambda p: hear(*p), pieces) for w in ws]
    try:
        heard = many([(s, min(PIECE, total - s)) for s in range(0, int(total) + 1, STEP) if total - s > 1])
        # a passage nobody heard is sent once more on its own: the listener can skip words that are there
        again = [(max(0, a - 3), b - a + 6) for a, b, ws, got in missing(script, heard) if (len(ws) > 3 or not got) and b - a < PIECE][:6]
        if again: heard += many(again)
    except SystemExit as e: return 'NOT CHECKED', str(e)[:200], []
    except Exception as e: return 'NOT CHECKED', 'the listening service did not answer: %s' % str(e)[:160], []
    v, head, rows = words_verdict(script, heard); return v, head + (', $%.4f' % sum(paid) if paid else ', nothing paid (heard before)'), rows

def codes(tmp, wanted):
    if not shutil.which('xcrun'): return 'NOT CHECKED', 'needs a Mac with the command line tools (xcode-select --install)', []
    r = subprocess.run(['xcrun', 'swift', 'lib/scan_code.swift'] + sorted(glob.glob(tmp + '/s_*.jpg')), capture_output=True, text=True)
    if r.returncode: return 'NOT CHECKED', 'the code reader did not run: ' + (r.stderr.strip().split('\n') or [''])[-1][:160], []
    found = {}
    for l in r.stdout.splitlines(): f, c = l.split('\t', 1); found.setdefault(c, []).append(int(f[2:7]) - 1)
    return codes_verdict(found, [wanted] if isinstance(wanted, str) and wanted else list(wanted or []))

def captions(video, total):
    srt = 'out/%s.srt' % os.path.basename(video).rsplit('.', 1)[0]
    if not os.path.exists(srt): return 'FAIL', srt + ' is missing (python3 lib/deliver.py)', []
    calls = set()
    if os.path.exists('build/call_lines.json'):
        lab = {'agent': 'AI Agent', 'caller': 'Caller'}
        if os.path.exists('build/call_place.json'): lab.update(json.load(open('build/call_place.json')).get('labels') or {})
        calls = {'%s: %s' % (lab.get(k, k), x) for _, _, k, x in json.load(open('build/call_lines.json'))}
    return captions_verdict(open(srt).read(), paragraphs(), calls, total)

def main():
    args = {'--drawn': [], '--cut': []}; rest = sys.argv[1:]; video = None; ears = True
    while rest:
        a = rest.pop(0)
        if a in args and rest: args[a].append(rest.pop(0))
        elif a == '--no-listen': ears = False
        elif video is None and os.path.exists(a): video = a
        else: sys.exit('final_check.py: %s is not a file or an option. usage: python3 lib/final_check.py out/<name>.mp4 [--no-listen] [--drawn FROM-TO ...] [--cut T ...]' % a)
    if not video: sys.exit('usage: python3 lib/final_check.py out/<name>.mp4 [--no-listen] [--drawn FROM-TO ...] [--cut T ...]')
    os.makedirs(DIR, exist_ok=True); tmp = tempfile.mkdtemp(); C = json.load(open('build/cues.json')); total = C['total']
    for f in glob.glob(DIR + '/jump_*.jpg'): os.remove(f)
    with concurrent.futures.ThreadPoolExecutor(3) as ex:
        ear = ex.submit(listen, video, tmp, C['words'], total) if ears else None
        drawn, edges, why = scenes(args); n, code, errors, loud, groups = play(video, tmp, drawn, edges)
        rows = [('shape', *shape(video, n, code, errors, loud, total)), ('words', *(ear.result() if ear else ('NOT CHECKED', '--no-listen', [])))]
        pic = lambda t: '%s/jump_%06.2f.jpg' % (DIR, t); looks = []
        for g in groups:                    # the frame before, at and after each of its three strongest jumps
            best = sorted(t for t, v in sorted(g, key=lambda h: -h[1])[:3])
            looks.append((clock(g[0][0]) + (' (%d frames to %s)' % (len(g), clock(g[-1][0])) if len(g) > 1 else ''), best))
        list(ex.map(lambda t: run_ff(['-ss', '%.3f' % max(0, t - 1 / 30 - .005), '-i', video, '-frames:v', '1', '-vf', 'scale=800:-1,tile=3x1', pic(t)], check=False), [t for _, b in looks for t in b]))
    secs = sum(z - a for a, z in drawn)
    if why: rows.append(('jumps', 'NOT CHECKED', why, []))
    elif not looks: rows.append(('jumps', 'PASS', 'none in %.0f s of drawn scenes (a thin line or a few words changing at once can be missed)' % secs if drawn else 'no drawn scenes in this film', []))
    else: rows.append(('jumps', 'LOOK', '%d in %.0f s of drawn scenes: is each one meant?' % (len(looks), secs), ['%s  %s' % (l, ' '.join(map(pic, b))) for l, b in looks]))
    rows += [('codes', *codes(tmp, job_config().get('scan_code'))), ('captions', *captions(video, total))]; shutil.rmtree(tmp)
    page = ['<!doctype html><meta charset="utf-8"><title>Final check</title><style>body{font:16px/1.5 system-ui;margin:40px;max-width:1300px}img{width:100%%}.FAIL{color:#b00020}.PASS{color:#1b7f3b}</style><h1>%s</h1>' % html.escape(os.path.basename(video))]
    for name, verdict, head, more in rows:
        print('%-11s %-9s %s' % (verdict, name, head)); page.append('<h2 class="%s">%s: %s</h2><p>%s</p>' % (verdict.split()[0], name, verdict, html.escape(head)))
        for m in more: print('              ' + m); page.append('<p>%s</p>' % html.escape(m) + ''.join('<img src="%s">' % f for f in re.findall(r'jump_\S+\.jpg', m)))
    open(DIR + '/report.html', 'w').write('\n'.join(page)); print('report: %s/report.html' % DIR); sys.exit(1 if any(r[1] == 'FAIL' for r in rows) else 0)

if __name__ == '__main__': main()
