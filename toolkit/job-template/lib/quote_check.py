# Quote check (L6): every source quote in the job's claim tables appears word for word in research/SOURCES.md,
# research/SOURCES_ADDENDUM.md, or the saved page text in research/source-text/. Word for word apart from spacing,
# curly against straight quote marks, and a dash the table spells "[em dash]" or "[en dash]"; case and every other
# character count.
# A quote is text in double quotes, three words or more, in a column whose header names a quote or evidence. Its
# label is the text just before it in the cell; a source id is one the sources files define as a heading or list item
# (S2, A11). Checked: a quote whose label names a source id (S2 "..."); and, in a quote column ("Verbatim quote", as
# in research/CLAIMS.md), a quote with no label of its own (nothing, or only "/", ";", "Nearest:") in a row that names
# a source id. Not checked: a quote labelled as from elsewhere (UI footer "...", PROMPT.md "...", Screen: "..."), and
# in an evidence column (review/claim_table.md, which also holds screen text and owner words) any quote without a
# source id. A quote joined to the one before by ",", "and" or "/" has that quote's label. A quote with "..." or "[...]"
# in it is checked part by part; ** and ` marks are ignored.
# A quote not found prints NOT VERBATIM <row id> and the check exits 1: copy the source's words exactly, or mark the
# text as a paraphrase outside quote marks. job.json "quote_ok": ["N07"] accepts a row's quotes after you have found
# them in the source itself (a PDF page, research/source-text/); the check prints that it was used.
# usage: python3 lib/quote_check.py [table ...]   (from the job folder; default review/claim_table.md and
#        research/CLAIMS.md, those that exist) -> exit 0 when every quote is found or accepted, 1 otherwise
import json, os, re, sys

SOURCES = ['research/SOURCES.md', 'research/SOURCES_ADDENDUM.md']
TEXTS = 'research/source-text'
QUOTE = re.compile(r'["“]([^"“”]+)["”]')
ID = r'\b[SA]\d+[a-z]?\b'
CONNECTORS = {'nearest', 'and', 'or', 'also', 'plus', 'see', 'as', 'above'}   # words that do not make a label

def norm(s):
    s = s.replace('[em dash]', '—').replace('[en dash]', '–')
    s = s.translate({0x201c: '"', 0x201d: '"', 0x2018: "'", 0x2019: "'"}).replace('**', '').replace('`', '')
    return re.sub(r'\s+', '', s)   # apart from spacing: a fetched page may hold "10.5 or later ." 

def source_text():
    out = []
    texts = sorted(os.path.join(TEXTS, f) for f in os.listdir(TEXTS)) if os.path.isdir(TEXTS) else []
    for f in SOURCES + texts:
        if os.path.isfile(f):   # a quote in a > block may wrap over several > lines
            out.append(re.sub(r'(?m)^\s*>\s?', '', open(f, encoding='utf-8').read()))
    return norm('\n'.join(out))

def source_ids():
    # the ids the sources files define ("## S1. ...", "### S19a.", "- S1: ..."), or any S1/A1 shape if they define none
    ids = set()
    for f in SOURCES:
        if os.path.isfile(f):
            ids |= set(re.findall(r'(?m)^(?:#+|[-*])\s*\**(' + ID[2:-2] + r')\b', open(f, encoding='utf-8').read()))
    return re.compile(r'\b(?:%s)\b' % '|'.join(sorted(ids))) if ids else re.compile(ID)

def quotes(table, SOURCE_ID):
    # (row id, quote) for every source quote in the table's quote and evidence columns
    cols = None
    for line in open(table, encoding='utf-8'):
        if not line.lstrip().startswith('|'):
            cols = None; continue
        cells = [c.strip().replace('\\|', '|') for c in re.split(r'(?<!\\)\|', line.strip())[1:-1]]
        if all(re.fullmatch(r':?-{3,}:?', c) for c in cells if c):
            continue
        if cols is None:   # the header row
            cols = {i: bool(re.search(r'quote', c, re.I)) for i, c in enumerate(cells) if re.search(r'quote|evidence', c, re.I)}; continue
        for i, quote_col in cols.items():
            if i >= len(cells): continue
            last, sourced, skip = 0, any(SOURCE_ID.search(c) for c in cells[1:]), None
            for m in QUOTE.finditer(cells[i]):
                label = cells[i][last:m.start()]
                own = set(re.findall(r'[a-z0-9_-]+', label.lower())) - CONNECTORS
                if SOURCE_ID.search(label): skip = False
                elif own or last == 0 or skip is None or not label.strip(): skip = not quote_col or bool(own) or not sourced
                last = m.end()   # a label of only connectors after a quote keeps that quote's skip
                if skip: continue
                for part in re.split(r'\.\.\.|…|\[[^\]]*\]', m.group(1).replace('[em dash]', '—').replace('[en dash]', '–')):
                    if len(part.split()) >= 3: yield cells[0], part.strip()

if __name__ == '__main__':
    tables = sys.argv[1:] or [t for t in ('review/claim_table.md', 'research/CLAIMS.md') if os.path.exists(t)]
    if not tables:
        print('no claim table yet (review/claim_table.md, research/CLAIMS.md): nothing to check'); sys.exit(0)
    have = [f for f in SOURCES + [TEXTS + '/'] if os.path.exists(f)]
    text = source_text(); ids = source_ids(); ok = set(json.load(open('job.json')).get('quote_ok', [])) if os.path.exists('job.json') else set()
    bad = n = 0
    for t in tables:
        for row, q in quotes(t, ids):
            n += 1
            if norm(q) in text: continue
            if row in ok: print('NOT VERBATIM %s, accepted with job.json quote_ok: "%s"' % (row, q[:100])); continue
            bad += 1; print('NOT VERBATIM %s (%s): "%s"' % (row, t, q[:160]))
    print('%d quotes checked against %s: %s' % (n, ', '.join(have) or 'no research/SOURCES.md', 'all found' if not bad else
          '%d not found word for word; copy the source exactly or mark the line a paraphrase (L6)' % bad))
    sys.exit(1 if bad else 0)
