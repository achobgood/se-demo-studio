# Test input helper (scripts/test-gates.sh): out/rough.mp4 holding only a movie header that says the video is
# SECONDS long (argv[1]), which is all lib/status.py reads of it.
import os, struct, sys
mvhd = struct.pack('>I4sB3xIIII', 32, b'mvhd', 0, 0, 0, 1000, int(float(sys.argv[1]) * 1000)) + b'\0' * 8
os.makedirs('out', exist_ok=True)
open('out/rough.mp4', 'wb').write(struct.pack('>I4s', 8 + len(mvhd), b'moov') + mvhd)
