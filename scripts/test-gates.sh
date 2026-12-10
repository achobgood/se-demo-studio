#!/bin/bash
# Test inputs for the checks that stop a build or a take. Each case reproduces a mistake a lesson recorded (a cue word
# "No" that matched an earlier "Now", a paragraph that lost its last word, a new tab during a take, ...) and states
# what the tool must do with it: stop (a non-zero exit) or pass, and one line its output must contain.
# Each case copies toolkit/job-template into a scratch studio, lays the case's folders from scripts/gates/ over it in
# order, and runs one command from the job folder. No key, no Chrome, no paid call: capture scripts run against a
# stand-in browser (scripts/gates/fake_modules), so what they prove is the tool's own decision, not Chrome's events.
# usage: scripts/test-gates.sh [-v]   prints one line per case that did not behave, nothing when all do; exit 1 on any.
#        -v also prints every case's output.
set -uo pipefail
ROOT=$(cd "$(dirname "$0")/.." && pwd); G="$ROOT/scripts/gates"
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
mkdir -p "$TMP/studio/jobs" "$TMP/studio/toolkit"; : > "$TMP/studio/.demo-studio"
cp -R "$G/fake_modules" "$TMP/studio/toolkit/node_modules"
command -v node > /dev/null || echo "node is not installed, so the capture cases cannot pass"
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

# L57 (with L28, L30): a camera or footage key a cue word put in the wrong place stops the build.
gate cue-prefix   cues,cue_prefix  1 "STOP cue 'No' in intro matched 'Now'"  python3 lib/fit_report.py
gate cue-dropped  cues,cue_dropped 1 "STOP take1: key"                      python3 lib/fit_report.py
gate cue-exact    cues,cue_exact   0 "0 MOVED"                               python3 lib/fit_report.py

# L55: a paragraph whose first or last word the voice cut lost stops the voice build. A number word the speech-to-text
# wrote as digits ("three" as "3") is aligned, kept in the cut, and only noted.
VOICE="python3 mkwav.py && python3 lib/check_take.py T1 && python3 lib/build_voice.py T1"
gate voice-cut     voice,voice_cut    1 "EDGE MISMATCH intro"            bash -c "$VOICE"
gate voice-edge-ok voice,voice_cut    0 "accepted with --edge-ok intro"  bash -c "$VOICE --edge-ok intro"
gate voice-digits  voice,voice_digits 0 "EDGE NUMBER route"              bash -c "$VOICE"

# L17: a tab the take's page opens ends the take with a mark (the screencast records only the take's own tab).
gate rec-newtab    browser                   1 "NEW TAB OPENED during take t1 !! FAKE CLICK at 500"  env TAG=rec FAKE_PAGE='{"name":"rec"}' node capture/rec.js t1 capture/takes/newtab.js
gate rec-newtab-dry browser                  1 "TAKE ENDED EARLY"                                    env DRY=1 TAG=rec FAKE_PAGE='{"name":"rec"}' node capture/rec.js t1 capture/takes/newtab.js
gate rec-othertab  browser                   0 "other"  node -e 'const v = require("./capture/checks").newTabVerdict({ url: "https://app.example.com/", opener: "none", sinceInput: 12 }); console.log(v); process.exit(v === "other" ? 0 : 1)'
gate rec-newtab-ok browser,browser_newtab_ok 0 "allowed by job.json new_tab_ok"                     env TAG=rec FAKE_PAGE='{"name":"rec"}' node capture/rec.js t1 capture/takes/newtab.js

