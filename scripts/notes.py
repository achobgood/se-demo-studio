#!/usr/bin/env python3
"""The product catalog: which products the notes cover, under which names, and how well (knowledge/README.md).

usage: scripts/notes.py start <product words>   what to start from (scripts/find-notes.sh calls this)
       scripts/notes.py catalog                 write knowledge/CATALOG.md (scripts/index-notes.sh does it for you)
       scripts/notes.py check [jobs/<slug>/research]   exit 1 if the catalog is out of date, a page is over its limit, or a
                                                header line is missing (scripts/check-repo.sh runs it); with a folder, that job's notes
Everything comes from the lines at the top of each page, above its first "## " heading:
  Also called: other names, comma separated     Family: one of FAMILIES     Level: Mapped, or Filmed <date>: <path>, or Reference (an area page that is not a screen)
  Spotted: Name / other name (family); ...      products seen from this one and never opened
A folder in knowledge/ is a product. A page in areas/ is one too when it has a Family line (Meraki as opened from Cloud
Control); without one it is a part of its folder's product.
"""
import glob, json, os, re, sys

LIMITS = {'PLATFORM_MAP.md': 1500, 'areas': 2000}      # words
LEVELS = {'Spotted': 'Seen in a menu, never opened. Explore it widely, up to the job\'s max_explorers.',
          'Mapped': 'Explore only what the story needs and the notes do not answer: one explorer.',
          'Filmed': 'A path here worked in a finished video. Recheck it live and film it without an explorer; one explorer '
                    'covers any page the story adds that INDEX.md marks Mapped.',
          'Reference': 'Background for the other pages: nothing to explore.'}
FAMILIES = {'platform': [], 'networking': ['network', 'networks'], 'security': [], 'collaboration': ['collab'],
            'data center': ['datacenter'], 'observability': ['monitoring']}
COMMON = {'home', 'inventory', 'security', 'identity', 'licensing', 'agents', 'navigation', 'history', 'workflows'}
FILLER = {'a', 'an', 'the', 'our', 'my', 'your', 'one', 'on', 'of', 'for', 'product', 'products', 'portfolio', 'tool', 'tools', 'demo'}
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

toks = lambda s: [w for w in re.findall(r'[a-z0-9]+', s.lower()) if w != 'cisco']
def runs(t): return {''.join(t[i:j]) for i in range(len(t)) for j in range(i + 1, len(t) + 1)}
def hit(asked, name, strict=False):
    """Every word asked for is in the name, or (not strict) the whole name is in what was asked. "SD-WAN" is "sdwan"."""
    q, n = toks(asked), toks(name)
    if not q: q = ['cisco']
    if not n: return False
    if set(q) <= set(n) or ''.join(q) in runs(n): return True
    return not strict and (set(n) <= set(q) or ''.join(n) in runs(q))
def names(h): return [a.strip().rstrip('.') for a in h.get('also called', '').split(',') if a.strip()]
def family_of(asked):
    q = ' '.join(w for w in toks(asked) if w not in FILLER)
    return next((f for f, other in FAMILIES.items() if q == f or q in other), None)
def words(p): return len(open(p, encoding='utf-8', errors='replace').read().split())
def level(h): return (h.get('level', '').split() or [''])[0]

def same(a, b): return hit(a, b, True) and hit(b, a, True)
def load(jobs=False):
    """[product]: each knowledge folder, each area page with a Family line, and each Spotted name without notes. With
    jobs, also what this copy's own jobs wrote and nobody published yet: a newer level, more names, new products."""
    P = []
    for d in sorted(glob.glob('knowledge/*/')):
        d = d.rstrip('/'); h = header(d + '/PLATFORM_MAP.md'); slug = os.path.basename(d)
        areas = [(p, header(p)) for p in sorted(glob.glob(d + '/areas/*.md'))]
        name = h.get('product') or slug.replace('-', ' ')
        P.append(dict(name=name, slug=slug, aka=names(h), family=h.get('family', ''), level=level(h), date=date(h),
                      where=d + '/', folder=d, page=None, areas=areas, h=h))
        for p, a in areas:
            if a.get('family'):
                s = os.path.basename(p)[:-3]
                P.append(dict(name=(a.get('product') or s.replace('-', ' ')), slug=s, aka=names(a), family=a['family'],
                              level=level(a), date=date(a), where=p, folder=d, page=p, areas=[], h=a, inside=name))
    maps = [(p, header(p)) for p in sorted(glob.glob('jobs/*/research/PLATFORM_MAP.md') + glob.glob('jobs/*/research/areas/*.md'))] if jobs else []
    for p, h in sorted(maps, key=lambda m: date(m[1])):
        if not h.get('product') or (not h.get('family') and '/areas/' in p): continue
        area = '/areas/' in p
        old = next((q for q in P if same(q['name'], h['product']) and bool(q['page']) == area), None)
        if old:
            old['aka'] = list(dict.fromkeys(old['aka'] + names(h)))
            if date(h) > old['date']: old.update(level=level(h), date=date(h), h=h)
        else:
            s = os.path.basename(p)[:-3] if area else re.sub(r'[^a-z0-9]+', '-', h['product'].lower())
            P.append(dict(name=h['product'], slug=s, aka=names(h), family=h.get('family', ''), level=level(h), date=date(h), where=p,
                          folder=None, page=p if area else None, areas=[], h=h))
    for q in list(P):
        for item in filter(None, (s.strip().rstrip('.') for s in q['h'].get('spotted', '').split(';'))):
            m = re.match(r'(.+?)\s*\(([a-z ]+)\)$', item)
            nm = [x.strip() for x in (m[1] if m else item).split(' / ')]
            if any(same(n, x) for n in nm for r in P for x in [r['name'], r['slug']] + r['aka']): continue
            P.append(dict(name=nm[0], slug=nm[0], aka=nm[1:], family=m[2] if m else '', level='Spotted', date=q['date'],
                          where='seen in ' + q['name'], folder=None, page=None, areas=[], h={}))
    return P

