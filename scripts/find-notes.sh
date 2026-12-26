#!/bin/bash
# Show what earlier jobs learned (L90, L103). Read-only: it never writes or moves a file.
# usage: scripts/find-notes.sh [words to search the jobs for]     for example: scripts/find-notes.sh cloud control
# It prints the product catalog (scripts/notes.py), and the jobs, interviews and examples that hold every word. It does
# not choose: the reader decides which rows fit the request.
# The studio root is the nearest folder above the current one that holds .demo-studio, else this script's repo.
set -uo pipefail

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

echo "Product notes (studio root: $ROOT)"
echo "These are maps, not facts: re-check every fact live before you build on it (L90)."
echo

python3 "$HERE/notes.py" show || exit 1
echo
echo "Choose the rows that fit the request yourself: by any name, by family, or because the story needs that product too. No row"
echo "that fits means the product is new here. A product can have two rows: \"inside X\" describes it as opened from X, with that"
echo "demo's sign-in and data. Start from the row for the demo they will use (on its own, unless they name X); the other is a lead."
[ $# -gt 0 ] || exit 0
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
echo "Jobs and examples that hold every one of these words ($*), newest first (leads, not notes on the product):"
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
