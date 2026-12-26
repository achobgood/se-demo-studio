#!/bin/bash
# Find what earlier jobs learned about a product (L90, L103). Read-only: it never writes or moves a file.
# usage: scripts/find-notes.sh <product words...>     for example: scripts/find-notes.sh cloud control
# It answers one question first: does the studio have notes ON this product, or only notes that mention it?
#   1. knowledge/<product>/   the product's own folder
#   2. knowledge/*/areas/     a page about this product inside another product's notes (Meraki as opened from Cloud Control)
#   3. passing mentions, and jobs/*/research/*.md, jobs/*/INTERVIEW.md, jobs/*/job.json, examples/*/*.md: leads only
# A folder or page is "on" the product when the words match its name, or a name on its "Also called:" line (in
# PLATFORM_MAP.md for a folder, in the page itself for a page): every word you typed is in the name, or the whole name is
# in what you typed. "Start from" names only notes on the product, the newest copy by the date the header states.
# The studio root is the nearest folder above the current one that holds .demo-studio, else this script's repo.
set -uo pipefail

[ $# -gt 0 ] || { echo "usage: scripts/find-notes.sh <product words...>   (for example: cloud control)"; exit 2; }
WORDS=$(printf '%s ' "$@" | tr -s ' \t' '\n' | sed '/^$/d')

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

# name_hit <name> [strict]: the words match the name. strict drops the second way round, for page names that are
# ordinary words ("duo security" is not Cloud Control's Security page).
name_hit() {
  local name w nw hit=1
  name=$(printf '%s' "$1" | tr '_/-' '   ' | tr '[:upper:]' '[:lower:]')
  [ -n "${name// /}" ] || return 1
  while IFS= read -r w; do case " $name " in *" $w "*) ;; *) hit=0; break ;; esac; done <<< "$LWORDS"
  [ $hit = 1 ] && return 0
  [ "${2:-}" = strict ] && return 1
  for nw in $name; do printf '%s\n' "$LWORDS" | grep -qxF -- "$nw" || return 1; done
}
# on_product <name> <file with an "Also called:" line> [strict]
on_product() {
  local alias
  name_hit "$1" "${3:-}" && return 0
  [ -f "$2" ] || return 1
  while IFS= read -r alias; do name_hit "$alias" && return 0; done < <(
    head -20 "$2" | sed -n 's/^.*[Aa]lso called:\**[[:space:]]*//p' | sed 's/\.[[:space:]]*$//' | tr ',' '\n')
  return 1
}
stated() {  # the date on the header's "Last verified" or "Last updated" line (a git pull resets file dates)
  local d
  d=$(head -20 "$1" | grep -iE 'last (verified|updated)' | grep -oE '20[0-9]{2}-[0-9]{2}-[0-9]{2}' | head -1)
  printf '%s' "${d:-0000-00-00}"
}
newest() {  # newest <file...>: the file with the newest stated date; the first one wins a tie
  local f d best="" bestd=""
  for f in "$@"; do
    [ -f "$f" ] || continue
    d=$(stated "$f")
    if [ -z "$best" ] || [[ "$d" > "$bestd" ]]; then best=$f; bestd=$d; fi
  done
  [ -n "$best" ] && printf '%s' "$best"
}
words_in() { wc -w < "$1" | tr -d ' '; }
LWORDS=$(printf '%s' "$WORDS" | tr '[:upper:]' '[:lower:]' | grep -vx cisco); [ -n "$LWORDS" ] || LWORDS=cisco

