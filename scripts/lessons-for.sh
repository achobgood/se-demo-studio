#!/bin/bash
# Print the lessons one file cites, so a session reads the stories behind its rules right before it uses them.
# usage: scripts/lessons-for.sh <file>      for example: scripts/lessons-for.sh jobs/<slug>/PROMPT_STORYBOARD.md
# It finds every citation in the file, as (L7) or "L1 to L3", and prints each of those lessons whole from
# .claude/skills/record-demo/references/LESSONS_LEARNED.md, in number order. A retired lesson prints as its one line.
set -euo pipefail
FILE=${1:?usage: scripts/lessons-for.sh <file>}
[ -f "$FILE" ] || { echo "No file $FILE"; exit 1; }
LESSONS="$(cd "$(dirname "$0")/.." && pwd)/.claude/skills/record-demo/references/LESSONS_LEARNED.md"
python3 - "$FILE" "$LESSONS" <<'PY'
import re, sys
path, lessons_path = sys.argv[1], sys.argv[2]
text = open(path, encoding="utf-8").read()
cited = {int(n) for n in re.findall(r"\bL(\d+)\b", text)}
for a, b in re.findall(r"\bL(\d+) to L(\d+)\b", text):
    cited |= set(range(int(a), int(b) + 1))
blocks, number = {}, None
for line in open(lessons_path, encoding="utf-8").read().splitlines():
    m = re.match(r"L(\d+)\. ", line)
    if m:
        number = int(m.group(1)); blocks[number] = [line]
    elif line.startswith("## "):
        number = None
    elif number is not None:
        blocks[number].append(line)
found = [n for n in sorted(cited) if n in blocks]
out = ["\n".join(blocks[n]).rstrip() for n in found]
print(f"Lessons cited in {path}: {len(found)}, {len(' '.join(out).split())} words. Background for your judgement, not a checklist.\n")
print("\n".join(out))
missing = sorted(cited - set(blocks))
if missing:
    print("\nCited but not in the lessons file: " + ", ".join(f"L{n}" for n in missing))
PY
