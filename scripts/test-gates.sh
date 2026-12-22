#!/bin/bash
# Test inputs for a few tool decisions. Each case reproduces a mistake a lesson recorded (a footage key out of time
# order, a cue word "No" that matched an earlier "Now", a last word heard differently) and states what the tool must
# do with it: stop (a non-zero exit) or go on, and one line its output must contain.
# Each case copies toolkit/job-template into a scratch studio, lays the case's folders from scripts/gates/ over it in
# order, and runs one command from the job folder. No key, no Chrome, no ffmpeg, no paid call.
# usage: scripts/test-gates.sh [-v]   prints one line per case that did not behave, nothing when all do; exit 1 on any.
#        -v also prints every case's output.
set -uo pipefail
ROOT=$(cd "$(dirname "$0")/.." && pwd); G="$ROOT/scripts/gates"
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
mkdir -p "$TMP/studio/jobs" "$TMP/studio/toolkit"; : > "$TMP/studio/.demo-studio"
unset OPENROUTER_API_KEY HEYGEN_API_KEY HEYGEN_VOICE_ID   # nothing here may reach a paid service
VERBOSE=0; [ "${1:-}" = "-v" ] && VERBOSE=1
FAILED=0; N=0

# gate <case name> <fixture folders, comma separated> <wanted exit code> <text> <command ...>
#   text: what the output must contain; "A !! B" also means it must not contain B.
gate() {
  local name=$1 dirs=$2 want=$3 text=$4; shift 4
  local job="$TMP/studio/jobs/$name" out="$TMP/$name.out" d got no=
  case "$text" in *' !! '*) no=${text#* !! }; text=${text%% !! *} ;; esac
  N=$((N + 1)); cp -R "$ROOT/toolkit/job-template" "$job"
  for d in ${dirs//,/ }; do cp -R "$G/$d/." "$job/"; done
  (cd "$job" && "$@") > "$out" 2>&1; got=$?
  [ "$VERBOSE" = 1 ] && { echo "== $name (exit $got)"; cat "$out"; }
  if [ "$got" != "$want" ] || ! grep -qF -- "$text" "$out" || { [ -n "$no" ] && grep -qF -- "$no" "$out"; }; then
    echo "$name: exit $got (wanted $want), output $(grep -qF -- "$text" "$out" && echo has || echo lacks) \"$text\"$([ -n "$no" ] && grep -qF -- "$no" "$out" && echo ", and has \"$no\""); last line: $(tail -1 "$out")"
    FAILED=1
  fi
}

# L57 (with L28, L30): a footage key out of time order stops the build; a cue found inside a longer word warns and goes on.
gate cue-prefix   cues,cue_prefix  0 "WARNING cue 'No' in intro matched 'Now'"  python3 lib/fit_report.py
gate cue-dropped  cues,cue_dropped 1 "STOP take1: key"                      python3 lib/fit_report.py

# L55: a last word the speech-to-text heard differently ("three" as "3") still lines up, so the voice cut keeps it
# (the paragraph ends at 3.6 s, not at "in", 3.2 s); the difference still prints.
gate voice-misheard voice,voice_digits 0 'para 1 ends at 3.6'  bash -c 'python3 lib/check_take.py T1 && python3 -c "import json; print(\"para 1 ends at\", json.load(open(\"audio/takes/T1_paras.json\"))[\"spans\"][1][1])"'

# L92: a rough cut or final marker that names an .mp4 posts with that video's length, and never refuses.
gate rough-length length 0 "ROUGH CUT READY: out/rough.mp4 (5:00)"  bash -c 'python3 mkmp4.py 300 && python3 lib/status.py "ROUGH CUT READY: out/rough.mp4"'

# Drawn scenes (build/framing.js): saved measurements of a scene with one planted mistake of each kind; a label cut off
# only while its scene slides away is not a finding, and one the scene lists in framingOk prints with its reason.
gate framing      framing 1 '"Hidden by a person": 39% covered by the analyst !! Sliding away'  node build/framing.js measures.json
gate framing-ok   framing 1 "6 FIX, 1 LOOK, 1 ACCEPTED"  node build/framing.js measures.json

# The finished video (lib/final_check.py): silence where words should be fails, a number written another way does not.
gate final-words    final 0 'FAIL 14 of 22 script words heard'  python3 final.py words
gate final-spelling final 0 'LOOK 21 of 22 script words heard'  python3 final.py words
# deliver.py: a one-word caption followed at once by the next sentence clears first; a caption word that differs fails.
gate final-captions final 0 'PASS 3 captions, 22 words against 22 in the script !! runs into the next'  python3 final.py captions
# the speech-to-text can time a word as starting just before the last one ends: the earlier caption gives way.
gate final-caption-overlap final 0 'PASS 3 captions, 22 words against 22 in the script !! runs into the next'  python3 final.py overlap
gate final-caption-word final 0 'script "printer", caption "scanner"'  python3 final.py captions
gate final-codes    final 0 'not found on screen: https://a.example'  python3 final.py codes
gate final-jumps    final 0 'jumps at [1, 20, 30, 59]'  python3 final.py jumps

# A small change to a finished video (lib/scene_diff.py): later scenes that only start later are the same; a scene nobody
# asked to change that looks different fails, also when the change is two digits wide. A line's new length is evened out
# to whole frames, or every later zoom would be reported.
gate scenes-asked scenes 0 "0 scenes changed that were not asked for"  python3 scenes.py asked
gate scenes-other scenes 1 "NOT ASKED  three"  python3 scenes.py other
gate scenes-small scenes 1 "NOT ASKED  three"  python3 scenes.py small
gate scenes-gap   scenes 0 "gap 0.8233"  python3 scenes.py gap

[ "$VERBOSE" = 1 ] && echo "$N cases"
exit "$FAILED"
