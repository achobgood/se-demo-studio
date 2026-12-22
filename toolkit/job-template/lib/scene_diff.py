# After a small change to a finished video (references/SMALL_CHANGE.md): does every other scene still look the same?
# Compares two finished videos scene by scene, each scene measured from its own start, so one that only starts earlier
# or later is the same. A scene is one segment of build/cues.json, from its first word to the next segment's.
#   same       no difference found
#   ASKED      named with --changed; looks different, or the same when only its words changed
#   NOT ASKED  looks different, or runs a different length, and was not named. Exit 1 on any.
# It looks twice a second at the average grey of 48 px squares, so it can miss something shown for less than half a
# second, one changed digit, or a blur that is gone from small text: look at every REDACT row yourself. It compares
# pictures only: lib/final_check.py checks the words and captions.
# usage: python3 lib/scene_diff.py OLD.mp4 OLD_cues.json NEW.mp4 --changed SEGMENT [--changed SEGMENT ...]
#        (the new video's times come from build/cues.json; pictures of each difference go to review/scene_diff/)
#        python3 lib/scene_diff.py --gap OLD_cues.json SEGMENT
#        (before the render, when a line's length changed: the "gap" that moves later scenes by a whole number of frames.
#        Otherwise every zoom after it is drawn part of a frame apart in the two videos, and is reported.)
import concurrent.futures, glob, json, os, subprocess, sys

FPS, STEP = 30, 15                          # look at every 15th frame
W, H, T = 320, 176, 8                       # small grey frames (a little squashed, so whole squares cover them), 8 px squares
LIMIT = 4                                   # how far a square's average grey may move (0 to 255) before it counts;
                                            # encoding the same film twice moved it by 1.3 at most
