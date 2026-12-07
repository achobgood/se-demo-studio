# Census gate: the storyboard waits until every surface of the product has been explored (L109).
# research/CENSUS.md lists every surface (each product-menu group and entry, top-bar item, app, and AI feature) as a
# Markdown table whose third column is the status. A row is closed only when its status starts with "covered" or
# with "skipped: owner" (a reason the owner gave, quoted). Anything else, or no rows at all, keeps the gate shut.
# usage: python3 lib/census_check.py   (run from the job folder; exit 0 = complete, 1 = open, 2 = no census)
import sys
from pathlib import Path

p = Path('research/CENSUS.md')
if not p.exists():
    sys.exit('NO CENSUS: write research/CENSUS.md (every surface, one row each) before the storyboard')
rows = []
for line in p.read_text().splitlines():
    cells = [c.strip() for c in line.strip().strip('|').split('|')]
    if not line.lstrip().startswith('|') or len(cells) < 3 or set(cells[0]) <= set('-: '):
        continue
    if cells[0].lower() == 'group':
        continue
    rows.append(cells)
if not rows:
    sys.exit('NO CENSUS: research/CENSUS.md has no surface rows')
open_rows = [r for r in rows if not r[2].lower().startswith(('covered', 'skipped: owner'))]
if open_rows:
    print(f'CENSUS OPEN: {len(open_rows)} of {len(rows)} surfaces not covered')
    for r in open_rows:
        print('  ' + ' | '.join(r[:3]))
    sys.exit(1)
sys.path.insert(0, str(Path(__file__).parent))
from email_check import find  # explorer reports name where an address appears, never the address (lib/email_check.py)
emails = find()
if emails:
    print(f'CENSUS OPEN: {len(emails)} email addresses in research notes; replace each with where it appears:')
    for f, n in emails:
        print(f'  {f}:{n}')
    sys.exit(1)
print(f'CENSUS COMPLETE: {len(rows)} surfaces')
