# Runs lib/final_check.py's decisions on made-up data (no video, no key). usage: python3 final.py words|captions|overlap|codes|jumps
import json, os, subprocess, sys
sys.path.insert(0, 'lib')
import final_check as f
C = json.load(open('build/cues.json')); s = f.script_times(C['words']); what = sys.argv[1]
show = lambda v: (print(v[0], v[1]), [print('  ' + r) for r in v[2]])
if what == 'words':
    heard = [('twelve' if w == '12' else w, a + .1) for w, a, b in s]           # a number written another way: only LOOK
    show(f.words_verdict(s, heard))
    show(f.words_verdict(s, [h for h in heard if h[1] < 3.8 or h[1] > 6]))       # part of a sentence is silent: FAIL
elif what in ('captions', 'overlap'):
    if what == 'overlap': next(w for w in C['words'] if w['w'] == 'Fine.')['t'] = 3.38; json.dump(C, open('build/cues.json', 'w'))   # before '12.' ends, 3.4
    os.makedirs('out', exist_ok=True); subprocess.run([sys.executable, 'lib/deliver.py', 'x.mp4'], check=True, stdout=subprocess.DEVNULL); srt = open('out/x.srt').read()
    show(f.captions_verdict(srt, f.paragraphs(), length=10)); show(f.captions_verdict(srt.replace('printer', 'scanner'), f.paragraphs()))
elif what == 'codes':
    show(f.codes_verdict({'https://a.example': [3, 4]}, ['https://a.example'])); show(f.codes_verdict({'https://b.example': [3]}, ['https://a.example']))
elif what == 'jumps':
    W, H = f.W, f.H
    def frame(x, spot):                                                          # a bar sliding 1 px a frame, and a spot
        b = bytearray([40]) * (W * H)
        for y in range(20, 40): b[y * W + x:y * W + x + 12] = bytes([160]) * 12
        if spot:
            for y in range(60, 80): b[y * W + 100:y * W + 120] = bytes([220]) * 20
        return bytes(b)
    j = f.Jumps()
    for k in range(60): j.feed(k, frame(k, k in (1, 20, 58) or 30 <= k < 58))   # flashes at 1 and 20, pops in at 30, one frame from the end goes
    j.end()
    print('jumps at', sorted(j.hits))