DIR = 'review/scene_diff'
clock = lambda t: '%d:%04.1f' % (int(round(t, 1) // 60), round(t, 1) % 60)

# ---------- decisions (tested by scripts/test-gates.sh) ----------
def spans(C):
    """{segment: (first frame, frames)}: each scene runs to the next one's start, the last to the end of the video."""
    s = C['segments']; at = [x['t0'] for x in s] + [C['total']]
    return {x['name']: (round(at[i] * FPS), round((at[i + 1] - at[i]) * FPS)) for i, x in enumerate(s)}

def pairs(old, new):
    """{segment: [(old frame, new frame)]} for the scenes in both videos."""
    a, b = spans(old), spans(new)           # the last frame is left out: rounding can put it in the next scene
    return {n: [(a[n][0] + i, b[n][0] + i) for i in range(0, max(1, min(a[n][1], b[n][1]) - 1), STEP)] for n in b if n in a}

def diff(a, b):
    """The largest change in average grey of any square."""
    if a == b: return 0
    worst = 0
    for y in range(0, H - T + 1, T):
        sums = [0] * (W // T)
        for r in range(y, y + T):
            ra, rb = a[r * W:r * W + W], b[r * W:r * W + W]
            if ra != rb:
                d = list(map(abs, map(int.__sub__, ra, rb)))
                for c in range(W // T): sums[c] += sum(d[c * T:c * T + T])
        worst = max(worst, max(sums))
    return worst / (T * T)

def part_frames(old, new):
    """[(segment, frames)] for the scenes that start a whole number of frames plus a part later or earlier than before."""
    was = {x['name']: x['t0'] for x in old['segments']}
    move = [(x['name'], (x['t0'] - was[x['name']]) * FPS) for x in new['segments'] if x['name'] in was]
    return [(n, m) for n, m in move if abs(m - round(m)) > .05]

def whole_gap(old, new, name, gap):
    """The gap for a changed segment that moves the scenes after it by a whole number of frames, never a shorter one."""
    names = [x['name'] for x in new['segments']]; nxt = names[names.index(name) + 1:][:1]
    m = dict(part_frames(old, new)).get(nxt[0]) if nxt else None
    return gap if m is None else round(gap + (-m % 1) / FPS, 4)

def compare(old, new, old_frame, new_frame):
    """[(segment, note, [(old seconds, new seconds, how different)])] in the new video's order, then scenes that are gone."""
    a, b = spans(old), spans(new); P = pairs(old, new); rows = []
    for n in b:
        if n not in a: rows.append((n, 'new scene', [])); continue
        d = b[n][1] - a[n][1]; note = '%+.1f s' % (d / FPS) if abs(d) > 2 else ''; hits = []
        for ko, kn in P[n]:
            fo = old_frame(ko); v = diff(fo, new_frame(kn))
            if v > LIMIT: v = min([v] + [diff(fo, f) for f in (new_frame(kn - 1), new_frame(kn + 1)) if f])   # a frame early or late
            if v > LIMIT: hits.append((ko / FPS, kn / FPS, v))
        rows.append((n, note, hits))
    return rows + [(n, 'scene is gone', []) for n in a if n not in b]

def report(rows, changed):
    bad = 0
    for n, note, hits in rows:
        what = ', '.join(filter(None, [note, 'looks different at ' + ', '.join(clock(h[1]) for h in hits[:4]) + (' and %d more' % (len(hits) - 4) if len(hits) > 4 else '') if hits else '']))
        if n in changed: print('ASKED      %s: %s' % (n, what or 'the picture looks the same'))
        elif what: bad += 1; print('NOT ASKED  %s: %s' % (n, what))
        else: print('same       %s' % n)
    print('%d scene%s changed that %s not asked for' % (bad, '' if bad == 1 else 's', 'was' if bad == 1 else 'were'))
    return 1 if bad else 0

# ---------- the videos ----------
def frames(video, want):
    """{frame number: small grey frame} for the frames in want."""
    from common import FF
    p = subprocess.Popen([FF, '-nostdin', '-loglevel', 'error', '-i', video, '-map', '0:v:0', '-vf', 'scale=%d:%d:flags=area,format=gray' % (W, H), '-fps_mode', 'passthrough', '-f', 'rawvideo', 'pipe:1'], stdout=subprocess.PIPE)
    got, k = {}, 0
    while len(b := p.stdout.read(W * H)) == W * H:
        if k in want: got[k] = b
        k += 1
    if p.wait() or not got: sys.exit('scene_diff.py: %s does not play to the end' % video)
    return got

def main():
    USE = 'usage: python3 lib/scene_diff.py OLD.mp4 OLD_cues.json NEW.mp4 --changed SEGMENT [--changed SEGMENT ...]'
    rest, files, changed = sys.argv[1:], [], []
    if rest[:1] == ['--gap'] and len(rest) == 3:
        g = {x['name']: x.get('gap', .8) for x in json.load(open('script/segments.json'))['segments']}
        if rest[2] not in g: sys.exit('scene_diff.py: no segment named %s' % rest[2])
        want = whole_gap(json.load(open(rest[1])), json.load(open('build/cues.json')), rest[2], g[rest[2]])
        print('gap of %s: %s is right as it is' % (rest[2], want) if want == g[rest[2]] else 'set the gap of %s in script/segments.json to %s (now %s), then run lib/build_voice.py again' % (rest[2], want, g[rest[2]])); return
    while rest:
        a = rest.pop(0)
        if a == '--changed' and rest: changed.append(rest.pop(0))
        else: files.append(a)
    if len(files) != 3 or not changed: sys.exit(USE)
    for f in files:
        if not os.path.exists(f): sys.exit('scene_diff.py: %s does not exist. %s' % (f, USE))
    from common import run_ff
    video, old, video2 = files; old = json.load(open(old)); new = json.load(open('build/cues.json'))
    known = {s['name'] for s in old['segments'] + new['segments']}
    if set(changed) - known: sys.exit('scene_diff.py: no segment named %s. Segments: %s' % (', '.join(sorted(set(changed) - known)), ', '.join(s['name'] for s in new['segments'])))
    P = [p for ps in pairs(old, new).values() for p in ps]
    with concurrent.futures.ThreadPoolExecutor(2) as ex:
        A, B = ex.map(frames, (video, video2), ({a for a, _ in P}, {b + i for _, b in P for i in (-1, 0, 1)}))
    lost = [k for k, F in [(a, A) for a, _ in P] + [(b, B) for _, b in P] if k not in F]
    if lost: sys.exit('scene_diff.py: a video is shorter than its cues say (no frame at %s). Is that the cues file of that video?' % clock(min(lost) / FPS))
    rows = compare(old, new, A.get, B.get)
    os.makedirs(DIR, exist_ok=True)
    for f in glob.glob(DIR + '/*.jpg'): os.remove(f)
    for n, _, hits in rows:                 # old on the left, new on the right, at the scene's largest difference
        if hits:
            a, b, _ = max(hits, key=lambda h: h[2])
            run_ff(['-ss', '%.3f' % a, '-i', video, '-ss', '%.3f' % b, '-i', video2, '-filter_complex', '[0:v]scale=960:-1[a];[1:v]scale=960:-1[b];[a][b]hstack', '-frames:v', '1', '%s/%s.jpg' % (DIR, n)], check=False)
    code = report(rows, changed)
    part = part_frames(old, new)
    if code and part: print('NOTE scenes from %s on start %.2f frames later, not a whole number, so zooms in them differ slightly: set the gap with --gap and render again' % part[0])
    if any(r[2] for r in rows): print('pictures, old on the left: %s/<segment>.jpg' % DIR)
    sys.exit(code)

if __name__ == '__main__': main()
