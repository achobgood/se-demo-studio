# Email addresses in research notes: explorers write where an address appears on screen, never the address itself,
# and the platform map and ask routing go to a public repo. Prints file and line for each address, never the address.
# SOURCES.md and SOURCES_ADDENDUM.md are skipped: they hold verbatim quotes from official pages.
# usage: python3 lib/email_check.py [file ...]   (from the job folder; default research/*.md; exit 0 = none, 1 = found)
import re
import sys
from pathlib import Path

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
SKIP = {'SOURCES.md', 'SOURCES_ADDENDUM.md'}


def find(files=None):
    """(file, line number) for every email address in the given files, or in research/*.md."""
    paths = [Path(f) for f in files] if files else sorted(p for p in Path('research').glob('*.md') if p.name not in SKIP)
    hits = []
    for p in paths:
        for n, line in enumerate(p.read_text(errors='replace').splitlines(), 1):
            hits += [(str(p), n)] * len(EMAIL.findall(line))
    return hits


if __name__ == '__main__':
    hits = find(sys.argv[1:])
    for f, n in hits:
        print(f'{f}:{n}: an email address; write where it appears instead of the address')
    print(f'EMAILS FOUND: {len(hits)}' if hits else 'no email addresses')
    sys.exit(1 if hits else 0)
