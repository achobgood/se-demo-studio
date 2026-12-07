# Append one row to logs/state_changes.md stamped with the real clock time, so no time is typed by hand (L117).
# usage: python3 lib/logchange.py "what" "where" "why"   (run from the job folder; prints the row it wrote)
import os, sys, time
if len(sys.argv) != 4 or not all(a.strip() for a in sys.argv[1:]):
    sys.exit('usage: python3 lib/logchange.py "what" "where" "why"')
cells = [' '.join(a.split()).replace('|', '\\|') for a in sys.argv[1:]]
row = '| %s | %s |' % (time.strftime('%Y-%m-%d %H:%M:%S %Z'), ' | '.join(cells))
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'logs', 'state_changes.md')
os.makedirs(os.path.dirname(p), exist_ok=True)
if not os.path.exists(p):
    open(p, 'w').write('# State changes made in the demo environment\n\n| When | What | Where | Why |\n|---|---|---|---|\n')
with open(p, 'a') as f:
    f.write(row + '\n')
print(row)
