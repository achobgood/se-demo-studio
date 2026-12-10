# Print a status marker and append it with a timestamp to STATUS.md, which the supervisor watches (L75).
# usage: python3 lib/status.py [--shorter-ok] "STORYBOARD READY: STORYBOARD_READY.md"   (run from the job folder)
# STORYBOARD READY posts only when lib/storyboard_check.py passes; STORYBOARD READY and FINAL READY only when
# lib/quote_check.py passes (or there is no claim table yet).
# ROUGH CUT READY and FINAL READY post only when the cut is at least job.json "asked_seconds" long, the length the owner
# asked for, which is a floor (L92). The cut is the .mp4 the marker names (its own header gives the length), else the
# timeline in build/cues.json. With no asked_seconds it posts and prints a note. --shorter-ok posts a shorter cut the
# owner has agreed to, and the marker says so in STATUS.md.
import os, struct, sys, time
JOB = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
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
args = [a for a in sys.argv[1:] if a != '--shorter-ok']; shorter_ok = len(args) < len(sys.argv) - 1
line = ' '.join(args).strip()
if not line:
    sys.exit('usage: python3 lib/status.py "MARKER: text"')
if line.startswith('STORYBOARD READY:'):
    import subprocess
    gate = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'storyboard_check.py')])
    if gate.returncode:
        sys.exit('Not posted: every story candidate needs a place in the shot list or a checkable reason in Not used (L123).')
if line.startswith(('STORYBOARD READY:', 'FINAL READY:')):   # the claim table's quotes are the sources' own words (L6)
    import subprocess
    gate = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'quote_check.py')])
    if gate.returncode:
        sys.exit('Not posted: a quote in the claim table is not word for word in the sources (NOT VERBATIM above, L6).')
if line.startswith(('ROUGH CUT READY:', 'FINAL READY:')):   # the asked length is a floor, not a ceiling (L92)
    import json, re
    p = os.path.join(JOB, 'job.json'); asked = (json.load(open(p)) if os.path.exists(p) else {}).get('asked_seconds')
    m = re.search(r'\S+\.mp4\b', line); got = video_seconds(os.path.join(JOB, m.group())) if m else None; what = m.group() if m else ''
    p = os.path.join(JOB, 'build', 'cues.json')
    if got is None and os.path.exists(p): got, what = json.load(open(p)).get('total'), 'the timeline (build/cues.json total)'
    mmss = lambda s: '%d:%02d' % divmod(round(s), 60)
    if not asked: print('note: no asked length in job.json ("asked_seconds"), so the cut\'s length was not checked (L92)')
    elif got is None: sys.exit('Not posted: job.json asks for %s, and the cut could not be measured; name its .mp4 in the marker (L92).' % mmss(asked))
    elif got < asked and not shorter_ok:
        sys.exit('Not posted: %s is %s, shorter than the %s asked (job.json asked_seconds), which is a floor (L92). Cover what '
                 'cannot be shown rather than cut; if the owner has agreed to this length, post with --shorter-ok.' % (what, mmss(got), mmss(asked)))
    elif got < asked: line += ' (%s, shorter than the %s asked; accepted with --shorter-ok)' % (mmss(got), mmss(asked))
print(line)
with open(os.path.join(JOB, 'STATUS.md'), 'a') as f:
    f.write(time.strftime('%Y-%m-%d %H:%M:%S ') + line + '\n')
