#!/bin/bash
# Words each role loads at the start of its work: its own instructions plus the studio files they tell it to read at
# that stage, as listed in scripts/reading-budgets.json. Per-job research is not counted; knowledge/ files count at
# their size in this repo. Prints one line per role; a role over its budget gets a WARN line (never a failure).
# usage: scripts/reading-budget.sh            one line per role
#        scripts/reading-budget.sh --files    also each file or section counted, with its words
# Config entries: "path" (whole file), "path § Heading" (that heading to the next one of the same or a higher level),
# "path part N" (part N of the builder prompt template, split at its ===== AFTER lines), and "largest <glob>" (the
# largest file the glob matches, for one product's file of several).
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1
python3 - "${1:-}" <<'PY'
import glob, json, re, sys
detail = sys.argv[1] == "--files"
words = lambda s: len(s.split())
def section(path, head):
    lines, out, level = open(path, encoding="utf-8").read().split("\n"), None, 0
    fenced = False
    for l in lines:
        if l.lstrip().startswith("```"):
            fenced = not fenced
        m = None if fenced else re.match(r"(#{1,6}) (.*)", l)
        if out is not None and m and len(m.group(1)) <= level:
            break
        if out is None and m and m.group(2).strip().startswith(head):
            out, level = [], len(m.group(1))
        if out is not None:
            out.append(l)
    if out is None:
        raise ValueError(f"no heading starting '{head}'")
    return "\n".join(out)
def part(path, n):
    body = open(path, encoding="utf-8").read().split("\n=====\n")[1]
    return re.split(r"\n===== AFTER [A-Z ]+ =====\n", body)[n - 1]
def count(spec):
    if spec.startswith("largest "):
        files = glob.glob(spec[8:])
        if not files:
            raise ValueError("no file matches")
        f = max(files, key=lambda f: words(open(f, encoding="utf-8").read()))
        return f, words(open(f, encoding="utf-8").read())
    m = re.fullmatch(r"(.+?) part (\d)", spec)
    if m:
        return spec, words(part(m.group(1), int(m.group(2))))
    if " § " in spec:
        f, h = spec.split(" § ", 1)
        return spec, words(section(f, h))
    return spec, words(open(spec, encoding="utf-8").read())
cfg = json.load(open("scripts/reading-budgets.json", encoding="utf-8"))
for r in cfg["roles"]:
    total, rows = 0, []
    for spec in r["reads"]:
        try:
            name, n = count(spec)
        except (OSError, ValueError, IndexError) as e:
            print(f"WARN  reading {r['role']}: cannot count {spec}: {e}")
            continue
        total += n
        rows.append(f"        {n:6,}  {name}")
    over = total > r["budget"]
    print(f"{'WARN ' if over else 'info '} reading {r['role']}: {total:,} words"
          + (f", over its budget of {r['budget']:,}" if over else f" (budget {r['budget']:,})"))
    if detail:
        print("\n".join(rows))
PY
