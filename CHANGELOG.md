# Changelog

What changed in each studio version, newest first. Your version is in the `VERSION` file and on the first line
that `scripts/setup.sh` prints.

## 0.10.0 (2026-12-26)

- Product notes are organised to grow. `knowledge/CATALOG.md` lists every product with its other names, family, and level
  (Spotted, Mapped, Filmed). `scripts/find-notes.sh` shows it and the session chooses what fits the request.
- Cloud Control's large pages are split into 30 area pages, word for word apart from two outdated lines; its main map is now one short page.
- New notes: Webex (Control Hub, Contact Center, AI Agent Studio, Calling).
- How much to explore is the builder's judgement, from what the notes hold and what the story needs; it says why.
- Review: one round over the whole video, a second over only the scenes that changed, then one last full pass.
- `scripts/job-cost.py <slug>` prints a job's Claude use by stage at list price; the builder asks before it goes well over
  `claude_target_usd` in job.json. The studio settings pre-approve the command.
- New skill `explore-product`: answers questions about a product's live interface, or checks what changed, without making a
  video, and saves what it learns to the notes.

## 0.9.2 (2026-12-26)

- Cloud Control notes: ThousandEyes readings from 2026-12-21 in `knowledge/cloud-control/areas/thousandeyes.md`, with two
  candidate demo flows (one Mexico City uplink down while its twin is clean, and a Jira outage that asks "network or
  app?"), more places to redact, and a warning that opening an event sends a summarization request by itself. Inventory
  counts from the same day are in `areas/inventory.md`. Notes only: nothing in how the studio works has changed.

## 0.9.1 (2026-12-22)

- Test run: Cisco's chat greeting no longer shows in the first seconds of the video. `capture/rec.js` now adds a take
  script's `module.exports.css` before the screencast starts.
- Spending cap: a voice call whose price was not ready counted as $0 for good. The price is now looked up again before
  the next paid call and in `lib/spend.py`, and kept in the job's `logs/prices.json`.
- Build time in the docs is now about 1 to 1.5 hours, depending on video length and demo complexity.

## 0.9.0 (2026-12-21)

- The studio runs on Opus 5.6 (`claude-opus-5-6`), high effort, in every session and agent (owner decision 2026-12-21,
  after storyboard replays, a motion scene, the test run, and a live exploration on it). It needs Claude Code 2.1.354
  or newer: `scripts/setup.sh` now stops on an older version. An Enterprise organization may have to allow Opus 5.6.
- demo-explorer.md: each suggested demo flow gives the load time of every screen in it.
- Motion look (owner decision 2026-12-21): the builder prompt's motion paragraph now says "Make visuals look better.",
  and MOTION.md § Look asks for shaded solids with soft shadows instead of flat line drawings. The solid ground and the
  four firm rules are unchanged. STAGE_ENGINE.md § Drawings on the world says how to build solids with the studio's own
  engine. In a side-by-side test of one 9-second segment, the line raised Claude use by about a fifth.
- Drawn scenes: `node build/render.js framing` lists labels, people and objects that are covered, cut off, off their card
  or under 28 px, with a marked still of each (new `build/framing.js`; a stage's `framingOk` accepts one on purpose).
- Finished video: new `lib/final_check.py` (with `lib/scan_code.swift`) checks that the file plays, its size, length and
  loudness, that every scripted word is heard, single-frame jumps in drawn scenes, scan codes against job.json
  `scan_code`, and captions against the script. Listening costs well under 2 cents for a five-minute film, inside the cap.
- `lib/deliver.py`: a caption stays up to 0.7 s past its last word and never runs into the next one. `lib/mix.py`: a music
  window marked `"under"` starts at -18 dB. Existing jobs mix as before.
- Builder prompt: watch a rough version of the whole film before the final render. REDO.md: keep the approved order.
  Both owner decisions of 2026-12-21. Nine new cases in `scripts/test-gates.sh`. Template files changed: build/render.js,
  build/stage.js, lib/deliver.py, lib/mix.py, job.json.
- Small changes to a finished video: new `references/SMALL_CHANGE.md` (a reworded line, a word said wrong, on-screen text,
  or a zoom, with footage the job already has: no storyboard, no sign-in, the next numbered version) and new
  `lib/scene_diff.py`, which fails when a scene nobody asked to change looks different. SKILL.md Step 0, SUPERVISING.md,
  and INTERVIEW.md point to it. Four new cases in `scripts/test-gates.sh`.
- MOTION.md § Look: a status name on a finished picture (such as `needs_bind`) goes small under its plain meaning, not
  before it.
- Owner decisions: the title card draws its kicker, heading, and sub line only. `build/scenes.js` (kind `mixed`:
  merge by hand) no longer draws the "About this video" block, and `build/story.js` (kind `job`, so existing jobs
  keep theirs) no longer has the line for it. No "simulated" label on a caller a model plays (`lib/call_lines.py`
  comment, PIPELINE.md, L136). Guidance no longer says every subagent runs Opus, and `.claude/settings.json` no longer
  sets `CLAUDE_CODE_SUBAGENT_MODEL`. `lib/frozen_time.py` lists a still picture only when it is longer than 10 s
  (was 3 s or more). No working-time limit: `hours` is gone from job.json, the interview, and the builder prompt.
- Lessons file: 22 more lessons that are out of date, done by a tool, or folded into another lesson are one-line
  stubs (28 of 137 in all; numbers are never reused), 27 that a tool or a step rule now carries are two lines each,
  and L10, L22, L106, and L107 moved to knowledge/, MODELS.md, and RELEASING.md. The file drops from 8,729 to 7,466
  words. Its header says where a new lesson goes, in three lines.
- Reading order: the orchestrator and the builder start a product's knowledge from its `INDEX.md`. The redo steps,
  the test run, and the second-builder section moved out of INTERVIEW.md, SKILL.md, and SUPERVISING.md into new
  `references/REDO.md`, `TEST_RUN.md`, and `SECOND_BUILDER.md`, read only when used. The how-to-capture bullets
  moved to the builder prompt's part 3 § Takes. Marker rows in SUPERVISING.md send the supervisor back to the
  section for that step. CLAUDE.md is 429 words (was 517).
- Three rules that failed again in real jobs now sit at the step that uses them: the builder keeps the friction log
  from the first hour (new jobs start with an empty `logs/friction.md`), a job in the wrong folder is a stop, and the
  claim checker checks the storyboard for story fit and for mirrored pairs (L98).
- `lib/timeline.py`: a camera key that is not later than the key before it stops the build with `STOP <clip>: key
  ...` (it was dropped with a warning). A cue found inside a longer word still only warns.
- `lib/check_take.py`: up to three words heard differently inside one paragraph ("three" as "3", "ISE" as "ice")
  line up by position, so the voice cut keeps a paragraph's first or last word (L55). The difference still prints.
- `capture/tab.js` removes tokens from what an explorer script returns (L115). `lib/status.py` adds the video's
  length to the end of a `ROUGH CUT READY:` or `FINAL READY:` line that names an `.mp4`. It never refuses the line.
- New `scripts/test-gates.sh` with four small cases for the tool changes above; `scripts/check-repo.sh` runs it.
  Template files changed (kind `template`): capture/tab.js, lib/call_lines.py, check_take.py, frozen_time.py,
  status.py, timeline.py.
- The census is gone (owner decision, L109): no `research/CENSUS.md` table, no `lib/census_check.py`, and no owner
  stop between exploring and the storyboard. The builder's rule is now one sentence: "Before choosing a story, look
  once at every area of the product, using the docs and recent notes as your map, then go deeper only where it could
  change your choice or prove the chosen workflow works end to end with the demo data." Storyboard approval is the
  owner's one required stop. The builder reads `PROMPT_STORYBOARD.md` once it has looked at every area. A job already
  under way keeps its own `lib/census_check.py` and `research/CENSUS.md`; nothing reads them any more.
  `lib/email_check.py` still lists email addresses for the session that tidies the notes, and
  `scripts/check-repo.sh` still refuses a push with an address in it.
- The "Not used" table is gone (owner decision, L123): no Candidate column, no three kinds of quoted reason, no
  `lib/storyboard_check.py`, and `lib/status.py` posts STORYBOARD READY without a check. What stays is one line:
  "Not seen today" is never a reason to drop a beat. The storyboard names a real runner-up story when there was one.
- The asked length is a target, not a floor (owner decision, L92): the builder aims for about that length, a little
  over or under by its own judgement, and never far below. The interview no longer asks for a hard ceiling, and the
  builder prompt has no runtime-ceiling slot.
- A short storyboard hand-off (owner decision; L124, L78, L58): `STORYBOARD_READY.md` holds the story in three
  sentences, the shot list with timings, the full draft talk track, the planned state changes, and only the
  questions the builder cannot settle itself. No question per chapter and no contact sheet. What the demo leaves
  out, off-screen events, and the Motion decisions list stay in `research/STORYBOARD.md`. The blur list is shown
  once, before the first redaction box is measured. The copy check and the claim check still run first. The parts
  for motion segments are unchanged.
- A shorter interview (owner decision): seven questions are asked (1 product and environment, 2 kind and length,
  3 audience, 5 story, 6 must show or avoid, 7 how far the demo may act, 10 internal or for customers). The other
  ten use their defaults, read back in a few lines for the person to correct, and are asked only when the story needs
  them. Question numbers are unchanged.
- The builder reads the lessons each part of its prompt cites, at the start of that part (owner decision): the new
  `scripts/lessons-for.sh <file>` prints them (32, 24, and 33 lessons for the three parts; about 2,200, 1,700, and
  2,100 words). Background for its judgement, not a checklist. Before this, the builder prompt said to read a
  lesson only before departing from its rule, and builders almost never opened the file. A long builder is
  summarized several times (the December builder three times), so one read at the start would not last. The
  studio's CLAUDE.md, SKILL.md, and the lessons file's own header say the same thing.
- A new `copy-reader` agent reads the draft talk track and on-screen text at the storyboard, knowing nothing else
  about the job, and lists the lines that sound written, not said (mirrored pairs, "X, not Y" turns, tidy closing
  lines, slogans), each with a plain rewrite, in `review/copy_read.md`. It reports and never blocks: the builder
  decides. It has two tools (Read, Write) and skips CLAUDE.md, like the blind reader. The claim checker no longer
  looks for mirrored pairs. Tested on the four replay storyboards: 22 of the 23 lines counted by hand (L98).
- The explorer, researcher, consolidator, and claim checker each have a `tools:` list, made from the tools they
  used in every past run (Bash, Read, Write, Edit; the explorer also Monitor and TaskStop; the researcher also
  WebSearch and WebFetch). Each used to start at about 52,000 to 54,000 tokens and now starts at 10,600 to 15,400.
  They still read CLAUDE.md, which carries the rules on secrets, sign-in pages, and demo environments.
- Reuse the open tab first (owner decision 2026-12-11): a tag with no tab of its own adopts the first untagged tab on
  job.json `app_match` that is not a sign-in page, in place with no page load, as `ADOPT=` does. It opens a new tab
  only when every such tab carries another tag, so parallel explorers still each get one. The tag is set only if the
  tab is still untagged at that moment, so two tags starting together never share it. `--close` untags an adopted
  tab (the owner's signed-in tab, or one `ADOPT=` named) instead of closing it, with or without `sso`. The same tab
  picking serves `rec.js`, `park.js`, `probe.js`, and `themecheck.js`. Template files changed (kind `template`):
  capture/cdp.js, tabs.js, tab.js (header).
- No write guard, no blocked clicks, no never-open list (owner decision 2026-12-11, L113, L114): "There's nothing to
  guard against." `capture/guard.js` is gone, and `tab.js`, `rec.js`, and `themecheck.js` no longer block the
  product's non-GET requests (the block stopped Cloud Control's cross-launch to Splunk, whose sign-in hand-off sends
  POSTs). The job.json `guard` and `deny_click` keys and `GUARD=off` are gone; `click`, `clickLoc`, and `safeClick`
  no longer refuse a name on a list, and `allowDanger` and `C.dangerAt` are gone. `safeClick` still clicks one
  element by role and exact name and refuses none or several. The explorer's never-open rules, the builder prompt's
  "set `guard` and `deny_click`" step, and the Cloud Control deny list are gone. A job's old keys are ignored, and an
  upgraded job keeps its unused `capture/guard.js`. Template files changed (kind `template`): capture/cdp.js, rec.js,
  tab.js, themecheck.js; capture/guard.js removed.
- Guidance words: 48,469 at 0.8.1, 47,714 now (23 files; the new copy-reader agent file is one of them).

## 0.8.1 (2026-12-09)

- `capture/rec.js` sets the Chrome window to 1920x1200 before a take (a narrower window cropped the right of every
  frame), and a take whose frames change width because the window was resized mid-take ends with WINDOW RESIZED and
  exit 1. The test run's take jumps to the top of the page at once instead of scrolling there.
- Cloud Control notes: Home (Assistant, Canvas, Actions, notifications) and Inventory moved out of
  `PLATFORM_MAP.md` into `areas/home.md` and `areas/inventory.md`, no fact changed (the main file drops from 17,738
  to 12,323 words). Explorers and the job setup read those files only when the story drives those pages.
- `scripts/find-notes.sh` finds a product's knowledge folder when the words add another product to its name
  ("splunk cloud control" finds `cloud-control`), lists `areas/` files for a folder that only mentions the words, and
  its last line names the `areas/` files. Cloud Control area files point to `home.md` for the Assistant (found by
  the 0.8.1 blind test).

## 0.8.0 (2026-12-09)

- Storyboard gate (L123): the shot list names the story candidate each shot uses, and a "Not used" table gives every
  other candidate a checkable reason (owner quote, quoted rule, or a live check within 24 hours with the fix tried).
  New `lib/storyboard_check.py`; `lib/status.py` refuses STORYBOARD READY until it passes. Both are kind `template`.
  Builder prompt § From exploration to storyboard, steps 4 and 5.
- Edit and late changes (L124 to L128, the 2026-12-08 retro pass): the storyboard asks keep, shorten, or cut per
  chapter, and the interview asks about the opening apart from motion inside the demo; `capture/probe.js` sends an
  AI question several times off camera and prints GO or NO-GO before its take, each run logged; the blur list is confirmed before the first redaction box; a late motion segment gets a
  second builder with a file split and a handoff file (SUPERVISING.md); takes park next to the filmed state.
- Cue words: `W()` in `lib/timeline.py` and `build/engine.js` matches a word the speech-to-text split in two or
  three; `lib/fit_report.py` prints every cue with its sentence and flags MOVED against `build/cue_map.json`;
  `lib/lint_timeline.py` flags a camera key at a literal time in `build/story.js`.
- `lib/build_clips.py` skips a clip whose inputs did not change (`--force` rebuilds); `lib/redact.py` refuses a clip
  it already blurred until it is rebuilt; `build/render.js` takes several times in one argument and stops on a time
  that is not a number. Template files changed (all kind `template`): build/engine.js, render.js, capture/park.js,
  lib/build_clips.py, fit_report.py, lint_timeline.py, redact.py, timeline.py, new capture/probe.js; the comment in
  build/story.js (kind `job`, so existing jobs keep theirs).
- Narration that sounds like a sales SE, by design (L129 to L135): the claim rules, CISCO_CLAIM_RULES.md, and the
  claim checker expect vendor value claims, said in the SE's own words with the source kept in the claim table; no
  attribution, hedges, fine print, or reservation sentences in speech, and no end-card fine print by default. The
  checker flags only what is false, contradicted by the screen, or a real risk for the owner. `lib/lint_copy.py`
  adds `attribution` and `disclaimer` hits. The SE speaks to the customer as "you" (interview question 3); the
  customer story comes from the environment or fits the screens (question 5); the asked length is a floor
  (question 2). Before voicing, new `lib/word_budget.py` fits each paragraph to its takes measured to their end
  mark, and one fresh read-through judges how the script sounds. `lib/fit_report.py` flags STILL (over 3 s with no
  new frame or cursor move). A "subsession" is a separate NodeTerm session (SUPERVISING.md, SKILL.md). Template
  files changed (kind `template`): lib/lint_copy.py, fit_report.py, new lib/word_budget.py.
- Only the title card discloses (L136). Removed from the template: the frame footer and AI-voice lower third, value-
  and close-card fine print (build/story.js, kind `job`, so existing jobs keep theirs); the "Sped up" chip
  (build/scenes.js and build/comp.html, kind `mixed`: merge by hand); the required "Illustrative" line on motion
  segments (build/stage.js and stage_demo.js kind `template`, build/motion.js kind `mixed`; a label line is now
  optional); the player-page disclosure (lib/deliver.py and player_template.html, kind `template`; `disclosure` is
  gone from job.json). RAMPS in build/edit.py still declares a speed-up so `lib/fit_report.py` tells it from a FAST
  one, but nothing is shown on screen. Guidance: no "AI can make mistakes" footer rule, no "Proposed, not a shipping
  product" line, no branding default or CISCO_CLAIM_RULES.md § Branding, no README line about legal, brand, or SME
  review, no "Deliberately not said" list, and no "done is not approved" rule. The interview still asks internal or
  for customers (question 10), no longer adds that nothing is reviewed, and the answer goes to INTERVIEW.md and the
  prompt. The example job no
  longer has card fine print, a footer, a lower third, or "Sped up" chips; its RAMPS entries are plain notes.
- Hardcoded-rules review (advisor report in reviews/, owner answers in L137), with the owner's rule to prefer removing
  a check over adding a step. Fit checks no longer cut the talk: `lib/fit_report.py` drops STILL; `lib/word_budget.py`
  takes the speaking rate from the job's chosen voice (`--voice <audition wav> --text <its text>`, or `--wps`), with
  no fixed default, and fails only when words run more than 10 s past the footage (a shorter OVER is a note); the
  140 to 165 words a minute, "about 820 words", and "0.4 s a word" lines are gone. Sales voice in all five places
  (builder prompt, CISCO_CLAIM_RULES.md, claim checker, copy check, L8): numbers on screen or published by the vendor
  may be said; general experience lines pass, made-up stories do not; no fixed "A fair question here is" lead-in.
  `lib/lint_copy.py` lists attribution and disclaimer hits as LOOK lines that never fail, and the claim checker
  always checks both itself. The read-through asks the bar's own questions plus "every line a real SE would not
  say", judges against the example's qualities, never its wording, and allows one more read only after a full
  rewrite. One-video numbers removed: chapter seconds (an arc instead), the 10% ceiling (asked each job), the 4-hour
  default (asked each job); `capture/probe.js` GO needs most runs (2 of 3) and its wait comes from AGENT_PROBE.md;
  the close card's call to action is the owner's next step. Owner answers: the test run has no footer, lower third,
  or close fine print; cards may use Cisco branding by default; the "AI can make mistakes" footer rule is out of the
  Cloud Control notes (knowledge/ and the example); the default voice brief is warm and personable. Template files
  changed (kind `template`): lib/fit_report.py, word_budget.py, lint_copy.py, capture/probe.js; build/story.js and
  capture/takes/example_take.js comments (kind `job`).
- Release review (a blind test on brightline-utility-wxcc and a fresh review of L124 to L137): L126, L128, L130,
  L131, and L132 fold into L58, L43, L129, L1, and L92; L50, L51, L84, and L92 lose their on-screen label advice
  (L136); L84's fix is now the talk track: say what a do-nothing workflow really does, or leave it out. The builder
  prompt's Disclosure bullet says nothing else discloses, and introducing the demo company as fictional once in the
  greeting is story setup, not a disclaimer; a number that measures or promises something is a claim, story data such
  as a ZIP code is not; `capture/rec.js` (kind `template`) never deletes an earlier take of the same name, it keeps it
  as `<take>.1`, `.2` (L125), so no naming rule is needed; the read-through judges against "What makes this a
  demo, not an ad"; the opening is asked at the interview, not again at the storyboard; the word budget reruns for
  the winning voice; the addressee slot has no default. A late motion builder gets its own launch line and a
  short `MOTION_BRIEF.md` (SUPERVISING.md). L137 names its source, the hardcoded-rules review after cloud-control-pitch. The subsession rule moves from SKILL.md to CLAUDE.md. CISCO_CLAIM_RULES.md drops
  its copies of the sales-voice and numbers rules. Template: build/scenes.js (kind `mixed`) no longer draws a frame
  footer, lower third, or value- or close-card fine print even when story.js sets them; build/story.js (kind `job`)
  has an empty agenda note.
- The per-role reading budget is removed (`scripts/reading-budget.sh`, `scripts/reading-budgets.json`, and its line in
  `scripts/check-repo.sh`). It counted knowledge/ notes as if they were instructions, so every knowledge merge would
  trip it, and its hand-kept list of what each role reads could drift from the instructions unnoticed. The guidance
  words line stays as the size signal for instructions. Cloud Control knowledge is merged from cloud-control-pitch
  (2026-12-08): the shell plus nine area files, three new (Catalyst Center, Nexus Hyperfabric, Security).

## 0.7.0 (2026-12-07)

Released without a blind test or test run, at the owner's choice ("No test, it wasn't that large of a change").
Lessons from the cloud-control-pitch job.

- Census before any storyboard: one quick pass touching every surface (`research/CENSUS.md`,
  `lib/census_check.py` must print CENSUS COMPLETE), an owner checkpoint, then depth where the owner picks; a "down"
  status for outages. Audience, permissions, and internal-or-customer status are always asked, never defaulted.
- Owner's words rule: only words quoted from the owner are instructions; the owner answers in the supervising window;
  every decision is quoted with its time in `research/OWNER_DECISIONS.md`, the one home for them.
- Explorers: up to 4 drive the browser at once (job.json explorer limit, default 4), one product each, each in its own
  tagged tab that it closes when done; a research consolidator after each wave; anomalies listed and rechecked with
  two timed readings (L121); a script-written research index.
- Safety helpers in `capture/`: a write guard, clicks by exact name with a deny list, token-free addresses
  (`guard.js`, `cdp.js` safeClick), a per-tab health check so one hung tab no longer freezes every agent (L122) and
  wakes a frozen background tab first, `tabs.js`, `owntab.js` (attach only to your own tab, off by default),
  `themecheck.js`; `lib/logchange.py` (clock-stamped state log), `lib/preview.py`, `lib/email_check.py`.
- Reading at the right moment: the builder prompt is split in three (exploration, storyboard, after approval); each
  agent file and prompt part opens with its must-never lines; the example job is read at the storyboard (one chapter
  of its SCRIPT.md, the whole file at render and deliver) and its PROMPT.md is dropped; the storyboard reads a short
  list of the job's research; the researcher reads the product index and ASK_ROUTING; `check-repo.sh` prints a
  reading budget per role (warn only).
- Platform map split by product behind a script-written index, with six product facts added.
- Template files changed (all kind `template`, so `scripts/upgrade-job.sh` replaces them with no merge): capture/cdp.js,
  closeuntagged.js, park.js, rec.js, tab.js; new capture/guard.js, owntab.js, tabs.js, themecheck.js, lib/census_check.py,
  email_check.py, logchange.py, preview.py, research/CENSUS.md, research/OWNER_DECISIONS.md.

## 0.6.0 (2026-12-06)

- Narrate in your own voice: `python3 lib/take.py T1_me heygen-voice-1 me` calls HeyGen directly with your instant
  voice clone (`HEYGEN_API_KEY` and `HEYGEN_VOICE_ID` in `.env`), with similarity max, denoise, and job.json
  `pronunciation_ipa` for misread terms; the cost is logged from the HeyGen wallet balance (whole cents, so a short
  take logs $0). `python3 lib/models.py heygen` lists your clones. OpenRouter's `heygen/` models cannot reach a
  private clone and OpenRouter has no bring-your-own-key for HeyGen, so this is the one direct provider. Tested on
  the template script: take, transcription, wording check, and `build_voice.py` (edge check ok). Setup in SETUP.md,
  "HeyGen voice clone"; the interview asks about it at the voice question.
- `lib/mix.py` no longer cuts the voice below 70 Hz; the cut thinned a low voice (owner, 2026-12-06).

## 0.5.1 (2026-11-19)

- MOTION.md Order of work: Think 3 (framing, word limits, reading times, one world, every action showing a result)
  is read at step 4, the sketch, and What did not work at step 3, the palette, so the storyboard the owner approves
  already meets them. Before, both came after approval. Blind test B5 on splunk-ccc-remediation found five
  approved-storyboard changes this prevents.
- RELEASING.md: a blind test only for a change to what a session does or reads at a step, not for a wording fix or
  new `knowledge/` facts; a test run only when the release changes something the test run uses.

## 0.5.0 (2026-11-19)

- Lessons from the Contact Center AI agent redo (guidance only):
  - MOTION.md: a fourth firm rule, read and relate: every drawn object can be named by a stranger with no label at
    its smallest size on screen, and stands for something real in that demo. The concept card's question 3 gains a
    prop line per object (what it stands for, the public-sign convention it follows, its smallest size); each object
    gets an Object reading from a crop at that size; a misread is a failed drawing, at least P1, never polish.
    `blind-reader` answers "What is this object?" for single-object stills. STAGE_ENGINE.md names the fourth rule.
    Lesson L108.
  - Redoing a finished job (SKILL.md Step 0, INTERVIEW.md "Redo of a finished job"): check what raw takes, clips,
    call audio, and records the old video points to still exist before offering reuse, and write
    `research/WHAT_CHANGED.md` for the new job.
  - Single sign-on: only the original signed-in tab may work, so explorers and takes adopt it instead of opening a
    new tab (builder prompt Signed-in capture, `demo-explorer`).
  - Takes sized to the narration, about 0.4 s a word between two cue words (PIPELINE.md, `capture/takes/example_take.js`).
  - `knowledge/README.md`: pages that show licensing or tenant-admin state get a Navigation line as well as a Trap.
  - SUPERVISING.md: when the owner sets a hold, ask which work it covers before acting on it.
  - After a blind test on another job: one new reader takes all of a segment's object crops in one reading; objects
    with no public sign pass when a stranger names their kind; a misread object blocks the final; the redo interview
    gives its order (new job early, survival check, then reuse questions), a fallback when the old job's notes are
    missing, and re-checks kept narration.
  - MOTION.md: the event-pass strip for a blind reader uses `--words-off` (`--blind` alone left the words on).
- Recorded calls in the job template, off unless a job sets them (PIPELINE.md, "Recorded call"): new
  `lib/call_prep.py` (two tracks to turns, silence-only cuts, a mix, optional word times) and `lib/call_lines.py`
  (places the call after a segment and writes caption lines with speaker labels), and a `build/call.js` stub. This
  release changes two `mixed` files, three-way merged on upgrade: `build/scenes.js` (call card with speaker labels,
  rings on matched lines with labels in a fixed `gutter` column) and `build/comp.html` (`.callcard` styles, loads
  `build/call.js`). Template files: `lib/mix.py` adds the call track when `build/call_place.json` exists and no
  longer assumes the music is input 2; `lib/deliver.py` merges the call's labelled lines into the captions;
  `build/engine.js` `Callout` takes a `gutter` for labels on the right.
- Small capture and edit tools (PIPELINE.md lists each):
  - `capture/dry.js` rehearses a take with no screencast (`DRY=1` in `capture/rec.js`), printing marks and writing
    `capture/dry/<take>.json`; `click()` and `clickLoc()` take `{ mark: 'name' }` for a mark at the press; every
    take ends by printing its marks in recording seconds.
  - Single sign-on tabs: `ADOPT=<part of the address>` makes `C.tagged()` (so `tab.js`, `rec.js`, `park.js`) tag the
    open signed-in tab with no page load; new job.json key `sso: true` refuses to open a new tab. New
    `capture/closeuntagged.js` closes stray untagged tabs and keeps the untagged product tab unless `--all`.
  - `W()` in `build/engine.js` and `lib/timeline.py` takes `exact`, and warns when a prefix match lands on a longer
    word ("No" matched "Now").
  - New `lib/fit_report.py` compares each key pair's recording span with its narration before `build_clips.py`,
    flagging footage over 1.5x that no RAMPS label covers.
  - `build/scenes.js` (**mixed**, merged three ways on upgrade): a clamped camera key prints the key to paste.
  - `lib/sfx_events.py` drops click and key sounds within 60 ms of the previous one (stacked by jump cuts).
  - New `lib/blur_copy.py` writes a blurred copy of a screenshot for the storyboard sheet (no PIL; stays inside
    ffmpeg's blur limits for any box size).
- Fewer tokens per job:
  - `claim-checker`: the storyboard pass writes `review/claim_table.md` (one row per sentence and on-screen text,
    with ids and source ids); the final pass starts from it and re-checks only new or changed text, screen
    descriptions against the recorded frames, and rows whose source changed. The builder prompt names the pass.
  - `lib/recsheet.py --small`: `review/sheet_<take>_small.jpg`, 4 columns of 480x270, for routine checks; the builder
    prompt keeps full size for frames whose text must be read.
  - A redo's builder reads `research/WHAT_CHANGED.md` first (builder prompt, Read first) and opens the old job's
    README and script only for what it points to.

- Redoing a finished job: the record-demo skill makes a new job from the current template and treats the old job as
  input; continuing a job runs `scripts/upgrade-job.sh <slug> --check` before any newer template file goes in. The
  storyboard now carries a "Motion decisions" list (each step the screens cannot show, yes or no on a motion
  segment, and why), and the supervisor checks it. SKILL.md lists STAGE_ENGINE.md.
- Fifteen motion guidance gaps from the Splunk and Cloud Control motion remake, closed in code and guidance:
  - Template upgrades: `scripts/new-job.sh` records `template_version` and `template_commit` in `job.json` (and
    copies uncommitted template files to `review/upgrade/base/`); new `scripts/upgrade-job.sh <slug> [files] [--apply]
    [--base <tag>]` merges newer template files into a job three ways, keeping the job's own edits, guesses the base
    for older jobs and makes you confirm it, and `--check` names a file missing a function another needs;
    `toolkit/job-template/TEMPLATE_FILES.json` lists every template file as `template`, `mixed` or `job`, with its
    `needs`; `scripts/check-repo.sh` checks the manifest. This release changes all three `mixed` files (template
    files jobs edit, always merged three ways): `build/comp.html`, `build/scenes.js`, `build/motion.js`.
  - `stage.js`: one console line, and no stage drawn, when `engine.js` lacks `springAt` or `track`; `ghosts` (copies
    left `'here'`, `'born'` or at a point, any number) and `art()` `leave`, with an art state copied as its own drawing
    (`ghost` still works); `z` on every helper (a number or timed steps), wires with `z` in their own layer, and
    `art()` `front` for a drawing both behind and in front; a corner-line and title-under-chip check after fonts load;
    optional palette key `draw` for drawings and a 3:1 contrast warning with the nearest colour (never a correction);
    positions as functions of t, `follow`, and `at(t)` on every helper; `join` between stages (`'cut'`, `'push'`, or a
    function written for the concept), `stage.toFrame` and `stage.toWorld`, and `sections`; `window.stageEvents()`
    and `st.ev()`. `stage_demo.js` shows them, and `demoJoins` shows joins and sections.
  - `render.js`: `--sketch` loads `build/cues.json` when it exists, so `W()` works in sketches (and `sketch.js` now
    loads before `engine.js`); `--words-off` hides every word in `#stage` and prints `WORDS LEFT` for any that still
    shows; new `events` mode (frames before, at and after every stage event, sheets under 2,576 px); `same` compares
    page state too, with verdicts SAME, RASTER NOISE (exit 0, with a crop) and DIFFERENT (naming the element and
    property); new `state` mode.
  - `render.js --blind` (on by itself with `--words-off`): `motionsheet`, `strip` and `events` sheets show times only,
    and `events` sheets are named `sheet_NN.jpg`, so a blind reader's sheets name no segment, shot or event; every
    contact sheet stays at or under 2,576 px on its long edge.
  - `lib/sample_colors.py` prints the image size first, explains an out-of-bounds point with the 1920 to 2560 scale,
    and takes `--against '#hex'` for WCAG contrast.
  - New agent `blind-reader` (`.claude/agents/blind-reader.md`): opens images only, at most 20 per reading, answers
    the one words-off question into an answer file; the builder runs it, and the supervisor reads its answer.
  - MOTION.md: the sketch uses take cues when a take exists, one stage and folder per segment; words-off and WORDS
    LEFT; the blind reader at Think 2 and Critique; a story pass and an event pass with a 20-image budget in place of
    "every 0.1 to 0.25 s"; status names as questions, and a third named legibility miss; corner-line fixes as
    options; transitions between stages as a choice; the three `same` verdicts. STAGE_ENGINE.md documents every new
    option, adopting stages in an older job, depth, moving with something else, one stage to the next, the palette
    at 2560 px with `draw` and `--against`, and the `events` and `state` modes. SUPERVISING.md and the builder prompt
    name the blind reader, the review package and the upgrade script.
- The drawn traveller (`kind: 'art'`) draws whole and in place, takes the accent as its stroke by default, and
  crossfades at each change to or from a drawing instead of vanishing for 6 frames.
- With stages on a light palette, the template's title, agenda, close, call-to-action, and chapter chips take their
  text colours from the palette, so they stay readable.
- `--words-off` also hides SVG text on stages and any element with class `st-words`; MOTION.md says words drawn on
  an object count as words.
- MOTION.md: the palette is sampled (or marked provisional) before the sketch, and `sketch.js` holds it; the honesty
  bans are marked firm; three lines that restated one job's plan are gone. SUPERVISING.md asks for the concept card,
  picture check, signature stills, and reader's sentence instead of a state list.
- MOTION.md is split: the method, firm checks, and critique stay; the engine reference (helpers, kinds, camera keys,
  sizes, flags, palette, curves, transitions, sound, render commands) moves to `STAGE_ENGINE.md`.
- After an adversarial review (60 notes, 7 P0): MOTION.md is restructured around an order of work, marks its three
  firm rules (honesty, legibility, determinism) and calls everything else a default, says plainly that the method is
  under test (its numbers come from outside reading applied in one job), and gives firm checks: a crop test for
  product look-alikes, a read-aloud legibility test, and a P0 when a reader with the words off cannot say what
  happened. The signature moment can now be rendered before any voice take (`render.js ... --sketch`, with
  `build/sketch.js`, `build/sketch.html`) and with every word hidden (`--words-off`). The stage engine: a stage
  without `pushOut` no longer hides the footage after it ends; boxes, travellers, and drawings hide with `display`, so
  a frame no longer depends on the frame rendered before; the Illustrative line defaults on; `name` and `cam` default;
  a drawn traveller (`kind: 'art'`); dashed shapes keep their dashes; palette and key checks; the template background
  gives way to the stage ground when a job has stages. `stage_demo.js` is a story-free demo of every helper.
  `frozen_time.py` counts changed pixels (a moving dot now counts), lists stretches inside the ranges only, and
  rejects a range past the end; `sample_colors.py` checks bounds and has `min`; `grab.py` reports a time past the end.
  To use stages in a job made before this release, run `scripts/upgrade-job.sh <slug> build/stage.js
  build/comp.html build/scenes.js` (STAGE_ENGINE.md, Adopting stages in an older job) instead of copying files.
- After a blind test on another job: MOTION.md says where a segment can earn its place, that the job's prompt wins
  (a segment it does not allow can be proposed at the storyboard), how to show that something did not happen, that
  faceless figures and hands may appear as props, and what palette to use with no product footage. Its examples are
  now patterns on topics no job uses, and the template's worked example is a door and a badge instead of boxes and a
  pill. `art()` parts can turn about a pivot and slide, and SVG may use the palette names. Lesson L107.
- MOTION.md numbers are starting points, not quotas: each video's plan can be its own (pull-backs, transition
  kinds, shot counts, sizes, durations), with departures noted in the style guide. Only honesty, legibility, and
  determinism are firm.
- Motion: MOTION.md now teaches how to think before how to build. A concept card per segment (story, verb, picture
  of the verb, traveller, honesty line), the signature moment built and approved first, and shots instead of a
  wallboard; then motion by role with numbers, transitions with a cause, look rules in numbers, three extra critique
  questions, and what did not work (subframe motion blur, a light ground for a dark product). Lessons L104 to L106.
- New optional stage engine in the job template: `build/stage.js` (camera on a world with arrival-time keys, a
  traveller that morphs between card, code, token, and dot states, line art that draws on, drawn connectors with a
  pulse, receivers that react, a push between screen share and stage, per-word title reveals) and `build/stages.js`
  with a worked example. Jobs without stages are unchanged. `lib/sample_colors.py` samples the palette from footage;
  `lib/grab.py` pulls frames from a rendered video; `lib/frozen_time.py` measures how much of each motion segment
  is frozen. MOTION.md also gains a fresh-reviewer rule, "every action visibly produces a result", and a shot table
  column for what survives each cut.
- Findability (guidance maps, no new rules): the builder reads the part of a reference it needs at each step.
  - Builder prompt "Read first": a "What to read, and when" table by job step, and section pointers in place of
    whole-file reads of MOTION.md, STAGE_ENGINE.md, and PIPELINE.md. MOTION.md "Order of work" names what to read
    at each step. STAGE_ENGINE.md and PIPELINE.md open with "Which part you need" and gain subheadings inside their
    long sections.
  - Pointers have one form, `MOTION.md § Think 1` (a file, then the start of one of its headings), and
    `scripts/check-repo.sh` fails on one that leads nowhere. It also prints the guidance word count; RELEASING.md
    step 1 asks a pass to report it before and after and to merge or replace old rules where it can.
  - New `lib/lint_copy.py` (template file): em and en dashes, back-to-back questions, banned phrases, and stage
    directions in the spoken script. Run before each claim check; a clean run lets the claim checker skip those rules.
  - Files that disagreed now agree: the blind reader's Legibility asks for MOTION.md's three misses and gains an
    Honesty reading (MOTION.md gives the crop); the claim checker skips the template's placeholder script at the
    storyboard, reads `research/CLAIMS.md` only if it exists, and has a `flags` column. MOTION.md says how segments
    are numbered; STAGE_ENGINE.md says where a stage's camera sits without keys.
- Builder prompt in two parts: the supervisor fills the template as before, then `scripts/split-prompt.sh <slug>`
  cuts it at the template's `===== AFTER STORYBOARD =====` line into `PROMPT.md` (launch to storyboard) and
  `PROMPT_AFTER_STORYBOARD.md` (takes, audio, pacing, review, output), read when `STORYBOARD APPROVED` arrives. It
  writes nothing if a slot is left. SKILL.md Step 4, SUPERVISING.md (the approval note, a relaunch or compacted builder
  re-reads part 2), and check-repo (exactly one marker, slots balanced on each side). Jobs already under way keep one
  PROMPT.md.
- Decisions on open questions: for Cloud Control, `knowledge/cloud-control/` comes before the example's
  PRODUCT_NOTES.md; a step the owner lists for motion gets motion unless the builder recommends "no" at the
  storyboard with a reason; `research/CLAIMS.md` is the builder's claim list and `review/claim_table.md` the
  checker's verdicts citing it; the Legibility reading gets each line's on-screen seconds; the Object reading's
  answer file is required before the storyboard; CISCO_CLAIM_RULES.md allows filming a proposed product from a local
  prototype under four conditions (owner's yes, a "Proposed, not a shipping product" line on every prototype screen,
  the proposal as the source, no availability, pricing, or roadmap claim).
- Smaller: one home for the "no voice take yet" text (STAGE_ENGINE.md § Files and sketches); sketch folder names
  agree across MOTION.md, PIPELINE.md, sketch.js, and render.js; the claim checker is told exactly which rules
  `lib/lint_copy.py` tests, so it still judges mirrored pairs and slogans.
- Three contradictions settled (builder prompt, MOTION.md): facts take the fourth label, hypothesis, as
  `knowledge/README.md` already says; takes that depend on an earlier one are recorded in story order and
  independent ones in parallel; the shot table is written after approval and the takes.
- `knowledge/cloud-control/PLATFORM_MAP.md`: September Cloud Control facts that lived only in the example's notes
  (narration rules on beta and Controlled Availability features and Webex call quality, the Control Hub traps, the
  canvas plus menu, Reasoning mode with no plan review).

## 0.4.1 (2026-11-17)

- Motion rules moved out of the builder prompt into `references/MOTION.md`, read only when a job needs motion: steps
  the environment cannot show, an abstract scene that clearly makes the demo clearer, or an owner style reference. A
  demo that can show everything on real screens uses no motion, and motion is never decoration. A motion segment the
  interview did not ask for is named at the storyboard for the owner to approve. The honesty rule (a segment that
  could pass for a product screen fails) stays in the builder prompt itself.

## 0.4.0 (2026-11-16)

- Motion segments get a real motion engine: closed-form springs (`spring`, `track`, presets ui, base, heavy) and
  `swapAlpha` in `build/engine.js`; `motion.js` elements gain `spring`, `swap`, and `sfx`, and a `moves` key is the
  arrival time. New render checks: `render.js motionsheet` (one picture per motion state), `strip` (consecutive
  frames around a fast move or swap), `same` (renders a frame twice and compares), and `motioncues` (motion sound
  times). New synthesized sounds whoosh, tick, and pop, merged by `sfx_events.py`, which warns when the cues are
  stale. `lib/lint_timeline.py` flags randomness, clocks, timers, and transitions in the picture code.
- Fixed: the recorded cursor could be placed with the previous frame's camera, so the first frame of a render chunk
  in a zoomed shot showed the cursor in the wrong place.
- Builder rules for motion: banned generic looks, one accent, something new every 2 to 4 seconds, spring presets,
  no text overlap during swaps, a state list per motion segment at the storyboard, a style guide when the job has
  motion segments or the owner gives a reference (grammar, never content), motion sounds well under the voice, and
  a scored critique of motion sheets, strips, and full-size stills inside the existing review (at most two rounds;
  a segment that could pass for a product screen fails honesty).
- Product knowledge: `knowledge/<product>/PLATFORM_MAP.md` and `ASK_ROUTING.md`, starting with Cloud Control.
  `scripts/find-notes.sh <product words>` lists what earlier jobs learned. CLAUDE.md now points every new session
  at the knowledge folder, the helper, and the lessons. Builders write updated copies inside their own job; the
  owner copies them into `knowledge/` at release, so the jobs copy keeps pulling cleanly.
- Research: explorers and the researcher read prior notes first, report coverage and what they did not do, label
  evidence, and log agent probes; new jobs start with `research/DEMO_MAP.md` and `research/AGENT_PROBE.md`
  skeletons and a `research/prior/` folder.
- Lessons L101 to L103: learn the platform yourself and record it, send research to subagents from the start, and
  keep notes findable at launch.
- Optional tool: yt-dlp, for a style reference given as a video link (its command is not yet tested; a downloaded
  file or screenshots work without it).
- Released without the usual test run, at the owner's choice. The repo checks passed, and the motion code, render
  checks, and sound cues were tested on a copy of a finished 5-minute job. Motion sound levels have not been
  checked by ear yet.

## 0.3.5 (2026-11-16)

- Lessons L83 to L88 (feasibility first when a customer asks whether one product can act on another's decision):
  map the decide, send, receive, approve, act, verify, report chain before touring screens; open a workflow's
  steps before trusting its name; search the marketplace for verified items; treat the product's AI assistant as a
  lead; start documentation research in parallel; click the product's links instead of typing URLs. The builder
  template's exploration step now carries these rules.
- Lessons L89 to L98 from owner coaching: answer from the live product first, find earlier research and re-verify
  it, know the studio's voice and music tools before proposing a format, bridge undemoable steps with labeled
  motion graphics instead of shortening the video, read shared references for technique, Opus for reasoning
  subagents and cheaper models or scripts for mechanical work, desktop by default, look before asking for links,
  keep a resume prompt and friction log, and no mirrored-pair copy. Rules added to SKILL.md, INTERVIEW.md, the builder template, and the
  Cisco claim rules.
- Lessons L99 and L100: under a sign-in deadline, record look-only live screens as provisional takes before the
  storyboard is approved; do not rely on a saved assistant thread surviving to the take. Rules added at the
  builder template's storyboard checkpoint and rehearsal step.
- Illustrative motion segments are now part of every job: `build/motion.js` draws abstract lanes, cards, tokens,
  and chips from `STORY.motion` in `story.js`, with an illustrative label on each segment, and fades the screen
  share out underneath. The interview asks which steps the environment cannot show live, and PIPELINE.md says how
  to build the segments without mock screens, logos, or timing claims. Proven on a 5-minute job before release.
- 0.3.4 was never released on its own; its changes ship in this release. Released without the usual test run, at
  the owner's choice; the repo checks passed and the motion code was checked with rendered stills.

## 0.3.4 (2026-11-01)

- AI caller: `record` now uses a small CoreAudio recorder (`capture/cablerec`, built by `check` or `record` with
  swiftc from the Xcode command line tools). ffmpeg left 0.107 s of silence about once a second in calls; a test
  tone now has none. `watch` finds the start of the sound in the WAV, so it no longer hears the file header as
  the call side and hangs up early.
- `scripts/setup.sh` shows free disk space and says LOW under 20 GB. It never changes SETUP OK.
- The publishing copy refuses jobs: with `git config --local studio.copy publishing`, `scripts/setup.sh` reports
  it as a failure and `scripts/new-job.sh` stops before creating anything.

## 0.3.3 (2026-10-27)

- New users: the README starts with "Before you start" (Terminal, installing and signing in to Claude Code,
  Node.js, Chrome, git), explains the two Claude windows and which one to talk in, lists which approval questions
  to answer yes to, and gives real build times (3 to 5 hours).
- Fewer approval questions in the builder window: the studio settings pre-approve the toolkit commands with
  `TAG=`, `JPGQ=`, `PURPOSE=`, and `JSONMODE=` in front, and NodeTerm `write`; turning off the sign-in guard always
  asks. Auto-compact is on for studio sessions. A Chrome check rule that never matched is fixed.
- New `lib/status.py` writes status lines for the supervisor, and `lib/clean.py` deletes takes, clips, and render
  chunks only inside the job. Sign-in warnings from `rec.js`, `park.js`, and screenshots now reach `STATUS.md` on
  their own, so the person is told.
- `scripts/setup.sh` fails when Claude was started outside the studio folder, where the studio's agents do not
  load.
- Fewer re-cuts: the interview asks for the whole must-show list and a length ceiling; the storyboard comes with
  the claim check's summary and a contact sheet of the key screens; text-heavy frames are scanned before the rough
  cut; full renders happen only at checkpoints; the job's sign-in is kept until the person says the job is done.
- Conversational products: the builder reads the agent's own question rules before writing requests, and runs
  independent sessions side by side.
- AI caller: the Mac's sound output now goes on BlackHole 16ch too (and back after the job); ChatGPT opens in the
  builder's own Chrome tab group; loopback runs right before each dial. First jobs are steered away from live
  calls.
- Status messages and relays are written in plain words.

## 0.3.2 (2026-10-21)

- AI caller setup is harder to get stuck on. The interview now asks four readiness questions before offering it
  (Webex Calling that can dial out, a ChatGPT voice button, permission to install a driver, the number to dial).
- Setup gains two tests before the builder launches: a ChatGPT voice test (step 7) and a once-per-number test
  call to the real entry point (step 8). Before, the ChatGPT side was first tested after launch.
- BlackHole can be installed without Homebrew, and the docs say to stop and ask IT when the install is blocked.
- New "If something is stuck" list (a leftover recording after a crash, ChatGPT heard on the Mac's speakers,
  missing page labels, microphone blocked) and an "After the job" list (put Webex audio back, or calls stay silent
  on the Mac). The final report now reminds the person of it.
- `scripts/setup.sh` reports whether the BlackHole cables and the Webex app are present. It never fails on it.
- The AI caller doc now says it was verified on one Mac only, and what to do when a ChatGPT or Webex label changes.

## 0.3.1 (2026-10-19)

- The builder no longer reads the lessons file on every job; each lesson is stated once, at its step.
  `LESSONS_LEARNED.md` stays as the history behind each rule.
- The starter take script says not to load a page in apps with single sign-on, where the sign-in guard would end
  the take.
- The voice edge check notes its one false alarm: a number word transcribed as digits.

## 0.3.0 (2026-10-19)

- The builder's instructions now state what earlier jobs learned at the step where it applies, instead of
  leaving 27 of those lessons in a file the builder had to read and remember.
- Typing on camera now waits 80 to 150 ms per key, as intended; it could go as fast as 52 ms, which rich text
  boxes can drop.
- Stills and renders now warn when a camera push-in aims too close to the frame edge to center there.
- Voice assembly prints the loudness step at each join between takes, next to the same spot in the main take, so
  splices are judged by a number.

## 0.2.0 (2026-10-19)

- First time? Say "do a test run": a 50-second narrated video of a public Cisco page in about 5 to 10 minutes,
  for a few cents. It proves your setup before you book a demo environment.
- Fixed: on a fresh clone, creating a job failed because the template's empty folders were missing.
- Your jobs folder is never part of the repo now; it is created the first time you make a job.
- Updates: run `git pull`. Setup shows your version on its first line and reinstalls the tools when they change
  (once after this update, about 400 MB).
- The studio is licensed under Apache 2.0; the bundled fonts keep their own open font licenses.
- The model list no longer suggests a free test voice that OpenRouter removed.

## 0.1.0 (2026-10-19)

- First release: say "help me record a demo" and Claude interviews you, researches the product from official
  sources, explores your signed-in demo in Chrome, and asks you to approve a storyboard and talk track before it
  records.
- The finished job is a narrated video with an AI voice, captions, a player page, and a report of each claim with
  its source and what it cost.
- `scripts/setup.sh` checks your Mac, installs the capture and render tools, and checks your OpenRouter key and
  its spending limit.
- AI caller: for demos that need a live phone call into the product, ChatGPT voice plays the caller, with a guided
  one-time setup the first time you use it.
- Includes a finished 5-minute Cisco Cloud Control demo in `examples/` to show what a job produces.
