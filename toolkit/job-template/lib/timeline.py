# Helpers for build/edit.py: read narration cues so every footage key is expressed in narration time.
#   S('name') / E('name')  start / end of a segment on the final timeline
#   W('word', 'segment', n=1, end=False, exact=False)  time of the n-th word starting with 'word' inside a segment;
#       exact=True matches the whole word, so 'No' never lands on 'Now'. A prefix match on a longer word stops the
#       build (exit 1, L57): write the whole word as the speech-to-text wrote it, or pass exact=True. A cue the
#       speech-to-text split in two or three words ('DataHub' heard as 'Data Hub') matches those words joined, exactly,
#       and counts once.
#   mono(keys, clip)  the keys in time order; a key not later than the one before it stops the build (exit 1, L57),
#       because dropping it moves the footage: fix or delete that key in build/edit.py.
#   USED  every W() call so far -> (first, last) index of its words in C['words'], for lib/fit_report.py's cue map
import json, os, re, sys
from common import JOB
C = json.load(open(os.path.join(JOB, 'build', 'cues.json')))
SEG = {s['name']: s for s in C['segments']}
_norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
def S(n): return SEG[n]['t0']
def E(n): return SEG[n]['t1']
USED = {}
def _run(i, k, exact):
    # last index of a match starting at word i: the word itself, or it and up to two more words of its segment
    # joined into exactly the cue; None for no match
    ws = C['words']; v = _norm(ws[i]['w'])
    if not v: return None
    if (v == k) if exact else v.startswith(k): return i
    for j in range(i + 1, min(i + 3, len(ws))):
        if ws[j]['seg'] != ws[i]['seg'] or not k.startswith(v): return None
        v += _norm(ws[j]['w'])
        if v == k: return j
    return None
def W(word, seg=None, n=1, end=False, exact=False):
    c, k, past = 0, _norm(word), -1
    for i, x in enumerate(C['words']):
        if i <= past or (seg is not None and x['seg'] != seg): continue
        j = _run(i, k, exact)
        if j is None: continue
        c += 1; past = j
        if c == n:
            v = ''.join(_norm(w['w']) for w in C['words'][i:j + 1])
            if len(v) > len(k):
                sys.exit("STOP cue %r in %s matched %r at %.2f s, a longer word: write the whole word (%r), or pass "
                         "exact=True (in story.js { exact: true }) (L57)" % (word, seg, x['w'], x['t'], x['w'].strip('.,;:!?"\'()')))
            USED[(word, seg, n, end, exact)] = (i, j)
            return C['words'][j]['e'] if end else x['t']
    raise KeyError('cue word not found: %r in segment %r (#%d)' % (word, seg, n))
def mono(keys, clip=''):
    # a key that would run backwards in timeline time (an out-of-order pair snaps the picture for a frame) stops the
    # build: dropping it, as this did before, let the footage drift, since it usually means W() matched an earlier,
    # more generic word (L57)
    out, bad = [], []
    for k in keys:
        if not out or k[0] > out[-1][0] + 1e-3: out.append(k)
        else: bad.append('STOP %s: key (t=%.2f, rec=%.1f) is not later than the key before it (t=%.2f); check its cue word, '
                         'then fix or delete the key in build/edit.py (L57)' % (clip, k[0], k[1], out[-1][0]))
    if bad: sys.exit('\n'.join(bad))
    return out
def interp(keys, t):
    if t <= keys[0][0]: return keys[0][1]
    for (a, x), (b, y) in zip(keys, keys[1:]):
        if t <= b: return x + (y - x) * (t - a) / (b - a) if b > a else y
    return keys[-1][1]
