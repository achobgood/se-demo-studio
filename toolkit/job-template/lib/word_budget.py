# Word budget, before voicing: does each paragraph of script/speech.txt fit the footage that plays under it?
# Each segment in script/segments.json that plays over footage lists its takes: "takes": ["t6"] for a whole take, or
# [["t6", 11.8, 63.5]] for a span in recording seconds (rec.js prints them as MARK lines). A whole take runs from its
# first frame to its "end" mark in capture/rec/<take>/log.json, not to its last frame: frames arrive only when the
# page changes, so the last frame can come many seconds before the end. Budget = usable seconds x spoken words per
# second (default 2.5, about 150 a minute). OVER: the words outrun the footage and the picture would hold still, so
# cut words or plan more footage. ROOM: footage with no words over it; add words, a labeled speed-up, or a cut.
# usage: python3 lib/word_budget.py [--wps 2.5]   (from the job folder) -> one line per segment; exit 1 on any OVER
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from speech import segments, paragraphs, tokens

def take_span(take):
    L = json.load(open(os.path.join('capture', 'rec', take, 'log.json')))
    f0 = L['frames'][0]['t']; end = [m['t'] for m in L.get('marks', []) if m.get('k') == 'end']
    if end: return end[-1] - f0, ''
    return L['frames'][-1]['t'] - f0, ' (no end mark: measured to the last frame, which can be early)'

if __name__ == '__main__':
    wps = float(sys.argv[sys.argv.index('--wps') + 1]) if '--wps' in sys.argv else 2.5
    d, segs = segments(); paras = paragraphs(written=False); over = listed = 0
    print('segment          words  footage s  budget  verdict   (%.1f spoken words per second)' % wps)
    for s, p in zip(segs, paras):
        n = len(tokens(p))
        if not s.get('takes'):
            print('%-16s %5d  %9s  %6s  no takes listed' % (s['name'], n, '', '')); continue
        listed += 1; secs, notes = 0.0, ''
        for t in s['takes']:
            if isinstance(t, str): x, note = take_span(t); secs += x; notes += note
            else: secs += t[2] - t[1]
        budget = secs * wps
        verdict = 'OVER by %d words (%.1f s of still picture)' % (n - budget, (n - budget) / wps) if n > budget else \
                  'ROOM for %d words (%.1f s with no words)' % (budget - n, (budget - n) / wps) if n < 0.6 * budget else 'fits'
        over += n > budget
        print('%-16s %5d  %9.1f  %6d  %s%s' % (s['name'], n, secs, budget, verdict, notes))
    if not listed:
        print('no segment in script/segments.json lists its takes: add "takes" to each segment that plays over footage')
        sys.exit(1)
    print('%d segment%s OVER%s' % (over, '' if over == 1 else 's', ': fit each one before voicing' if over else ''))
    sys.exit(1 if over else 0)
