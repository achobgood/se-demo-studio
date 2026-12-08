# Storyboard gate: no story candidate is dropped without a reason someone can check (L123).
# Every candidate in research/STORY_CANDIDATES.md (a heading such as "### C7. Title") must appear either in the
# storyboard's shot list (a table with a "Candidate" column) or in its "## Not used" table, whose rows are
# | Candidate | Reason kind | Reason |. A reason is one of three kinds:
#   owner  quotes the owner word for word, in double quotes, as research/OWNER_DECISIONS.md records it
#   rule   quotes a rule word for word from the builder prompt (PROMPT.md and its split parts), research/PRODUCT_UNDERSTANDING.md, or CISCO_CLAIM_RULES.md
#   live   a live check from the last 24 hours that shows the beat gone or broken: its date (YYYY-MM-DD), time
#          (HH:MM), what was seen, and "tried:" with the fix looked for (another record, path, or day's research)
# "Not seen today", "no time", or "simpler" are not reasons: re-check the beat and use it. Quotes need 3+ words.
# status.py runs this before it posts STORYBOARD READY.
# usage: python3 lib/storyboard_check.py   (run from the job folder; exit 0 = every candidate accounted for)
import re, sys
from datetime import datetime, timedelta
from pathlib import Path

HEADING = re.compile(r'^(#{1,6})\s+(.*)$')
CAND = re.compile(r'^#{2,4}\s+(C\d+)\b')
ID = re.compile(r'\bC\d+\b')
QUOTE = re.compile(r'["“]([^"“”]+)["”]')


def norm(s):
    s = s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
    return re.sub(r'\s+', ' ', s).strip().lower()


def read(p):
    p = Path(p)
    return p.read_text() if p.exists() else ''


def cells(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]


def tables(lines):
    """Yield (header cells, [row cells]) for each Markdown table."""
    i = 0
    while i < len(lines):
        if lines[i].lstrip().startswith('|') and i + 1 < len(lines) and set(lines[i + 1].strip()) <= set('|-: '):
            head, rows, i = cells(lines[i]), [], i + 2
            while i < len(lines) and lines[i].lstrip().startswith('|'):
                rows.append(cells(lines[i]))
                i += 1
            yield head, rows
        else:
            i += 1


def section(lines, title):
    """Lines under the heading whose text starts with title, to the next heading of the same or a higher level."""
    out, level = None, 0
    for line in lines:
        m = HEADING.match(line)
        if out is not None and m and len(m.group(1)) <= level:
            break
        if out is not None:
            out.append(line)
        elif m and m.group(2).strip().lower().startswith(title):
            out, level = [], len(m.group(1))
    return out


def quoted_in(reason, source, min_words=3):
    src = norm(source)
    quotes = [q for q in QUOTE.findall(reason) if len(q.split()) >= min_words]
    return bool(quotes) and all(norm(q) in src for q in quotes), quotes


def main():
    cand_text = read('research/STORY_CANDIDATES.md')
    board = read('research/STORYBOARD.md')
    if not cand_text:
        sys.exit('NO CANDIDATES: research/STORY_CANDIDATES.md is missing')
    if not board:
        sys.exit('NO STORYBOARD: research/STORYBOARD.md is missing')
    candidates = []
    for line in cand_text.splitlines():
        m = CAND.match(line)
        if m and m.group(1) not in candidates:
            candidates.append(m.group(1))
    lines = board.splitlines()
    not_used_lines = section(lines, 'not used')
    problems = []
    if not_used_lines is None:
        problems.append('no "## Not used" section: list every candidate the shot list does not use, with its reason')
        not_used_lines = []
    used = set()
    for head, rows in tables(lines):
        low = [h.lower() for h in head]
        if 'candidate' in low and 'reason kind' not in low:
            col = low.index('candidate')
            for r in rows:
                if col < len(r):
                    used.update(ID.findall(r[col]))
    dropped = {}
    for head, rows in tables(not_used_lines):
        for r in rows:
            if len(r) < 3:
                problems.append(f'Not used row needs | Candidate | Reason kind | Reason |: {" | ".join(r)}')
                continue
            for cid in ID.findall(r[0]):
                dropped[cid] = (r[1].strip().lower(), ' | '.join(r[2:]))
    owner = read('research/OWNER_DECISIONS.md')
    studio_rules = Path(__file__).resolve().parents[3] / '.claude/skills/record-demo/references/CISCO_CLAIM_RULES.md'
    prompts = [f for f in ('PROMPT.md', 'PROMPT_STORYBOARD.md', 'PROMPT_AFTER_STORYBOARD.md') if Path(f).exists()]
    rules = '\n'.join(read(f) for f in prompts) + '\n' + read('research/PRODUCT_UNDERSTANDING.md') + '\n' + read(studio_rules)
    now = datetime.now()
    for cid in candidates:
        if cid in used and cid in dropped:
            problems.append(f'{cid}: in the shot list and in Not used; keep it in one')
        elif cid not in used and cid not in dropped:
            problems.append(f'{cid}: in neither the shot list (Candidate column) nor Not used')
    for cid, (kind, reason) in dropped.items():
        if cid not in candidates:
            problems.append(f'{cid}: in Not used but not a heading in research/STORY_CANDIDATES.md')
            continue
        if cid in used:
            continue
        if kind == 'owner':
            ok, qs = quoted_in(reason, owner)
            if not ok:
                problems.append(f'{cid}: owner reason must quote research/OWNER_DECISIONS.md word for word (3+ words in'
                                f' double quotes); not found: {qs or "no quote"}')
        elif kind == 'rule':
            ok, qs = quoted_in(reason, rules)
            if not ok:
                problems.append(f'{cid}: rule reason must quote PROMPT.md, PRODUCT_UNDERSTANDING.md, or'
                                f' CISCO_CLAIM_RULES.md word for word (3+ words in double quotes); not found: {qs or "no quote"}')
        elif kind == 'live':
            d = re.search(r'\b(\d{4}-\d{2}-\d{2})\b', reason)
            t = re.search(r'\b(\d{1,2}):(\d{2})\b', reason)
            if not (d and t):
                problems.append(f'{cid}: live reason needs the check\'s date (YYYY-MM-DD) and time (HH:MM)')
            else:
                when = datetime.strptime(d.group(1), '%Y-%m-%d').replace(hour=int(t.group(1)), minute=int(t.group(2)))
                if now - when > timedelta(hours=24) or when - now > timedelta(minutes=5):
                    problems.append(f'{cid}: live check {d.group(1)} {t.group(0)} is not from the last 24 hours;'
                                    ' re-check it now')
            if 'tried:' not in reason.lower():
                problems.append(f'{cid}: live reason needs "tried:" with the fix looked for before dropping it')
        else:
            problems.append(f'{cid}: reason kind "{kind}" is not owner, rule, or live')
    if problems:
        print(f'STORYBOARD CHECK FAILED: {len(problems)} problems')
        for p in problems:
            print('  ' + p)
        sys.exit(1)
    print(f'STORYBOARD CHECK OK: {len(candidates)} candidates, {len(used & set(candidates))} in the shot list,'
          f' {len(set(dropped) - used)} not used with a checkable reason')


if __name__ == '__main__':
    main()
