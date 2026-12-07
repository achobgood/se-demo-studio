#!/bin/bash
# Split a job's filled PROMPT.md in three at the lines "===== AFTER EXPLORATION =====" and
# "===== AFTER STORYBOARD =====": PROMPT.md (launch to the census checkpoint), PROMPT_STORYBOARD.md (read once the
# owner has answered the census checkpoint), and PROMPT_AFTER_STORYBOARD.md (read when STORYBOARD APPROVED arrives).
# Run it once, after filling the template.
# usage: scripts/split-prompt.sh <job-slug>
# Each marker line and the blank lines just above it are dropped. Nothing is written if any part still holds "{{".
# A prompt filled from a template before 0.7.0 has only the AFTER STORYBOARD line and is split in two, as before.
# A job that is already split (no marker, PROMPT_AFTER_STORYBOARD.md present) is left as it is.
set -euo pipefail
cd "$(dirname "$0")/.."
SLUG=${1:?usage: scripts/split-prompt.sh <job-slug>}
DIR=jobs/$SLUG
[ -d "$DIR" ] || { echo "No job $SLUG"; exit 1; }
[ -f "$DIR/PROMPT.md" ] || { echo "$DIR/PROMPT.md is missing: fill the builder prompt template first"; exit 1; }
python3 - "$DIR" <<'PY'
import os, sys
job = sys.argv[1]
MARKS = [("===== AFTER EXPLORATION =====", "PROMPT_STORYBOARD.md"), ("===== AFTER STORYBOARD =====", "PROMPT_AFTER_STORYBOARD.md")]
src = os.path.join(job, "PROMPT.md")
lines = open(src, encoding="utf-8").read().splitlines(keepends=True)
found = []
for mark, name in MARKS:
    at = [i for i, l in enumerate(lines) if l.rstrip("\r\n") == mark]
    if len(at) > 1:
        sys.exit(f"{src} has {len(at)} '{mark}' lines (lines {', '.join(str(i + 1) for i in at)}); it needs exactly one")
    if at:
        found.append((at[0], mark, os.path.join(job, name)))
if not found:
    if os.path.exists(os.path.join(job, "PROMPT_AFTER_STORYBOARD.md")):
        print(f"{job} is already split: {src} has no marker and PROMPT_AFTER_STORYBOARD.md exists. Nothing to do."); sys.exit(0)
    sys.exit(f"{src} has no '{MARKS[1][0]}' line and there is no PROMPT_AFTER_STORYBOARD.md: fill the current builder prompt template again")
if found[-1][1] != MARKS[1][0] or [f[0] for f in found] != sorted(f[0] for f in found):
    sys.exit(f"{src} needs '{MARKS[0][0]}' before '{MARKS[1][0]}': fill the current builder prompt template again")
for _, _, dst in found:
    if os.path.exists(dst):
        sys.exit(f"{dst} already exists while {src} still has its marker: move it aside, then run this again")
cuts = [f[0] for f in found]
ends = cuts[1:] + [len(lines)]
pieces = [(src, lines[:cuts[0]], 1)] + [(dst, lines[c + 1:e], c + 2) for (c, _, dst), e in zip(found, ends)]
for _, part, _ in pieces:
    while part and not part[-1].strip():
        part.pop()
    if part and not part[-1].endswith("\n"):
        part[-1] += "\n"
problems = [f"{src} line {n}: still holds '{{{{': {l.strip()[:80]}"
            for _, part, first in pieces for n, l in enumerate(part, first) if "{{" in l]
if problems:
    print("\n".join(problems))
    sys.exit("Unfilled slots, so nothing was written. Fill them in PROMPT.md, then run this again.")
for path, part, _ in pieces[1:] + pieces[:1]:  # PROMPT.md last, so an interruption leaves it whole
    open(path + ".tmp", "w", encoding="utf-8").write("".join(part))
    os.replace(path + ".tmp", path)
print(f"Split {src}: " + ", ".join(f"{os.path.basename(p)} {len(''.join(part).split())} words" for p, part, _ in pieces))
PY
