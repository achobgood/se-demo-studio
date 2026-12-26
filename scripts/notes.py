#!/usr/bin/env python3
"""The product catalog: which products the notes cover, under which names, and how well (knowledge/README.md).
It lists; it never chooses. Which row fits a request, and how much to explore, is the reader's judgement.

usage: scripts/notes.py show                    the catalog as it stands here, this copy's own jobs included
       scripts/notes.py catalog                 write knowledge/CATALOG.md (scripts/index-notes.sh does it for you)
       scripts/notes.py check [jobs/<slug>/research]   exit 1 if the catalog is out of date, a page is over its limit, or a
                                                header line is missing (scripts/check-repo.sh runs it); with a folder, that job's notes
Everything comes from the lines at the top of each page, above its first "## " heading (knowledge/README.md § Layout).
A folder in knowledge/ is a product. A page in areas/ is one too when it has a Family line (Meraki as opened from Cloud
Control); without one it is a part of its folder's product.
"""
import glob, os, re, sys

LIMITS = {'PLATFORM_MAP.md': 1500, 'areas': 2000}      # words
CATALOG = 'knowledge/CATALOG.md'

def header(path):
    """{field: text} from the "- **Field:** text" lines above the first "## ", continuation lines joined; and the title."""
    out, field = {'title': ''}, None
    try: lines = open(path, encoding='utf-8', errors='replace').read().splitlines()
    except OSError: return out
    for l in lines:
        if l.startswith('## '): break
        if l.startswith('# '): out['title'] = l[2:].strip(); field = None; continue
        m = re.match(r'\s*-?\s*\*{0,2}([A-Z][A-Za-z ]{2,24}):\*{0,2}\s*(.*)', l)
        if m and (l.lstrip().startswith('-') or '**' in l or m[1].startswith('Last ')):
            field = m[1].strip().lower(); out.setdefault(field, m[2])
        elif l.startswith('- '): field = None
        elif l.startswith('  ') and field: out[field] += ' ' + l.strip()
        elif not l.strip(): field = None
    return out

def date(h):
    """The newest date the header states. A file's own date is no use: a git pull resets it."""
    text = ' '.join(h.get(k, '') for k in ('last verified', 'last updated'))
    return max(re.findall(r'20\d\d-\d\d-\d\d', text), default='0000-00-00')
def words(p): return len(open(p, encoding='utf-8', errors='replace').read().split())
def level(h): return (h.get('level', '').split() or [''])[0]
def pages(root): return sorted(glob.glob(root + '/PLATFORM_MAP.md')) + sorted(glob.glob(root + '/areas/*.md'))

def load(jobs=False):
    """[row]: each product folder, each area page with a Family line, each Spotted name. With jobs, a job's newer copy of
    a page replaces the older one, and a product only a job has notes on gets its own row."""
    rows, spotted = {}, []
    for p in pages('knowledge/*') + (pages('jobs/*/research') if jobs else []):
        h, main = header(p), p.endswith('PLATFORM_MAP.md')
        if not h.get('product') or not (main or h.get('family')): continue
        inside = '' if main else header(os.path.dirname(os.path.dirname(p)) + '/PLATFORM_MAP.md').get('product', '')
        key = (h['product'].lower(), inside.lower()); old = rows.get(key)
        if not old or date(h) > old['date']:
            rows[key] = dict(name=h['product'], inside=inside, aka=h.get('also called', ''), family=h.get('family', ''), level=level(h),
                             date=date(h), words=sum(words(q) for q in (pages(os.path.dirname(p)) if main else [p])), where=(os.path.dirname(p) + '/') if main else p)
        for item in filter(None, (s.strip().rstrip('.') for s in h.get('spotted', '').split(';'))):
            m = re.match(r'(.+?)\s*\(([a-z ]+)\)$', item); n = [x.strip() for x in (m[1] if m else item).split(' / ')]
            spotted.append(dict(name=n[0], inside='', aka=', '.join(n[1:]), family=m[2] if m else '', level='Spotted', date=date(h),
                                where='no notes; seen in ' + h['product']))
    known = {n.strip().lower() for r in rows.values() for n in [r['name'], *r['aka'].split(',')]}
    for s in spotted:
        if not known & {n.strip().lower() for n in [s['name'], *s['aka'].split(',')] if n.strip()}: known.add(s['name'].lower()); rows[(s['name'].lower(), '')] = s
    return sorted(rows.values(), key=lambda r: (r['family'], r['name'].lower(), r['where']))

def table(jobs=False):
    out = ['| Family | Product | Also called | Level | Last checked | Words | Notes |', '|---|---|---|---|---|---|---|']
    return out + [f"| {r['family']} | {r['name']}{' (inside ' + r['inside'] + ')' if r['inside'] else ''} | {r['aka']} | {r['level']} | {r['date']} | {r.get('words', '')} | {r['where']} |" for r in load(jobs)]

def catalog_text():
    return '\n'.join(['# Product catalog', '', 'Written by `scripts/notes.py catalog` from the top lines of each page; do not edit it by hand.',
                      'Levels are explained in `knowledge/README.md`.', ''] + table()) + '\n'

def show():
    print('\n'.join(table(jobs=True)))
    loose = [p for p in pages('jobs/*/research') if p.endswith('PLATFORM_MAP.md') and not header(p).get('product')]
    if loose: print('\nOlder jobs\' maps, not in the table (no Product line):\n' + '\n'.join(f"  {date(header(p))}  {p}  {header(p)['title']}" for p in loose))

def check(root=None):
    """The whole knowledge folder, or with root one job's research/ folder."""
    bad = []
    if root and not os.path.isfile(root + '/PLATFORM_MAP.md'): bad.append(f'{root}/PLATFORM_MAP.md: missing')
    if not root and (not os.path.isfile(CATALOG) or open(CATALOG, encoding='utf-8').read() != catalog_text()):
        bad.append(f'{CATALOG}: out of date (run scripts/notes.py catalog)')
    for p in pages(root or 'knowledge/*'):
        h, main = header(p), p.endswith('PLATFORM_MAP.md'); n, cap = words(p), LIMITS['PLATFORM_MAP.md' if main else 'areas']
        if n > cap: bad.append(f'{p}: {n} words, over the limit of {cap}: move or split a section (knowledge/README.md § Size limits)')
        if level(h) not in ('Mapped', 'Filmed') + (() if main else ('Reference',)): bad.append(f'{p}: no "Level:" line with Mapped or Filmed')
        if level(h) == 'Filmed' and not re.match(r'Filmed 20\d\d-\d\d-\d\d: \S', h['level']): bad.append(f'{p}: "Level: Filmed" needs a date and the path that was filmed')
        need = ('product', 'family', 'environment') if main else ('product',) if 'family' in h else ()
        bad += [f'{p}: no "{n.capitalize()}:" line' for n in need if not h.get(n)]
        if date(h) == '0000-00-00': bad.append(f'{p}: no date on a "Last verified:" line')
    if bad: print('\n'.join(bad))
    return 1 if bad else 0

if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['show']: show()
    elif a == ['catalog']: open(CATALOG, 'w', encoding='utf-8').write(catalog_text()); print('Wrote ' + CATALOG)
    elif a[:1] == ['check'] and len(a) < 3: sys.exit(check(*[x.rstrip('/') for x in a[1:]]))
    else: sys.exit(__doc__)
