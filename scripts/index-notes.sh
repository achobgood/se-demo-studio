#!/bin/bash
# Write INDEX.md for a folder of notes: one row per Markdown file under it (subfolders too), with its word count, the
# date its header states (a "Last verified" or "Last updated" line), its title, and its "##" sections. A job's
# research/ and each knowledge/<product>/ folder get one, so a reader opens only the files it needs.
# The index is written by this script and never edited by hand. For a folder in knowledge/ it also rewrites the product
# catalog, knowledge/CATALOG.md (scripts/notes.py).
# usage: scripts/index-notes.sh <folder>           write <folder>/INDEX.md
#        scripts/index-notes.sh <folder> --check   exit 1 if <folder>/INDEX.md is missing or out of date
set -euo pipefail
DIR=${1:?usage: scripts/index-notes.sh <folder> [--check]}
[ -d "$DIR" ] || { echo "No folder $DIR"; exit 1; }
python3 - "$DIR" "${2:-}" <<'PY'
import os, re, sys
from pathlib import Path
root, check = Path(sys.argv[1]), sys.argv[2] == "--check"
rows = []
for p in sorted(root.rglob("*.md")):
    rel = p.relative_to(root).as_posix()
    if rel == "INDEX.md":
        continue
    text = p.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    title = next((l.lstrip("# ").strip() for l in lines if l.startswith("# ")), "")
    dated = ""
    for l in lines[:20]:
        if re.search(r"last (verified|updated)", l, re.I):
            m = re.search(r"20\d\d-\d\d-\d\d", l)
            if m:
                dated = m.group(0)
                break
    level = next((m.group(1) for l in lines[:25] if (m := re.match(r"- \*\*Level:\*\* (\w+)", l))), "")
    fenced, sections = False, []
    for l in lines:
        if l.lstrip().startswith("```"):
            fenced = not fenced
        elif not fenced and l.startswith("## "):
            sections.append(l[3:].strip())
    holds = title + (". Sections: " + "; ".join(sections) if sections else "")
    holds = holds.replace("|", "/")
    rows.append(f"| `{rel}` | {len(text.split()):,} | {dated} | {level} | {holds[:300]} |")
out = (f"# Index of {root.name}/\n\nWritten by `scripts/index-notes.sh`; do not edit it by hand. Open only the files you "
       "need. Dated is the date the file's header states.\n\n| File | Words | Dated | Level | What it holds |\n|---|---|---|---|---|\n"
       + "\n".join(rows) + "\n")
dst = root / "INDEX.md"
if check:
    if not dst.exists() or dst.read_text(encoding="utf-8") != out:
        sys.exit(f"{dst} is missing or out of date: run scripts/index-notes.sh {root}")
else:
    dst.write_text(out, encoding="utf-8")
    print(f"Wrote {dst}: {len(rows)} files")
PY
case $DIR in knowledge/*) [ -n "${2:-}" ] || python3 scripts/notes.py catalog ;; esac
