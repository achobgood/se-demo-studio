# Print a status marker and append it with a timestamp to STATUS.md, which the supervisor watches (L75).
# usage: python3 lib/status.py "STORYBOARD READY: STORYBOARD_READY.md"   (run from the job folder)
# A ROUGH CUT READY or FINAL READY line that names an .mp4 ends with that video's length, read from its own header,
# so the supervisor sees it next to the asked length: "ROUGH CUT READY: out/rough.mp4 (5:00)" (L92). If the length
# cannot be read, the line posts unchanged. It never refuses.
import os, re, struct, sys, time
def video_seconds(path):
    # a video's length from its MP4 movie header (moov > mvhd), or None
    try: f = open(path, 'rb')
    except OSError: return None
    with f:
        def boxes(a, b):
            while a + 8 <= b:
                f.seek(a); n, k = struct.unpack('>I4s', f.read(8)); h = 8
                if n == 1: n = struct.unpack('>Q', f.read(8))[0]; h = 16
                elif n == 0: n = b - a
                if n < h: return
                yield k, a + h, a + n; a += n
        for k, a, b in boxes(0, os.fstat(f.fileno()).st_size):
            for k2, a2, b2 in (boxes(a, b) if k == b'moov' else ()):
                if k2 == b'mvhd':
                    f.seek(a2); v = f.read(32)
                    scale, dur = struct.unpack('>IQ', v[20:32]) if v[0] == 1 else struct.unpack('>II', v[12:20])
                    return dur / scale if scale else None
    return None
line = ' '.join(sys.argv[1:]).strip()
if not line:
    sys.exit('usage: python3 lib/status.py "MARKER: text"')
if line.startswith('STORYBOARD READY:'):
    import subprocess
    gate = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'storyboard_check.py')])
    if gate.returncode:
        sys.exit('Not posted: every story candidate needs a place in the shot list or a checkable reason in Not used (L123).')
m = re.search(r'\S+\.mp4\b', line) if line.startswith(('ROUGH CUT READY:', 'FINAL READY:')) else None
try: got = m and video_seconds(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', m.group()))
except Exception: got = None
if got: line += ' (%d:%02d)' % divmod(round(got), 60)
print(line)
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'STATUS.md'), 'a') as f:
    f.write(time.strftime('%Y-%m-%d %H:%M:%S ') + line + '\n')