# 1. notes on this product
FOLDERS=""; PAGES=""; MENTIONS=""
for d in knowledge/*/; do
  [ -d "$d" ] || continue
  d=${d%/}; own=0; whole=0
  name_hit "$(basename "$d")" strict && whole=1   # they named the whole product: its INDEX.md lists the pages
  on_product "$(basename "$d")" "$d/PLATFORM_MAP.md" && { FOLDERS="$FOLDERS $d"; own=1; }
  for f in "$d"/areas/*.md; do
    [ -f "$f" ] || continue
    slug=$(basename "$f" .md); how=""
    case $slug in home|inventory|security) how=strict ;; esac
    [ $whole = 0 ] && on_product "$slug" "$f" $how && PAGES="$PAGES $f"
  done
  [ $own = 1 ] && continue
  for f in "$d"/*.md "$d"/areas/*.md; do
    [ -f "$f" ] && has_all "$f" || continue
    case " $PAGES " in *" $f "*) ;; *) MENTIONS="$MENTIONS $f" ;; esac
  done
done
# the product each job's own notes are on: its folder name, its title, or its map's title
job_on() {  # job_on <job folder> <knowledge folder or ""> : true when the job is about the words, or about that folder
  local id
  id="$(basename "$1") $(grep -hoE '"title": *"[^"]*"' "$1/job.json" 2>/dev/null | cut -d'"' -f4) $(grep -m1 '^# ' "$1/research/PLATFORM_MAP.md" 2>/dev/null)"
  id=$(printf '%s' "$id" | tr -c '[:alnum:]\n' ' ')
  name_hit "$id" strict && return 0
  [ -n "$2" ] || return 1
  local nw; id=" $(printf '%s' "$id" | tr '[:upper:]' '[:lower:]') "
  for nw in $(basename "$2" | tr '_-' '  '); do case "$id" in *" $nw "*) ;; *) return 1 ;; esac; done
}

echo "Start from:"
STARTED=0
start_set() {  # start_set <knowledge folder or "">: the newest map and ask routing among that folder and the jobs on it
  local k=$1 name f j c; local -a cands
  for name in PLATFORM_MAP.md ASK_ROUTING.md; do
    cands=(); [ -n "$k" ] && cands+=("$k/$name")
    for j in jobs/*/; do j=${j%/}; [ -f "$j/research/$name" ] && job_on "$j" "$k" && cands+=("$j/research/$name"); done
    [ ${#cands[@]} -gt 0 ] || continue
    f=$(newest "${cands[@]}") || continue
    STARTED=1
    c=$(dirname "$f")/INDEX.md
    [ $name = PLATFORM_MAP.md ] && [ -f "$c" ] && printf '  %-62s read first; it says what each file holds\n' "$c"
    printf '  %-62s %s, %s words: only the sections the index names\n' "$f" "$(stated "$f")" "$(words_in "$f")"
  done
}
for d in $FOLDERS; do start_set "$d"; done
[ -n "$FOLDERS" ] || start_set ""
for f in $PAGES; do
  k=$(dirname "$(dirname "$f")"); slug=$(basename "$f")
  best=$(newest "$f" jobs/*/research/areas/"$slug")
  STARTED=1
  printf '  %-62s %s, %s words: this product'"'"'s own page\n' "$best" "$(stated "$best")" "$(words_in "$best")"
  case " $FOLDERS " in *" $k "*) ;; *)
    echo "      It describes the product as opened from $(basename "$k" | tr '_-' '  '). Open the rest of $k/ only when the demo runs there." ;;
  esac
done
if [ $STARTED = 0 ]; then
  echo "  nothing: no earlier job left notes on this product. Do not start from another product's map."
  echo "  Learn it live, and leave the first notes for it (knowledge/README.md)."
  [ -d knowledge ] && echo "  Products with notes: $(ls -d knowledge/*/ 2>/dev/null | xargs -n1 basename | tr '\n' ' ')"
fi
if [ -n "$MENTIONS" ]; then
  echo
  echo "Passing mentions in another product's notes (a lead for one line, never a starting point):"
  n=0
  for f in $MENTIONS; do n=$((n + 1)); [ $n -le 4 ] && printf '  %s: %s\n' "$f" "$(first_line "$f")"; done
  [ $n -gt 4 ] && echo "  and $((n - 4)) more files"
fi
echo

# 2. job notes and examples, newest first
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

if [ $STARTED = 1 ]; then
  echo "Next, for a video job: copy only what the story uses from the files under \"Start from\" (INDEX.md, the map, the areas/"
  echo "pages in scope, and ask routing) into jobs/<slug>/research/prior/, name it in the researcher brief (the builder gives"
  echo "the same files to its explorers), and re-check each fact live before it reaches the storyboard."
fi
