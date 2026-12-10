# Word budget, before voicing: does each paragraph of script/speech.txt fit the footage that plays under it?
# Each segment in script/segments.json that plays over footage lists its takes: "takes": ["t6"] for a whole take, or
# [["t6", 11.8, 63.5]] for a span in recording seconds (rec.js prints them as MARK lines). A whole take runs from its
# first frame to its "end" mark in capture/rec/<take>/log.json, not to its last frame: frames arrive only when the
# page changes, so the last frame can come many seconds before the end. Budget = usable seconds x the chosen voice's
# own words per second, measured from its audition (--voice wav --text its script) or given as --wps; there is no
# fixed default, because voices differ. OVER: the words outrun the footage and the picture holds while the SE talks;
# a hold of a few seconds is fine, so OVER is a note unless the words run more than OVER_FAIL seconds past it.
# ROOM: footage with no words over it, a note; add words, a speed-up, or a cut if it plays as dead air.
# --accept <segment> lets one segment run over by more than OVER_FAIL after you have decided the footage will hold
# (a speed-up, a longer take); the line says it was accepted.
# Each run writes build/word_budget.json: whether it passed, on which script, segments and takes, and whether the rate
# was measured from a voice. lib/take.py makes no full voice take of script/speech.txt until a run passed on exactly
# the current files (voice_gate, L133); a run on a given rate (--wps) counts, with a note. A job whose segments list no
# takes gets a note instead.
# usage: python3 lib/word_budget.py --voice audio/audition/A1.wav --text audio/audition/sample.txt   or   --wps 2.8
#        [--accept segment ...] (from the job folder) -> one line per segment; exit 1 when a segment runs over by more
#        than OVER_FAIL s and is not accepted
import hashlib, json, os, sys, wave
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from speech import segments, paragraphs, tokens

def take_span(take):
    L = json.load(open(os.path.join('capture', 'rec', take, 'log.json')))
    f0 = L['frames'][0]['t']; end = [m['t'] for m in L.get('marks', []) if m.get('k') == 'end']
    if end: return end[-1] - f0, ''
    return L['frames'][-1]['t'] - f0, ' (no end mark: measured to the last frame, which can be early)'

OVER_FAIL = 10.0   # seconds of words past the footage that fail; shorter overruns are holds with talking over them
def arg(f): return sys.argv[sys.argv.index(f) + 1] if f in sys.argv else None

STAMP = os.path.join('build', 'word_budget.json')
def inputs(segs):
    # what a verdict depends on: the script, the segments with their takes, and each listed take's log
    h = hashlib.sha256()
    for f in ['script/speech.txt', 'script/segments.json'] + sorted({os.path.join('capture', 'rec', t if isinstance(t, str) else t[0], 'log.json')
                                                                    for s in segs for t in s.get('takes') or []}):
        h.update(f.encode() + b'\0' + (open(f, 'rb').read() if os.path.exists(f) else b'') + b'\0')
    return h.hexdigest()[:16]

def voice_gate(text):
    # lib/take.py calls this before a full voice take: the words must fit the footage first (L133)
    if os.path.abspath(text) != os.path.abspath(os.path.join('script', 'speech.txt')): return
    d, segs = segments()
    if not any(s.get('takes') for s in segs):
        print('note: no segment in script/segments.json lists its takes, so the words were not fitted to the footage (L133)'); return
    st = json.load(open(STAMP)) if os.path.exists(STAMP) else None
    why = ('lib/word_budget.py has not run' if not st else
           'the script, its segments or a listed take changed since lib/word_budget.py last ran' if st.get('inputs') != inputs(segs) else
           'lib/word_budget.py found a segment too long for its footage' if not st.get('ok') else '')
    if why:
        sys.exit('STOP: no full voice take yet: %s. Fit the words to the footage first: python3 lib/word_budget.py --voice '
                 '<the chosen voice\'s audition wav> --text <the text it read>, or --wps N (L133).' % why)
    if not st.get('measured'):
        print('note: the word budget used a given rate (--wps %s), not one measured from the chosen voice' % st.get('wps'))

def voice_rate(wav, text):
    w = wave.open(wav); secs = w.getnframes() / w.getframerate(); w.close()
    return len(tokens(open(text).read())) / secs

if __name__ == '__main__':
    if arg('--wps'): wps = float(arg('--wps'))
    elif arg('--voice') and arg('--text'): wps = voice_rate(arg('--voice'), arg('--text'))
    else:
        print('give the chosen voice: --voice <its audition wav> --text <the text it read>, or --wps <words per second>')
        sys.exit(2)
    d, segs = segments(); paras = paragraphs(written=False); over = listed = 0
    accept = {sys.argv[i + 1] for i, a in enumerate(sys.argv[:-1]) if a == '--accept'}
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
        late = (n - budget) / wps
        verdict = ('OVER by %d words (%.1f s past the footage%s)' % (n - budget, late, ': too long, fit it' if late > OVER_FAIL else
                   ', a hold while the SE talks; fine if the screen is worth holding')) if n > budget else \
                  'ROOM for %d words (%.1f s with no words)' % (budget - n, (budget - n) / wps) if n < 0.6 * budget else 'fits'
        if late > OVER_FAIL and s['name'] in accept: verdict += '; accepted with --accept %s' % s['name']
        else: over += late > OVER_FAIL
        print('%-16s %5d  %9.1f  %6d  %s%s' % (s['name'], n, secs, budget, verdict, notes))
    for n in sorted(accept - {s['name'] for s in segs}): print('--accept %s: no segment has that name' % n)
    os.makedirs('build', exist_ok=True)
    json.dump({'inputs': inputs(segs), 'ok': bool(listed) and not over, 'measured': not arg('--wps'), 'wps': round(wps, 3),
               'accepted': sorted(accept)}, open(STAMP, 'w'), indent=1)
    if not listed:
        print('no segment in script/segments.json lists its takes: add "takes" to each segment that plays over footage')
        sys.exit(1)
    print('%.2f words per second; %d segment%s over by more than %.0f s%s' % (wps, over, '' if over == 1 else 's', OVER_FAIL,
          ': fit each one before voicing' if over else ''))
    sys.exit(1 if over else 0)
