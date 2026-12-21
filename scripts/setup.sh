#!/bin/bash
# One-time studio setup and a health check you can rerun any time. Safe to run repeatedly.
# usage: scripts/setup.sh
start=$(pwd -P)
cd "$(dirname "$0")/.."
ok=1
say() { printf '%-28s %s\n' "$1" "$2"; }
say "Studio version" "$(cat VERSION 2>/dev/null || echo unknown)"
# Claude must run in the studio folder, or the studio's agents do not load (L80).
[ "$start" = "$(pwd -P)" ] && say "Studio folder" "ok" || { say "Studio folder" "WRONG FOLDER: run from $(pwd -P). Type /exit, then cd to that folder and run claude there"; ok=0; }
# The publishing copy is for editing the studio, never for jobs (RELEASING.md). Only this clone's own setting is read.
[ "$(git config --local --get studio.copy 2>/dev/null)" = "publishing" ] && { say "Studio copy" "this is the publishing copy; run demo jobs in the jobs copy (RELEASING.md)"; ok=0; }
[ "$(uname)" = "Darwin" ] && say "macOS" "ok" || { say "macOS" "MISSING: this studio is built and tested for macOS only"; ok=0; }
if command -v node >/dev/null; then v=$(node -p 'process.versions.node.split(".")[0]'); [ "$v" -ge 20 ] && say "Node.js" "ok ($(node --version))" || { say "Node.js" "TOO OLD: need 20 or newer (brew install node)"; ok=0; }; else say "Node.js" "MISSING: brew install node  (or https://nodejs.org)"; ok=0; fi
if command -v python3 >/dev/null; then say "Python 3" "ok ($(python3 --version 2>&1))"; else say "Python 3" "MISSING: xcode-select --install  (or brew install python)"; ok=0; fi
if command -v claude >/dev/null; then cv=$(claude --version 2>/dev/null | awk '{print $1}'); python3 -c "import sys; sys.exit(0 if tuple(map(int,'$cv'.split('.')[:3])) >= (2,1,354) else 1)" 2>/dev/null && say "Claude Code" "ok ($cv)" || { say "Claude Code" "TOO OLD (${cv:-unknown}): Opus 5.6 needs 2.1.354 or newer; run claude update"; ok=0; }; else say "Claude Code" "claude command not found; the studio is run from the claude command in Terminal"; fi
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"; [ -x "$CH" ] || CH="$HOME$CH"
[ -x "$CH" ] && say "Google Chrome" "ok" || { say "Google Chrome" "MISSING: install from https://www.google.com/chrome"; ok=0; }
# Install when the tools are missing, and reinstall when toolkit/package-lock.json changed since the last install.
lockhash=$(shasum -a 256 toolkit/package-lock.json | awk '{print $1}')
if command -v node >/dev/null && { [ ! -d toolkit/node_modules/playwright-core ] || [ "$(cat toolkit/node_modules/.studio-lock-hash 2>/dev/null)" != "$lockhash" ]; }; then
  echo "Installing capture and render tools into toolkit/node_modules (about 400 MB)..."
  (cd toolkit && npm install --no-audit --no-fund --silent) && echo "$lockhash" > toolkit/node_modules/.studio-lock-hash || { say "toolkit install" "FAILED: run (cd toolkit && npm install) and read the error"; ok=0; }
fi
[ -x toolkit/node_modules/ffmpeg-static/ffmpeg ] && say "ffmpeg (bundled)" "ok" || { say "ffmpeg (bundled)" "MISSING: (cd toolkit && npm install)"; ok=0; }
[ -d toolkit/node_modules/playwright-core ] && say "playwright-core" "ok" || { say "playwright-core" "MISSING: (cd toolkit && npm install)"; ok=0; }
if [ ! -f .env ]; then cp .env.example .env; chmod 600 .env; fi
if grep -qE "^OPENROUTER_API_KEY=[\"']?sk-or-" .env 2>/dev/null; then
  scripts/check-openrouter.sh || ok=0
else
  say "OpenRouter key" "NOT SET: put your key in .env (open -e .env), see SETUP in the record-demo skill"; ok=0
fi
command -v pdftotext >/dev/null && say "pdftotext (optional)" "ok" || say "pdftotext (optional)" "not installed; PDF sources will not fetch (brew install poppler)"
command -v yt-dlp >/dev/null && say "yt-dlp (optional)" "ok" || say "yt-dlp (optional)" "not installed; only for a style reference given as a video link (brew install yt-dlp)"
[ -f "$HOME/Library/Application Support/node-terminal/canvas-control/nodeterm.sh" ] && say "NodeTerm" "ok" || say "NodeTerm" "not found (recommended: https://nodeterm.dev); without it the builder runs in a second Terminal window"
# Free space on the studio's disk: reported only, never part of SETUP OK.
free=$(df -g . | awk 'NR==2 {print $4}'); [ "${free:-0}" -ge 20 ] && say "Free disk" "ok ($free GB free)" || say "Free disk" "LOW: $free GB free; a 5-minute job can use about 10 GB, so free space before recording"
# Optional AI caller prerequisites: reported only, never part of SETUP OK.
cables=$(system_profiler SPAudioDataType 2>/dev/null | grep -c -E "BlackHole (2|16)ch:"); webex=no; [ -d /Applications/Webex.app ] || [ -d "$HOME/Applications/Webex.app" ] && webex=yes
if [ "$cables" -ge 2 ] && [ $webex = yes ]; then say "AI caller (optional)" "cables and Webex app found; Setup steps 4 to 8 in references/AI_CALLER.md still apply"
else say "AI caller (optional)" "not set up (cables: $cables of 2 found, Webex app: $webex); only needed for AI caller demos, see references/AI_CALLER.md Setup"; fi
echo; if [ $ok = 1 ]; then echo "SETUP OK"; [ -d jobs ] || echo "First time? In Claude, say: do a test run  (about 5 to 10 minutes, a few cents)"; else echo "SETUP INCOMPLETE: fix the lines above, then rerun scripts/setup.sh"; exit 1; fi