def catalog_text():
    P = load(); out = ['# Product catalog', '',
        'Written by `scripts/notes.py catalog` from the top lines of each page; do not edit it by hand. Search it with',
        '`scripts/find-notes.sh <product words>` instead of reading it. Levels are explained in `knowledge/README.md`.', '',
        '| Family | Product | Also called | Level | Last checked | Notes |', '|---|---|---|---|---|---|']
    order = list(FAMILIES)
    for p in sorted(P, key=lambda p: (order.index(p['family']) if p['family'] in order else 99, p['name'].lower(), p['where'])):
        nm = p['name'] + (f" (inside {p['inside']})" if p.get('inside') else '')
        w = p['where'] if p['level'] == 'Spotted' else f"`{p['where'][10:]}`"
        out.append(f"| {p['family']} | {nm} | {', '.join(p['aka'])} | {p['level']} | {p['date']} | {w} |")
    return '\n'.join(out) + '\n'

def check(root=None):
    """The whole knowledge folder, or with root one job's research/ folder."""
    bad = []
    if root and not os.path.isfile(root + '/PLATFORM_MAP.md'): bad.append(f'{root}/PLATFORM_MAP.md: missing')
    if not root and (not os.path.isfile(CATALOG) or open(CATALOG, encoding='utf-8').read() != catalog_text()):
        bad.append(f'{CATALOG}: out of date (run scripts/notes.py catalog)')
    for p in sorted(glob.glob((root or 'knowledge/*') + '/PLATFORM_MAP.md') + glob.glob((root or 'knowledge/*') + '/areas/*.md')):
        h, main = header(p), p.endswith('PLATFORM_MAP.md'); n, cap = words(p), LIMITS['PLATFORM_MAP.md' if main else 'areas']
        if n > cap: bad.append(f'{p}: {n} words, over the limit of {cap}: move or split a section (knowledge/README.md § Size limits)')
        if level(h) not in ('Mapped', 'Filmed') + (() if main else ('Reference',)): bad.append(f'{p}: no "Level:" line with Mapped or Filmed')
        if level(h) == 'Filmed' and not re.match(r'Filmed 20\d\d-\d\d-\d\d: \S', h['level']): bad.append(f'{p}: "Level: Filmed" needs a date and the path that was filmed')
        if (main or 'family' in h) and h.get('family') not in FAMILIES: bad.append(f'{p}: "Family:" is not one of ' + ', '.join(FAMILIES))
        need = ('product', 'environment') if main else ('product',) if 'family' in h else ()
        bad += [f'{p}: no "{n.capitalize()}:" line' for n in need if not h.get(n)]
        if date(h) == '0000-00-00': bad.append(f'{p}: no date on a "Last verified:" line')
    if bad: print('\n'.join(bad))
    return 1 if bad else 0

def job_about(j, asked, slug):
    """A job is about the product when its folder name, title or map title says so; passing mentions do not count."""
    try: title = json.load(open(j + '/job.json')).get('title', '')
    except (OSError, ValueError, AttributeError): title = ''
    h = header(j + '/research/PLATFORM_MAP.md'); s = [os.path.basename(j), str(title), h['title'], h.get('product', '')]
    return any(hit(asked, n, True) for n in s + names(h)) or bool(slug and any(set(toks(slug)) <= set(toks(n)) for n in s))

