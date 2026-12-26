#!/bin/bash
# Find what earlier jobs learned about a product (L90, L103). Read-only: it never writes or moves a file.
# usage: scripts/find-notes.sh <product words...>     for example: scripts/find-notes.sh cloud control
# scripts/notes.py answers first: which notes are ON this product (by any of its names), how well it is known, and so
# how much to explore. Then come leads: jobs, interviews and examples that hold every word.
# The studio root is the nearest folder above the current one that holds .demo-studio, else this script's repo.
set -uo pipefail

[ $# -gt 0 ] || { echo "usage: scripts/find-notes.sh <product words...>   (for example: cloud control)"; exit 2; }
WORDS=$(printf '%s ' "$@" | tr -s ' \t' '\n' | sed '/^$/d')

HERE=$(cd "$(dirname "$0")" && pwd)
ROOT=$PWD
while [ "$ROOT" != "/" ] && [ ! -e "$ROOT/.demo-studio" ]; do ROOT=$(dirname "$ROOT"); done
[ -e "$ROOT/.demo-studio" ] || ROOT=$(cd "$(dirname "$0")/.." && pwd)
cd "$ROOT" || exit 1

# has_all <file>: true when the file holds every word
has_all() {
  local w
  while IFS= read -r w; do grep -qiF -- "$w" "$1" || return 1; done <<< "$WORDS"
}
# first_line <file> [nonum]: the first line holding every word, else the first holding the first word
first_line() {
  awk -v nonum="${2:-}" -v words="$(printf '%s' "$WORDS" | tr '\n' ' ')" '
    BEGIN { n = split(tolower(words), w, " ") }
    { l = tolower($0); all = 1
      for (i = 1; i <= n; i++) if (index(l, w[i]) == 0) { all = 0; break }
      p = (nonum ? "" : FNR ": ") $0
      if (all) { print p; found = 1; exit }
      if (!any && index(l, w[1]) > 0) any = p }
    END { if (!found && any) print any }' "$1" | cut -c1-120
}
mtime() { stat -f %m "$1" 2>/dev/null || stat -c %Y "$1"; }
row() {  # row <file> [numbered extract to take the matching line from]
  printf '  %s  %5s lines  %s\n' "$(date -r "$1" +%Y-%m-%d)" "$(wc -l < "$1" | tr -d ' ')" "$1"
  if [ $# -gt 1 ]; then printf '      %s\n' "$(first_line "$2" nonum)"; else printf '      %s\n' "$(first_line "$1")"; fi
}

echo "Notes for: $(printf '%s ' "$@")(studio root: $ROOT)"
echo "These are maps, not facts: re-check every fact live before you build on it (L90)."
echo

python3 "$HERE/notes.py" start "$@" || exit 1
echo

# job notes and examples, newest first
LIST=$(mktemp); trap 'rm -f "$LIST" "$LIST.j"' EXIT
for f in jobs/*/research/*.md jobs/*/INTERVIEW.md examples/*/*.md; do
  [ -f "$f" ] && has_all "$f" && echo "$(mtime "$f") $f" >> "$LIST"
done
for f in jobs/*/job.json; do  # only the title and app_url fields count
  [ -f "$f" ] || continue
  grep -nE '"(title|app_url)"' "$f" | sed 's/^\([0-9]*\):/\1: /' > "$LIST.j"
  has_all "$LIST.j" && echo "$(mtime "$f") $f" >> "$LIST"
done
echo "Job research, interviews, and examples, newest first:"
[ -d jobs ] || echo "  no jobs here (this copy has no jobs/ folder; the publishing copy never does)"
if [ -s "$LIST" ]; then
  sort -rn "$LIST" | while read -r _ f; do
    if [ "${f##*/}" = job.json ]; then
      grep -nE '"(title|app_url)"' "$f" | sed 's/^\([0-9]*\):/\1: /' > "$LIST.j"; row "$f" "$LIST.j"
    else row "$f"; fi
  done
else
  echo "  none for these words"
fi
echo

echo "Next, for a video job: copy only what the story uses from the files under \"Start from\" (INDEX.md, the map, the areas/"
echo "pages in scope, and ask routing) into jobs/<slug>/research/prior/, name it in the researcher brief (the builder gives"
echo "the same files to its explorers), and re-check each fact live before it reaches the storyboard."
