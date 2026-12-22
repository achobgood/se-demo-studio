# Captions and player: out/<name>.srt and .vtt from the final word timings (words corrected to the script text),
# and player.html with chapter chips and a clickable narration list (chapters come from script/segments.json).
# usage: python3 lib/deliver.py <video filename inside out/>
import base64, difflib, html, json, os, re, sys
from common import job_config
from speech import paragraphs
video = sys.argv[1]; base = video.rsplit('.', 1)[0]
C = json.load(open('build/cues.json')); cfg = job_config(); paras = paragraphs()
stoks = [w for p in paras for w in p.split()]; wtoks = [x['w'] for x in C['words']]
n = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
sm = difflib.SequenceMatcher(a=[n(x) for x in stoks], b=[n(x) for x in wtoks], autojunk=False)
timed = [None] * len(stoks)
for op, a1, a2, b1, b2 in sm.get_opcodes():
    if op == 'equal':
        for k in range(a2 - a1): timed[a1 + k] = (C['words'][b1 + k]['t'], C['words'][b1 + k]['e'])
    elif b2 > b1:
        t0, t1 = C['words'][b1]['t'], C['words'][b2 - 1]['e']
        for k in range(a2 - a1): timed[a1 + k] = (t0 + (t1 - t0) * k / max(1, a2 - a1), t0 + (t1 - t0) * (k + 1) / max(1, a2 - a1))
for i in range(len(timed)):
    if timed[i] is None: timed[i] = (timed[i - 1][1],) * 2 if i else (0, .3)   # a word the take's transcript lacks: just after the one before
def fmt(t, sep=','):
    ms = int(round(t * 1000)); return '%02d:%02d:%02d%s%03d' % (ms // 3600000, ms // 60000 % 60, ms // 1000 % 60, sep, ms % 1000)
groups, cur = [], []
for i, w in enumerate(stoks):
    cur.append(i); line = ' '.join(stoks[j] for j in cur)
    if re.search(r'[.?!]$', w) or len(line) > 74 or (len(line) > 40 and re.search(r'[,;:]$', w)): groups.append(cur); cur = []
if cur: groups.append(cur)
CUE = [(timed[g[0]][0], timed[g[-1]][1], ' '.join(stoks[j] for j in g)) for g in groups]; CALL = set()
# A recorded call (optional): its caption lines with speaker labels, from lib/call_lines.py (build/call_lines.json,
# labels in build/call_place.json), merged in time order with the narration's.
if os.path.exists('build/call_lines.json'):
    lab = {'agent': 'AI Agent', 'caller': 'Caller'}
    if os.path.exists('build/call_place.json'): lab.update(json.load(open('build/call_place.json')).get('labels') or {})
    for t0, t1, spk, text in json.load(open('build/call_lines.json')): CUE.append((t0, max(t1, t0 + .8), '%s: %s' % (lab.get(spk, spk), text))); CALL.add(CUE[-1])
    CUE.sort()
# A narration caption stays up 0.7 s past its last word (at least 0.8 s in all), but clears before the next caption;
# it leaves before its own last word ends only where the speech-to-text timed the next sentence as starting by then.
# Call lines keep their times: two people can talk at once.
CUE = [c if c in CALL else (c[0], max(c[1], min(max(c[1] + .7, c[0] + .8), CUE[i + 1][0] - .04 if i + 1 < len(CUE) else C['total'])), c[2]) for i, c in enumerate(CUE)]
CUE = [(c[0], min(c[1], n[0]), c[2]) if n and not {c, n} & CALL else c for c, n in zip(CUE, CUE[1:] + [None])]
srt, vtt = [], ['WEBVTT', '']
for k, (t0, t1, words) in enumerate(CUE, 1):
    if len(words) > 42:
        cut = words.rfind(' ', 0, len(words) // 2 + 8); words = words[:cut] + '\n' + words[cut + 1:]
    srt.append('%d\n%s --> %s\n%s\n' % (k, fmt(t0), fmt(t1), words)); vtt += ['%s --> %s' % (fmt(t0, '.'), fmt(t1, '.')), words, '']
open('out/%s.srt' % base, 'w').write('\n'.join(srt)); open('out/%s.vtt' % base, 'w').write('\n'.join(vtt))
segs = C['segments']; assert len(segs) == len(paras), (len(segs), len(paras))
items, chaps, last = [], [], None
for s, p in zip(segs, paras):
    ch = s.get('chapter') or s['name']
    if ch != last: chaps.append((s['t0'], ch)); last = ch
    items.append((s['t0'], ch, p))
mm = lambda t: '%d:%02d' % (int(t // 60), int(t % 60))
chap_html = ''.join('<button class="chip" data-t="%.2f">%s<span>%s</span></button>' % (t, html.escape(c), mm(t)) for t, c in chaps)
list_html = ''.join('<li><button data-t="%.2f"><span class="t">%s</span><span class="b"><em>%s</em>%s</span></button></li>' % (t, mm(t), html.escape(c), html.escape(p)) for t, c, p in items)
page = (open('lib/player_template.html').read().replace('{{TITLE}}', html.escape(cfg.get('title', 'Demo')))
        .replace('{{VIDEO}}', 'out/' + video)
        # captions inline: Chrome will not load a .vtt file next to a page opened from disk
        .replace('{{VTT}}', 'data:text/vtt;base64,' + base64.b64encode('\n'.join(vtt).encode()).decode())
        .replace('{{CHAPTERS}}', chap_html).replace('{{LIST}}', list_html))
open('player.html', 'w').write(page); print('captions', len(CUE), 'cues; player.html with', len(chaps), 'chapters')
