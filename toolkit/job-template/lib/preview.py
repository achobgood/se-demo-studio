# A small JPEG copy of a large screenshot or frame, to look at without paying image tokens for 3840x2160 pixels.
# usage: python3 lib/preview.py IN [WIDTH] [OUT_DIR]   (width default 1280, never enlarged; OUT_DIR default
# review/preview in the job) -> prints the path of OUT_DIR/<name>_<width>.jpg
import os, sys
from common import run_ff, JOB
if len(sys.argv) < 2 or not os.path.isfile(sys.argv[1]) or (len(sys.argv) > 2 and not sys.argv[2].isdigit()):
    sys.exit('usage: python3 lib/preview.py IN [WIDTH] [OUT_DIR]   (IN must be an image file)')
src, w = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 1280
d = sys.argv[3] if len(sys.argv) > 3 else os.path.join(JOB, 'review', 'preview')
os.makedirs(d, exist_ok=True)
out = os.path.join(d, '%s_%d.jpg' % (os.path.splitext(os.path.basename(src))[0], w))
run_ff(['-i', src, '-vf', "scale='min(%d,iw)':-2" % w, '-frames:v', '1', '-q:v', '4', out])
print(out)
