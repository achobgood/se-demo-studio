# Fit report: does each take's footage fit the narration over it? Run after editing build/edit.py, before
# build_clips.py. Lists every pair of keys with its slope (recording seconds per timeline second) and the words
# spoken over it, so a take that runs longer than its narration shows up here instead of after build_clips.
# A key pair whose picture holds still for over STILL timeline seconds (no new frame and no cursor move in the take,
# or a HOLD) is flagged STILL: give it a slow push-in or cursor motion. A camera key in story.js that moves over it
# also counts, and this report cannot see camera keys, so check those by eye.
# Then the cue map: every W() cue in build/edit.py and build/story.js with the sentence its word sits in now. A cue
# whose word sits in a different sentence than at the last run, while that sentence is still in the narration, is
# MOVED (a new word earlier in the segment took its count, or a line was reordered). build/cue_map.json keeps the
# last run's map, so a MOVED line prints once: fix the cue, or accept the new word, before you run it again.
# usage: python3 lib/fit_report.py [clip ...]
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'build'))
import timeline
from timeline import C
import edit
FAST, CUT = 1.5, 0.1       # slope over FAST is flagged unless a RAMPS entry covers it; spans under CUT s are cuts
STILL = 3.0                # seconds of still picture on the timeline that count as a defect
def changes(rec):          # recording seconds at which the picture changes: a new frame or a cursor move
    L = json.load(open(os.path.join('capture', 'rec', rec, 'log.json'))); f0 = L['frames'][0]['t']
    return sorted([f['t'] - f0 for f in L['frames']] + [c['t'] - f0 for c in L.get('cursor', [])])
def in_ramp(a, b): return next(((r[2:3] or [''])[0] for r in edit.RAMPS if r[0] - 1e-3 <= a and b <= r[1] + 1e-3), None)
def words(a, b): return [x['w'] for x in C['words'] if a <= x['t'] < b]
print('slope = recording seconds per timeline second: 1.0 plays as recorded, 2.0 plays twice as fast as it was '
      'recorded, 0 is a freeze. FAST = over %.1f with no RAMPS entry; RAMP = declared speed-up; HOLD = freeze; '
      'CUT = a jump between scenes (under %.1f s).' % (FAST, CUT))
pairs = fast = still = 0
for name in sys.argv[1:] or list(edit.CLIPS):
    ev = changes(edit.CLIPS[name]['rec']) if os.path.exists('capture/rec/%s/log.json' % edit.CLIPS[name]['rec']) else None
    k = edit.CLIPS[name]['keys']; print('\n%s (rec %s), %d keys' % (name, edit.CLIPS[name]['rec'], len(k)))
    print('  %-15s %-15s %6s  %-6s %s' % ('timeline s', 'recording s', 'slope', 'flag', 'narration (words: first few)'))
    for (a, x), (b, y) in zip(k, k[1:]):
        pairs += 1; d = b - a; s = (y - x) / d if d > 0 else float('inf'); r = in_ramp(a, b); w = words(a, b)
        if d < CUT: flag = 'CUT'
        elif abs(y - x) < 1e-3: flag = 'HOLD'
        elif s > FAST and r is not None: flag = 'RAMP'
        elif s > FAST: flag = 'FAST'; fast += 1
        else: flag = ''
        note = ' [%s]' % r if r and flag == 'RAMP' else ''
        print('  %6.2f-%-8.2f %6.2f-%-8.2f %6.2f  %-6s %d: %s%s' % (a, b, x, y, s, flag, len(w), ' '.join(w[:5]), note))
        if flag == 'CUT' or ev is None or y < x: continue
        pts = [x] + [e for e in ev if x < e < y] + [y]
        g = d if flag == 'HOLD' else max(q - p for p, q in zip(pts, pts[1:])) / s
        if g > STILL:
            still += 1; print('  %-31s STILL  %.1f s with no new frame or cursor move: a slow push-in or cursor motion' % ('', g))
