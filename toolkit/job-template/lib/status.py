# Print a status marker and append it with a timestamp to STATUS.md, which the supervisor watches (L75).
# usage: python3 lib/status.py "STORYBOARD READY: STORYBOARD_READY.md"   (run from the job folder)
# STORYBOARD READY posts only when lib/storyboard_check.py passes; STORYBOARD READY and FINAL READY only when
# lib/quote_check.py passes (or there is no claim table yet).
import os, sys, time
line = ' '.join(sys.argv[1:]).strip()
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
print(line)
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'STATUS.md'), 'a') as f:
    f.write(time.strftime('%Y-%m-%d %H:%M:%S ') + line + '\n')