def start(asked):
    P = load(jobs=True); jobs = [j.rstrip('/') for j in sorted(glob.glob('jobs/*/'))]; used, levels, lines = set(), {}, []
    def row(p, note):
        used.add(p); lines.append(f"  {p:<62} {date(header(p))}, {words(p)} words: {note}")
    def newest(paths):
        c = [p for p in paths if os.path.isfile(p)]
        return max(c, key=lambda p: date(header(p))) if c else None          # the first one wins a tie: knowledge/
    def set_of(folder, slug):
        for name in ('PLATFORM_MAP.md', 'ASK_ROUTING.md'):
            b = newest(([f'{folder}/{name}'] if folder else []) + [f'{j}/research/{name}' for j in jobs if job_about(j, asked, slug)])
            if not b: continue
            if name[0] == 'P' and os.path.isfile(os.path.dirname(b) + '/INDEX.md'):
                lines.append(f"  {os.path.dirname(b) + '/INDEX.md':<62} read first; it says what each file holds")
            row(b, 'read it whole' if name[0] == 'P' and words(b) <= LIMITS[name] else 'only the parts the ask needs (search it)')
    fam, found, spotted = family_of(asked), [], []
    for p in P:
        strict = p['slug'] in COMMON
        if any(hit(asked, n, strict and n in (p['slug'], p['name'])) for n in {p['slug'], p['name'], *p['aka']}):
            (spotted if p['level'] == 'Spotted' else found).append(p)
    if fam: found = [p for p in P if p['level'] != 'Spotted' and p['family'] == fam]; spotted = [p for p in P if p['level'] == 'Spotted' and p['family'] == fam]
    if fam and len(found) + len(spotted) > 1:
        print(f'"{asked}" is a family. Choose the product, then run this again with its name:')
        for p in found + spotted:
            print(f"  {p['name'] + (' (inside ' + p['inside'] + ')' if p.get('inside') else ''):<44} {p['level']:<8} {p['where']}")
        return
    whole = {p['folder'] for p in found if not p['page'] and hit(asked, p['slug'], True)}
    for p in found:
        if not p['page']: set_of(p['folder'], p['slug']); levels[p['name']] = p['h'].get('level', '')
    # they named the whole product (cloud control): its main page says which of its pages to open
    pages = [(p['page'], p['h'], p) for p in found if p['page'] and p['folder'] not in whole]
    for p in P:                                                             # parts of a product, named by the words
        for path, h in p['areas']:
            s = os.path.basename(path)[:-3]
            if h.get('family') or p['folder'] in whole: continue
            if any(hit(asked, n, s in COMMON and n == s) for n in [s] + names(h)): pages.append((path, h, None))
    # the other pages of a product that is itself a page: meraki.md brings meraki-organization.md
    for path, h, p in list(pages):
        if p: pages += [(q, header(q), None) for q in sorted(glob.glob(path[:-3] + '-*.md')) if q not in [x[0] for x in pages]]
    inside = set()
    for path, h, p in pages:
        if path in used: continue
        k = path.split('/')[1] if path.startswith('knowledge/') else None; b = newest([path] + glob.glob('jobs/*/research/areas/' + os.path.basename(path)))
        row(b, h['title'].split(': ', 1)[-1][:70]); used.add(path)
        if p or not any(q and path.startswith(q['page'][:-3] + '-') for _, _, q in pages): levels[p['name'] if p else os.path.basename(path)[:-3].replace('-', ' ')] = h.get('level', '')
        if k and k not in [f['slug'] for f in found if not f['page']]: inside.add(k)
    if not found and not pages: set_of(None, None)                           # a job on a product with no shared notes yet
    if lines:
        print('Start from:'); print('\n'.join(lines))
        for k in sorted(inside):
            print(f"  These describe it as opened from {k.replace('-', ' ')}, with that demo's sign-in and data. Read "
                  f"knowledge/{k}/PLATFORM_MAP.md too only when the demo runs there.")
    elif not spotted:
        print('Start from:\n  nothing: no earlier job left notes on this product. Do not start from another product\'s map.')
        print('  If it goes by another name, try that too, or look in ' + CATALOG + '.')
    if spotted and not lines: print('Start from:\n  nothing yet: leave research/prior/ empty.')
    for p in spotted: print(f"  Spotted: {p['name']} ({p['family']}), {p['where']}, never opened on its own. There are no notes on it.")
    print('\nHow much to explore:')
    if lines:
        for n, l in levels.items():
            if l.split(' ')[0] in LEVELS: print(f"  {n}: {l.rstrip('.')}. {LEVELS[l.split(' ')[0]]}")
        if not levels: print('  See what the job\'s own notes cover, and explore the rest that the story needs.')
    else: print('  New to the studio. Learn it live and widely, up to the job\'s max_explorers, and leave the first notes.')
    ment = [f for f in sorted(glob.glob('knowledge/*/*.md') + glob.glob('knowledge/*/areas/*.md'))
            if f not in used and os.path.basename(f) != 'INDEX.md' and f.split('/')[1] not in {(p['folder'] or '').split('/')[-1] for p in found if not p['page']}
            and all(w.lower() in open(f, encoding='utf-8', errors='replace').read().lower() for w in asked.split())]
    if ment: print("\nPassing mentions in another product's notes (a lead for one line, never a starting point):\n  " +
                   '\n  '.join(ment[:4]) + (f'\n  and {len(ment) - 4} more' if len(ment) > 4 else ''))

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['start'] and a[1:]: start(' '.join(a[1:]))
    elif a == ['catalog']: open(CATALOG, 'w', encoding='utf-8').write(catalog_text()); print('Wrote ' + CATALOG)
    elif a[:1] == ['check'] and len(a) < 3: sys.exit(check(*[x.rstrip('/') for x in a[1:]]))
    else: sys.exit(__doc__)