# L114, L115: an explorer's own clicks get the deny_click check, and what its script returns is printed with tokens removed.
TABPAGE='{"name":"x1","names":[{"box":[90,90,130,130],"names":["Delete all"]}],"boxes":{"#purge":[100,100,20,20],"#list":[400,400,20,20],"role=button[name=\"Delete all\"]":[100,100,20,20]}}'
gate tab-click       browser 0 "UNSAFE CLICK !! FAKE CLICK"          env FAKE_PAGE="$TABPAGE" node capture/tab.js x1 'await page.click("#purge")'
gate tab-locator     browser 0 "UNSAFE CLICK !! FAKE CLICK"          env FAKE_PAGE="$TABPAGE" node capture/tab.js x1 'await page.getByRole("button", { name: "Delete all" }).click()'
gate tab-mouse       browser 0 "UNSAFE CLICK !! FAKE CLICK"          env FAKE_PAGE="$TABPAGE" node capture/tab.js x1 'await page.mouse.click(105, 105)'
gate tab-mouse-down  browser 0 "UNSAFE CLICK !! FAKE MOUSE DOWN"     env FAKE_PAGE="$TABPAGE" node capture/tab.js x1 'await page.mouse.move(105, 105); await page.mouse.down()'
gate tab-allowed     browser 0 "allowDanger: page.click #purge"      env FAKE_PAGE="$TABPAGE" node capture/tab.js x1 'await page.click("#purge", { allowDanger: true })'
gate tab-safe        browser 0 "FAKE CLICK #list !! UNSAFE"          env FAKE_PAGE="$TABPAGE" node capture/tab.js x1 'await page.click("#list")'
gate tab-scrub       browser 0 "view#REMOVED !! abc123"               env FAKE_PAGE="$TABPAGE" node capture/tab.js x1 'return "opened https://te.example.com/view#cl_token=abc123"'

# L6: a quote in the claim table that is not word for word in the sources stops the check and the FINAL READY marker.
gate quote-paraphrase quotes           1 "NOT VERBATIM N02 (review/claim_table.md)"  python3 lib/quote_check.py
gate quote-ok         quotes,quotes_ok 0 "NOT VERBATIM N02, accepted with job.json quote_ok"  python3 lib/quote_check.py
gate quote-final      quotes           1 "Not posted: a quote in the claim table"     python3 lib/status.py "FINAL READY: out/gate_final.mp4"

# L92: the asked length is a floor. A rough cut or final shorter than job.json asked_seconds is not posted.
gate length-short    length,length_asked 1 "Not posted: out/rough.mp4 is 5:00"         bash -c 'python3 mkmp4.py 300 && python3 lib/status.py "ROUGH CUT READY: out/rough.mp4"'
gate length-accepted length,length_asked 0 "accepted with --shorter-ok"                 bash -c 'python3 mkmp4.py 300 && python3 lib/status.py --shorter-ok "ROUGH CUT READY: out/rough.mp4"'
gate length-enough   length,length_asked 0 "ROUGH CUT READY: out/rough.mp4 !! shorter"  bash -c 'python3 mkmp4.py 425 && python3 lib/status.py "ROUGH CUT READY: out/rough.mp4"'
gate length-unasked  length              0 "no asked length in job.json"                bash -c 'python3 mkmp4.py 300 && python3 lib/status.py "ROUGH CUT READY: out/rough.mp4"'

# L133: no full voice take of the script until lib/word_budget.py has passed, with the voice's measured rate, on this
# script and these takes. The walk paragraph needs about 34 s against a 20 s take (14 s to its last frame).
BUDGET="python3 mkaudition.py && python3 lib/word_budget.py --voice audio/audition/A1.wav --text audio/audition/sample.txt"
GATE="python3 -c 'import sys; sys.path.insert(0, \"lib\"); from word_budget import voice_gate; voice_gate(\"script/speech.txt\"); print(\"voice gate open\")'"
gate budget-unfitted budget         1 "STOP: no full voice take yet: lib/word_budget.py has not run"  python3 lib/take.py T1 google/gemini-tts Iapetus
gate budget-over     budget         1 "STOP: no full voice take yet: lib/word_budget.py found"        bash -c "$BUDGET; $GATE"
gate budget-accepted budget         0 "accepted with --accept walk"                                    bash -c "$BUDGET --accept walk && $GATE"
gate budget-given    budget         1 "ran with --wps, a given rate"                                   bash -c "python3 lib/word_budget.py --wps 2.5 --accept walk && $GATE"
gate budget-stale    budget         1 "changed since lib/word_budget.py last ran"                      bash -c "$BUDGET --accept walk && echo More. >> script/speech.txt && $GATE"
gate budget-audition budget         1 "OPENROUTER_API_KEY is not set !! STOP"                              python3 lib/take.py A2 google/gemini-tts Iapetus --dir audio/audition --text audio/audition/sample.txt
gate budget-notakes  budget,budget_notakes 0 "voice gate open"                                         bash -c "$GATE"

[ "$VERBOSE" = 1 ] && echo "$N cases"
exit "$FAILED"