print('\n%d key pairs checked, %d FAST%s' % (pairs, fast, ': slow the footage (more narration, a cut, a hold) or '
      'declare the stretch in RAMPS' if fast else ''))
print('%d STILL (over %.0f s of still picture)%s' % (still, STILL, ': give each a slow push-in or cursor motion, '
      'unless a camera key in story.js already moves there' if still else ''))

# ---------- cue map ----------
FROM_EDIT = set(timeline.USED)
CALL = re.compile(r"""\bW\(\s*(['"])(.+?)\1\s*(?:,\s*(?:(['"])(.*?)\3|null)\s*(?:,\s*(\{[^}]*\}|\d+)\s*(?:,\s*(true|false)\s*(?:,\s*(true|false)\s*)?)?)?)?\)""")
missing = []
if os.path.exists('build/story.js'):   # literal W() calls only; comment lines are skipped
    for line in open('build/story.js', encoding='utf-8'):
        if re.match(r'\s*//', line): continue
        for m in CALL.finditer(re.sub(r'(?<![:\'"\\\w])//.*$', '', line)):
            o = m.group(5) or ''; n = int(o) if o.isdigit() else int((re.search(r'\bn\s*:\s*(\d+)', o) or [0, 1])[1])
            flag = lambda name, pos: (m.group(pos) == 'true') if m.group(pos) else bool(re.search(r'\b%s\s*:\s*true' % name, o))
            try: timeline.W(m.group(2), m.group(4), n, flag('end', 6), flag('exact', 7))
            except KeyError as e: missing.append('story.js %s: %s' % (m.group(0), e.args[0]))
def sentence(i):
    ws = C['words']; a = b = i
    while a > 0 and ws[a - 1]['seg'] == ws[i]['seg'] and not re.search(r'[.?!]["\')]*$', ws[a - 1]['w']): a -= 1
    while b + 1 < len(ws) and ws[b + 1]['seg'] == ws[i]['seg'] and not re.search(r'[.?!]["\')]*$', ws[b]['w']): b += 1
    return ' '.join(w['w'] for w in ws[a:b + 1])
now = {}
for (w, seg, n, end, exact), (i, j) in timeline.USED.items():
    key = 'W(%r, %r%s%s%s)' % (w, seg, ', n=%d' % n if n != 1 else '', ', end' if end else '', ', exact' if exact else '')
    now[key] = {'from': 'edit.py' if (w, seg, n, end, exact) in FROM_EDIT else 'story.js', 'seg': C['words'][i]['seg'],
                'word': ' '.join(x['w'] for x in C['words'][i:j + 1]), 't': C['words'][i]['t'], 'sentence': sentence(i)}
prev = json.load(open('build/cue_map.json')) if os.path.exists('build/cue_map.json') else {}
alive = {sentence(i) for i in range(len(C['words']))}
moved = changed = 0
print('\ncue map: %d cues (%s); the sentence each word sits in now' % (len(now), 'compared with build/cue_map.json' if prev else 'no build/cue_map.json yet, nothing to compare'))
for key, v in sorted(now.items(), key=lambda kv: kv[1]['t']):
    p = prev.get(key); flag = ''
    if p and p['sentence'] != v['sentence']:
        if p['sentence'] in alive: flag = 'MOVED'; moved += 1
        else: flag = 'NEW LINE'; changed += 1
    print('  %7.2f %-8s %-9s %s -> %r in "%s"' % (v['t'], v['from'], flag, key, v['word'], v['sentence'][:90]))
    if flag == 'MOVED': print('           was in "%s"' % p['sentence'][:90])
for m in missing: print('  NOT FOUND', m)
json.dump(now, open('build/cue_map.json', 'w'), indent=1)
print('%d MOVED, %d NEW LINE (its sentence was reworded: look at it), %d not found%s' % (moved, changed, len(missing),
      '; treat MOVED as an error (PIPELINE.md, Reruns and warnings)' if moved else ''))
