# lib/scene_diff.py's decisions on made-up videos: three scenes, the last with a bar moving through it. In the new video
# the middle one runs 1.5 s longer, so the last one starts later.  usage: python3 scenes.py asked | other | small | gap
#   other: the last scene is brighter. small: a patch the size of two digits changes beside the moving bar.
#   gap: the middle one runs 1.51 s longer, 45.3 frames; its gap of 0.8 s has to grow by 0.7 of a frame.
import sys
sys.path.insert(0, 'lib')
import scene_diff as d
OLD = {'total': 12.0, 'segments': [{'name': n, 't0': t} for n, t in (('one', 0), ('two', 4), ('three', 8))]}
NEW = {'total': 13.5, 'segments': [{'name': n, 't0': t} for n, t in (('one', 0), ('two', 4), ('three', 9.5))]}
def film(cues, grey, patch=0):
    def frame(k):
        name, t0 = [(s['name'], s['t0']) for s in cues['segments'] if s['t0'] <= k / 30 + 1e-6][-1]
        row = bytearray([grey[name]]) * d.W; plain = bytes(row)
        if name == 'three':
            x = (k / 30 - t0) * 60          # the bar's left edge, 2 px a frame, blended where it covers part of a pixel
            for i in range(d.W):
                c = max(0, min(i + 1, x + 24) - max(i, x)); row[i] = round(row[i] + (250 - row[i]) * c)
        f = bytearray(bytes(row) * 90 + plain * (d.H - 90))
        if name == 'three' and patch:
            for y in range(120, 124): f[y * d.W + 40:y * d.W + 46] = bytes([grey[name] + patch]) * 6
        return bytes(f)
    return frame
mode = sys.argv[1]
if mode == 'gap': NEW['segments'][2]['t0'] = 9.51; print('gap', d.whole_gap(OLD, NEW, 'two', .8)); sys.exit()
old = film(OLD, {'one': 40, 'two': 80, 'three': 120})
new = film(NEW, {'one': 40, 'two': 90, 'three': 160 if mode == 'other' else 120}, 20 if mode == 'small' else 0)
sys.exit(d.report(d.compare(OLD, NEW, old, new), ['two']))
