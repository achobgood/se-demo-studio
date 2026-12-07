# Census gate: the storyboard waits until one quick pass has touched every surface of the product (L109).
# research/CENSUS.md lists every surface (each product-menu group and entry, top-bar item, app, and AI feature) as a
# Markdown table whose third column is the status. A row is closed only when its status starts with "covered" or
# with "skipped: owner" (a reason the owner gave, quoted). "down: ..." (the surface failed during an outage) stays
# open: retry it when the service answers, or ask the owner. Anything else, or no rows at all, keeps the gate shut, and
# so does an email address in research notes (lib/email_check.py). When it passes, it names the owner checkpoint.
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
    down = [r for r in open_rows if r[2].lower().startswith('down')]
    if down:
        print(f'{len(down)} of them are down during an outage. Retry each once the service answers (one look, then mark it'
              ' covered), or ask the owner whether to skip it (OWNER DECISION NEEDED:); their answer, quoted, closes the'
              ' row as "skipped: owner said ...". Work on other rows meanwhile.')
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
print('Next: print OWNER DECISION NEEDED: with the census and the top story candidates (research/STORY_CANDIDATES.md),'
      ' and go deeper only where the owner chooses.')
