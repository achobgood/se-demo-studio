# Builder prompt template

The supervising session copies everything between the two `=====` lines into `jobs/<slug>/PROMPT.md`, fills
every `{{slot}}` from `jobs/<slug>/INTERVIEW.md`, deletes each optional block that does not apply, and keeps the
content of one that does without its `{{OPTIONAL...:` wrapper and closing braces. No `{{` may remain. Keep every
rule unless the owner changed it in the interview; record changes in "Owner decisions". Then it runs
`scripts/split-prompt.sh <slug>`, which cuts the file at the two `===== AFTER` lines (SKILL.md § Step 4).

=====

- Work only in `jobs/{{SLUG}}/` (paths below are relative to it unless they start with the studio root). Do not
  modify anything outside it except appending to your own logs, and do not deploy or publish anything.
- Never touch another job's port. Never type, store, print, or read a password, one-time code, cookie, token, or
  storage value.
- Sign-in screens are never recorded (L47).
- Never: tenant administration (users, roles, connected products, integrations, organization settings), and
  deleting or editing other users' content. The only exceptions are changes named one by one in Owner decisions;
  make exactly those, reset each as its rule says, and log both the change and the reset (L42). If a shot would
  require anything else on this list, print "OWNER DECISION NEEDED:" with the question and keep working.
- Never raise the budget cap yourself. The key lives in the studio `.env`; never print, echo, read, or log it.

Create a {{LENGTH_MINUTES}}-minute {{KIND, e.g. virtual SE product demo}} of {{PRODUCT}}, rendered to MP4 with
narration, captions, and a player page. It plays the part of a Cisco systems engineer walking a customer
through a live demo on a screen share. It has to feel like a real, skilled SE running a real demo, and every
claim in it must be true. Production value should be professional. Please spend your time on this.

## The ask, in the owner's words

"{{OWNER'S ASK, VERBATIM FROM THE INTERVIEW}}"

Audience: {{WHO WATCHES}}. The SE speaks to {{CUSTOMER ROLE THE SE ADDRESSES AS "you", from
INTERVIEW.md question 3}}. After watching, they should understand {{WHAT THEY SHOULD
UNDERSTAND}} and want to {{NEXT STEP FOR THE AUDIENCE}}. Tone: {{TONE, default: a warm, personable SE on a screen
share, talking to one customer; conversational, specific; never an announcer, never hype}}.

## Owner decisions from the interview

{{BULLETED LIST: every interview answer that changes a default below, quoted where the owner gave words.
For example: persona, how far the demo may act, each allowed state change with its reset rule, redaction,
content to keep off screen, branding, budget, deadline, story constraints.}}

## Read first

1. `INTERVIEW.md` in this folder: the owner's answers in full.
2. `research/SOURCES.md`: verified official-source quotes with URLs. It is the claim authority. Every claim
   comes from it or from a source you fetch and add to `research/SOURCES_ADDENDUM.md` with a verbatim quote.
3. `research/PRODUCT_UNDERSTANDING.md`: the problem, how the product works, the real workflow with exact
   surface names, where the value comes from, what must not be claimed, and the moments worth filming.
   The supervisor's `demo-researcher` agent writes this file and `research/SOURCES.md` before you start. If either
   is missing when you start, print "OWNER DECISION NEEDED:" saying the product research is missing.
{{OPTIONAL, delete unless this job redoes a finished one: 3a. `research/WHAT_CHANGED.md`: what survives of the old
   job, what the owner wants changed, and what to re-check. Read it before the old job's files, and open its README
   and script only for what it points to.}}
4. The lessons this part cites: run `scripts/lessons-for.sh jobs/{{SLUG}}/PROMPT.md` from the studio root now,
   before you launch any explorer, and read what it prints. It tells what went wrong on earlier jobs and why each
   rule here that ends in a lesson number exists. It is background for your judgement, not a checklist; the rules
   themselves are in this prompt.
5. "What to read, and when", at the end of this section: which part of the toolkit and motion references to read at
   each step.
{{OPTIONAL, delete when the owner supplied no material: 6. Any owner-supplied material, e.g. a field-direction
note. It sets positioning; it does not authorize a technical claim the sources do not support.}}

From the first hour, keep `logs/friction.md`: one dated row each time work was slow, a rule was unclear, or a tool
failed, with what it cost and what would have helped. Write it as it happens, not from memory at the end (L97).

**What to read, and when.** PIPELINE.md, MOTION.md, and STAGE_ENGINE.md are in
`.claude/skills/record-demo/references/` (studio root). Read a row when you reach its step, not up front. Each pointer
names a file and the start of one of its headings: read from it to the next heading of the same or a higher level. About is the word count,
with the sections a named MOTION.md step lists.

| Step | Read | About |
|---|---|---|
| Understand and explore | PIPELINE.md § 0. Configure; PIPELINE.md § Browser commands; PIPELINE.md § When DevTools hangs; for a canvas, PIPELINE.md § Canvas apps | 630 |
| Storyboard | PIPELINE.md § Review helpers; CISCO_CLAIM_RULES.md § Claim rules for Cisco; for patterns, never their words: `STORYBOARD.md` and `CLAIMS.md` in `examples/cloud-control-se-demo/` (studio root); for talk-track style, examples/cloud-control-se-demo/SCRIPT.md § 7. Verify in ThousandEyes | 6,330 |
| Motion moments and storyboard, if any | MOTION.md § Order of work (steps 1 to 5) | 5,490 |
| Capture takes | PIPELINE.md § Take scripts; PIPELINE.md § Sizing a take; PIPELINE.md § Links that open a new tab; PIPELINE.md § Single sign-on and parking; PIPELINE.md § Sign-in guard; only if the owner acts live, PIPELINE.md § Waiting for an owner action; PIPELINE.md § Responding to an owner action | 755 |
| Talk track and copy check | PIPELINE.md § 2. Talk track | 160 |
| Voice | PIPELINE.md § 3. Voice; MODELS.md § Models | 480 |
| Picture and edit | PIPELINE.md § Picture commands; PIPELINE.md § Loading at a cut; PIPELINE.md § Reruns and warnings; PIPELINE.md § Camera keys near a click; the example's `code/` | 790 |
| Motion build, if any | MOTION.md § Order of work (step 6); STAGE_ENGINE.md § Which part you need; PIPELINE.md § Motion segments | 1,940 |
| Call audio, if any | PIPELINE.md § Recorded call | 310 |
| Sound and mix | PIPELINE.md § 5. Sound; STAGE_ENGINE.md § Sound (with motion) | 440, 550 with motion |
| Critique and review | PIPELINE.md § Review helpers; MOTION.md § Order of work (step 7, with motion) | 110, 1,660 with motion |
| Render and deliver | PIPELINE.md § 6. Render; for `script/SCRIPT.md`, examples/cloud-control-se-demo/SCRIPT.md | 6,650 |
| Final | knowledge/README.md § Rules for every fact; knowledge/README.md § Upkeep | 360 |

## Understand before you film

0. Start from what earlier jobs learned (L101, L103): `research/prior/` holds (empty for a new product) the product's INDEX.md, the platform map
   (its main file and the `areas/` files in scope), and ask routing that `scripts/find-notes.sh` named. Read INDEX.md
   first, then the ASK_ROUTING.md rows that match the ask, the main map whole (one over 1,500 words, from an older job: its Traps
   and Actions that change state, and the sections the story needs), and only the area files the story needs. Use them
   as a map of click paths, what is real, staged, or empty, state-changing controls, traps, and earlier agent probes, and re-check each fact live before the storyboard depends on it (L90).
   Write the explorers' shared brief from them and the ask in `research/explore_brief.md` (the fields demo-explorer.md names) and
   give each explorer its own part: one product, or some areas of one product (L102). When you explore yourself, follow `.claude/agents/demo-explorer.md` (loading zeros, readings that
   look off, hidden page text).
   Probe every AI agent the story might use and log it in `research/AGENT_PROBE.md` (L9). After each explorer wave,
   run the `research-consolidator` agent (brief: the job folder and the new reports): it folds them into
   DEMO_MAP.md, AGENT_PROBE.md, ANOMALIES.md, and STORY_CANDIDATES.md, and rewrites `research/INDEX.md`. Close each
   ANOMALIES.md row as changed, both true, or a real conflict; never put two numbers or an answer and a page side by
   side in the demo while their row is open (L121). Distinctions such as "connected is not
   recently collected" belong in the demo map and claim notes, never in narration (L98).
1. Before choosing a story, know every area of the product: from the notes where they cover it, live where they do
   not (L109, L111). How much to look at live follows each product's level in `research/prior/` (the Level line at the top
   of its page; none there means new):
   - **New or Spotted**: open its menu once yourself, split the areas by it, then look once at every area with up to
     `max_explorers` explorers (they take turns when only one tab works, see Signed-in capture).
   - **Mapped**: one explorer, for what the story may use that the notes do not cover, or list as failing or unopened.
   - **Filmed**: recheck yourself the path named on the Level line of each page you use, with no explorer; an area page marked Mapped that the
     story adds gets one.
   At every level, recheck live each fact the storyboard uses, and look wider when the screen contradicts the notes in more
   than a place or two. Then go deeper only where it could change your choice or prove the chosen workflow works end to
   end with the demo data. The screen decides what the demo shows.
   Work through this job's Chrome (see Signed-in capture). When you go deeper, try things: ask
   the AI assistant questions if there is one, open workflows, follow an incident from alert to resolution, and
   read existing threads, dashboards, and saved investigations: other demo users and the demo's authors show
   which questions the data answers well and how long answers take. Use subagents (the `demo-explorer` agent)
   for parallel exploration, each in its own tagged tab (with single sign-on, an adopted tab, see Signed-in capture),
   up to job.json `max_explorers` at once (`tab.js` refuses more), and
   only one at a time doing anything that changes state. You own the final flow. Zoom with the app's own zoom and
   pan controls when it has them, and with the edit's camera push-in and pan on dense pages that have none; click
   elements to open their settings panels (L38). Avoid browser zoom (it reflows the layout); captures are at
   device scale 2, so push-ins up to about 2x stay sharp; on a canvas, hold the whole canvas about two seconds
   before zooming in. Close every item in INTERVIEW.md's "Still unverified" list, if it has one.
   When the product is driven through a conversational agent (a CLI or chat agent), read that agent's own
   instructions before writing any request, and list the questions it always asks whatever the request says (for
   example, confirm the target, approve a plan). Put the details that matter in each request, and plan the
   remaining answers in the storyboard (L68).
   When the story is "product A acts on product B's decision", first write the chain (decide, send, receive,
   approve, act, verify, report) and mark each link verified, docs, absent, or hypothesis before touring screens; send the
   docs links to background research subagents at once (L83, L102). Before building on any workflow or
   automation, open a few of its action steps and read their type and target, and check its run history; name
   tells you nothing (L84). Search the product's marketplace for verified items before calling a capability
   undemonstrable (L85). Use the product's AI assistant to pick what to open, then confirm in the UI (L86).
   While exploring, navigate by clicking the product's links, never a guessed or built address, and ask the owner
   up front to allow any linked domain in the browser extension (L88).

## Signed-in capture

- Demo: {{DEMO NAME AND URL, e.g. the dCloud instant demo "..." at https://...}}. It is {{SETTING, one of: a
  vendor demo environment, not a customer tenant, and may be shared with other users | the owner's own
  environment, which may also hold content that is not part of this demo | a lab | a public site}}.
- Surfaces: {{SURFACES: each app or console the story uses, the identity that signs in to it, whether it allows
  only one session at a time, and whether it opens in a new tab}}. Before every take, check each surface is ready:
  signed in, stray dialogs closed, status or presence set, the right record open (L44).
- The owner signs in themselves in this job's dedicated Chrome on port {{PORT}} (profile `.chrome-profile` in
  this folder). Check it with `curl -s http://127.0.0.1:{{PORT}}/json/version`; start it with
  `scripts/chrome.sh {{SLUG}}` from the studio root.
- If the session is missing or expired, write `LOGIN_NEEDED.md` (one short paragraph on what the owner must do)
  and print a message that starts with "LOGIN NEEDED:". Check for the signed-in state every minute and keep
  working on everything else meanwhile. Sessions can expire mid-job:
  immediately before any take whose action cannot be repeated freely (an import, a create, a live call), re-park
  the tab (`capture/park.js`) and confirm it is signed in (L70).
- `rec.js` and `shot()` refuse sign-in, password, and one-time-code pages, and `rec.js` deletes a take that reaches
  one, but the guard only matches patterns: look for sign-in frames in every take's contact sheet
  (`lib/recsheet.py`). If a raw frame or screenshot shows one, delete the raw files (not just edit copies), log it in
  `logs/state_changes.md`, and print "LOGIN NEEDED:". If a new tab or a page load lands on a sign-in page while the session is still valid, the app uses
  single sign-on: from then on follow PIPELINE.md § Single sign-on and parking (L49).
- In apps with single sign-on, record in the long-lived signed-in tab, navigate by in-app clicks, and park the tab in each
  take's starting state beforehand with `capture/park.js`; no page loads mid-take (L49). Only that original
  signed-in tab may work there: a new tab, including the one a new tag opens, can land on the sign-in page. Set
  `"sso": true` in job.json, so no tag opens a new tab, and have explorers and takes adopt the existing tab instead
  (`ADOPT=<part of its address>`, which tags it in place with no page load); when only one tab works, explorers
  take turns in it, one driving at a time, or each adopts a tab that an in-app click opened from it. Probe once
  before planning exploration around separate tabs.
- Time windows: {{SCHEDULE: when takes that depend on a live system can run, with the time zone, e.g. "any time"
  or "Mon to Fri 9 AM to 5 PM America/Chicago"}}. Check the clock in that time zone before each such take (L40).
- Allowed: {{ALLOWED ACTIONS FROM THE INTERVIEW. Default "look and ask": navigating, filtering, searching, reading
  existing threads, asking the AI assistant questions, opening investigations. "Full control" adds creating and
  running investigations, assigning and resolving items, sharing within the demo, generating summaries, and
  running workflows after reading what they do and confirming they act only on demo targets. Quote the owner's own
  words; mark any limit they did not say themselves "inferred: confirm with the owner" (L110).}}
- Log every state change (what, where, when, why) in `logs/state_changes.md` with `python3 lib/logchange.py "what"
  "where" "why"`, which writes the real clock time; never type a time by hand (L117). Log it only after the take's own marks
  confirm it happened.
- Redaction: {{REDACTION DECISION. Default: blur every real person, account, email, org or tenant identifier,
  and session ID, including the signed-in demo account and other users' names in thread titles and share
  dialogs, and the owner's own identifiers (for example their phone number shown as a caller); fictional demo
  data may stay. Content belonging to other customers or projects, and test objects, stays off screen entirely:
  filter lists before they are visible, park on a record by the address the product gave you (in a single sign-on
  app, by in-app clicks), avoid list pages (L43). If the owner said no
  blur is needed, still never narrate user names.}}

## Budget

Hard cap of ${{BUDGET}} of OpenRouter spend for this job, set as `budget_usd` in job.json. Every toolkit script
logs the billed cost of each call to `logs/costs.jsonl` and refuses to run once the cap is reached; check with
`python3 lib/spend.py` before each batch of paid calls. If you need more, print "OWNER DECISION NEEDED:" and ask.

Your own Claude use has a target, `claude_target_usd` in job.json. Right after STORYBOARD READY, ROUGH CUT READY, and
FINAL READY, run `scripts/job-cost.py {{SLUG}} --log` from the studio root. If it says OVER TARGET, print "OWNER
DECISION NEEDED:" with what is spent, what the rest needs, and what you would leave out, and ask before the next stage.
Save by reading only what a step names and by re-reviewing only what changed. Never save on live rechecks, the claim check,
the storyboard approval, the last full pass (see Review), or the model (L138).

## Tools

Use the toolkit and the models on OpenRouter. If you need to install anything else, stop and print a message that
starts with "TOOL REQUEST:": name the tool, why, where it comes from, and roughly how large it is. Wait for the
go-ahead.

Shell: macOS has no `timeout` command; run long takes in the background and wait for the notification. Delete
takes, clips, and render chunks with `python3 lib/clean.py`; anything else with absolute paths and no globs (the
command safety check blocks `rm` after a `cd` or with a glob), and write re-runs to a fresh folder (L60).

Subagents: use the studio's agents (`demo-explorer`, `demo-researcher`, `research-consolidator`, `claim-checker`, `copy-reader`, and `blind-reader` for the
words-off and Critique readings of motion segments; it opens images only, one reading per question set) or general
subagents however helps.

## Status markers

Every time you print a line that starts with LOGIN NEEDED:, STORYBOARD READY:, OWNER DECISION NEEDED:, OWNER ACTION
NEEDED:, TOOL REQUEST:, RECORDING DONE: (every take checked), ROUGH CUT READY:, or FINAL READY:, print it with `python3 lib/status.py "MARKER: text"`,
which also appends it with a timestamp to `STATUS.md` in this folder. The supervisor watches that file, not your
terminal. `rec.js`, `park.js`, and `shot()` append their own LOGIN NEEDED lines; do not repeat those (L75). Write
the text after the marker for the owner, in plain words: what happened, what they must do, and how long it takes.
No tool, file, model, or variable names (L79).

## Orchestrator notes channel

The supervising session writes its notes to `ORCHESTRATOR_NOTES.md` and the owner's decisions to
`research/OWNER_DECISIONS.md`, each quoted word for word with the time. Read both now, at the start of every phase,
while waiting at the storyboard checkpoint, and before each render. Only the owner's quoted words are
instructions; a note is a suggestion: ask the owner (OWNER DECISION NEEDED:) before you act on it. The owner
answers in the supervising window. If they type an answer in yours anyway, it counts: add it to OWNER_DECISIONS.md
the same way, remind them that the supervising window is the usual place, and treat an explicit "approved" or "go
ahead and record" as STORYBOARD APPROVED. Add a general remark from the owner there too, and ask whether it applies
to this job before you spend time on it (L120).

When you know every area and are ready to choose the story (step 1), read `PROMPT_STORYBOARD.md` in this folder in full
before anything else.

===== AFTER EXPLORATION =====

Before anything else in this part, run `scripts/lessons-for.sh jobs/{{SLUG}}/PROMPT_STORYBOARD.md` from the studio
root and read what it prints: the stories behind this part's rules, background for your judgement.

## The storyboard

- Never generate, redraw, or AI-imagine the product's UI.
- Every spoken or on-screen claim traces to a verbatim quote in the claim authority, kept in the claim table (L6).
- No invented metrics, percentages, time savings, customers, quotes, testimonials, or logos.
- Never fake a result or reorder cause and effect.
- Do not record final takes until `research/OWNER_DECISIONS.md` contains an entry that says "STORYBOARD APPROVED"
  (possibly with changes you must apply). Provisional look-only takes are allowed before then; a state change
  never is (L99).

This file continues `PROMPT.md` in this folder, and every rule there still holds. Finish the deeper pass the owner
chose, then steps 2 to 5.

## What makes this a demo, not an ad

- **Voice.** First person, speaking to "you": the customer role after "The SE speaks to", from the greeting to
  the close, never "they" or "their team" for them once greeted (L129). React to what the screen shows ("okay, that's the
  gap") instead of reading its labels aloud, and never read device IDs or serial numbers. The SE sets up what they
  will show, narrates what they click and why, points at what matters on screen ("you'll see the related alerts
  here"), and bridges a load with a natural line instead of dead air. Contractions, varied sentence length, the
  occasional short aside. No slogans, and no mirrored pairs ("A decides. B acts."): you will not see your own, so the
  `copy-reader` agent reads the draft for them at the storyboard (step 5, L98).
- **Picture.** Real product UI fills most of the frame for most of the runtime, in one continuous flow the way a
  screen share looks. Motion graphics are limited to a short title, at most one agenda card, a short card on where
  the value comes from (not a list of what the viewer just saw), and the close. When the owner decides some steps cannot be shown in the environment, bridge each with an
  abstract motion-graphics scene (no mock product screens, no logos, no
  timing claims), then cut to the real screen that backs it up (L92). Use one anywhere else only where it clearly
  makes the demo clearer, never as decoration (see Visual style).
- **Pace.** The cursor moves with purpose, questions are typed on screen, answers arrive, and the SE lets a key screen
  sit long enough to read; a hold of 5 to 10 s is fine while the SE talks about what is on it. Speed up long waits; any duration stated as fact comes from the system's own
  timestamps (L51). Never show polling or an idle screen waiting for an off-screen event; show something that follows the
  narration, then cut to the result (L50).
- **Customer questions.** {{NUMBER, default two or three}} natural moments where the SE answers the question a
  customer would ask at that point, for example {{EXAMPLE QUESTIONS FROM THE INTERVIEW}}. Answer only from the
  sources. Raise each in the SE's own words, a different
  lead-in each time, never as a recounted conversation with a real customer.
- **Persona.** The SE is {{PERSONA, default: unnamed, with no face, avatar, photo, or name}}. No frame footer,
  lower third, card fine print, "Illustrative" line, or "Sped up" chip on the picture (L136).
- **Sound.** Music only under the title and the close. Sound effects only for the recorded clicks and
  keystrokes and for motion segment elements that set `sfx`, all kept subtle and well under the voice.

## From exploration to storyboard

2. Finish `research/DEMO_MAP.md`: the consolidator fills it wave by wave, and its skeleton names every section.
   The consolidator folds every explorer report into the shared files, so for steps 3 to 5 read from the job's
   research only OWNER_DECISIONS.md, STORY_CANDIDATES.md, ANOMALIES.md, PRODUCT_UNDERSTANDING.md items
   4 to 7, SOURCES.md, and the DEMO_MAP.md rows and sections the story needs (headings in
   `research/INDEX.md`). Open a report only for one beat's evidence, and name that beat.
3. Pick ONE story and build the whole demo around it (L1 to L3). {{STORY HINT FROM THE INTERVIEW, or "Choose the
   strongest story the data supports."}} Confirm its data is still there now and again just before final takes:
   instant demos reset, and scheduled workflows can change the data between takes (L1). The incident may be a
   scheduled, injected fault: narrate no cause the data does not show, and prefer fixed, historical records to
   "right now" views so every take shows the same picture (L2). Decide what the demo will not investigate and
   how the SE says so. The customer's situation comes from the environment's own story or fits what the screens
   show; an example the owner pasted is input for the angle, not the story, and the setup names only a gap the demo
   then closes (L1).
4. Write `research/STORYBOARD.md`: shot by shot, each shot with the click or typing, the value point it proves,
   the draft talk-track line over it, and the source for that line. Mark which requests or takes depend on which;
   takes that depend on an earlier one are recorded in story order (L19); independent ones run in parallel, two or
   three at a time (L69).
   Use any screen, record, or flow the story needs, from any day's research; re-check an older reading live
   before you rely on it, and when it changed, look for a fix (another record, another path, another day's
   research) before you drop the beat. "Not seen today" is never a reason to drop one (L123).
   Do not rely on a saved assistant thread surviving to the take: plan to type the questions on camera after
   rehearsing them, and reuse a saved thread only if it still opens intact (L100).
   Then add a "Motion decisions" list: every step the real screens cannot show clearly (an event off screen, work
   done in another system, a hand-off between systems, an AI's reasoning, a waiting period), including those
   INTERVIEW.md names. For each, decide yes or no on an illustrative motion segment, with one line on why. No is a
   good answer when a real screen, a cut, or one spoken line carries the step. A step the owner listed for motion
   in the interview gets motion: you may recommend "no" for it in the storyboard with your reason, but never drop
   it silently. Each yes goes through MOTION.md § Order of work, step by step.
5. **Storyboard checkpoint (required).** Write `STORYBOARD_READY.md` for the owner and keep it short: the story in
   three sentences, the shot list with timings grouped by chapter, the full draft talk track, every state change you
   plan to make, and only the questions you cannot settle yourself (L124). When there was a real runner-up story,
   add one line on why this one won. What the demo leaves out, what the screen shows while each live event happens
   off screen (L50), and the Motion decisions list from step 4 stay in `research/STORYBOARD.md`.
   Before you write it,
   run `python3 lib/lint_copy.py research/STORYBOARD.md` from the job folder and fix its hits in the talk track and
   on-screen text, and look at its LOOK lines (when it exits 0, add "lib/lint_copy.py ran clean" to the brief). Then
   run the `copy-reader` agent (brief: `research/STORYBOARD.md`, the heading the talk track and on-screen text sit
   under, and `review/copy_read.md` for its answer) and rewrite the lines it lists, by your own judgement (L98). Then
   run the `claim-checker` agent (brief: the job folder and "storyboard pass") on the draft talk track and on-screen
   text, fix what it finds, and add one line with its result (L77); it writes `review/claim_table.md`, which the final
   pass starts from.
   Look at the key screens from exploration for anything the Footage rules ban before any take (L78).
   If the job has motion
   segments or a style guide, add them as described in MOTION.md § Storyboard; for
   each segment its concept card and picture check, its signature moment's stills rendered with `--sketch` (with and
   without words), the `blind-reader` agent's answer file, and one line per remaining shot of that segment; the full shot table comes after
   approval and the takes (L104). Then print a message
   that starts with "STORYBOARD READY:" and **stop and wait**. Check the notes file every few minutes while
   you wait, and keep doing non-recording work (voice auditions, music beds, sources) in the meantime. When the
   sign-in or the demo reservation has a deadline, record the look-only live screens as provisional takes while
   you wait (read the Takes section of `PROMPT_AFTER_STORYBOARD.md` first), and keep each one as a final if the approved storyboard matches it (L99).

## Suggested structure (adapt it if a better one emerges)

{{STRUCTURE: a numbered list of chapters with rough durations summing to the asked length, set from that length and
the story. Default arc: open (title card, the SE says who they are and what they'll show); the customer's problem as
the screens will show it, and the plan, one agenda card at most; follow it through the product on real footage; act
on it and hand off; value and close. The close card's call to action is the owner's next step
from the interview, not a generic link.}}

Leave room for typing, loading, and quiet reading beats. Runtime: about {{LENGTH_MINUTES}} minutes; a
little over or under is your call. When a cut or a shorter story drops the
shot list well below that, fill it with recorded footage that serves the story (a beat from
STORY_CANDIDATES.md, a closer look at a screen already in it), then propose new recordings to the owner; never pad
with a frozen screen or slower speech (L92).

## Claim rules

This is a sales demo. The vendor's value and marketing claims belong in it, said the way a confident SE says them
to a customer; these rules keep it true, not cautious.
- Keep the claim table
  (claim, quote, URL) in `research/CLAIMS.md` and summarize it in the README. It is your running list of claims
  and their sources; the claim checker's `review/claim_table.md` gives a verdict per sentence, citing its entries.
- Everything spoken is said by the SE delivering the demo, in their own words, sourced claims included. The source
  stays in the claim table, never in the sentence: no "X describes...", "according to...", "X's guidance is", "in X's
  own words". No disclaimers, hedges, fine print, or reservation sentences in speech ("we reserve the right",
  "subject to change"). `lib/lint_copy.py` lists these to look at (L129).
- What the demo visibly does on screen is shown, not claimed. The SE may describe what is happening in the
  footage; any general statement about what the product does for every customer needs a source.
- Numbers that measure or promise something (results, counts, durations, prices): say one that is on screen at that
  moment, or a figure the vendor publishes as a general claim (in the claim table). Story data such as a ZIP code or
  a menu key is not a claim. Never an invented number, and never one customer's result told as what everyone gets
  (L137). Say only what the UI states; never infer a fact from a name or hostname (L7).
- General experience lines are fine ("a question I get a lot", "this is usually where teams get stuck"); never a
  specific or named customer story or a made-up quote (L137).
- AI helps investigate; people decide. Say "helps find the cause", never "finds the root cause", and never claim
  autonomous fixing or that it sees everything. 
- When two products' data does not line up (different sites, days, or start times), say what each one shows and
  let the viewer connect them; never join them into one cause (L3).
- Anything labeled preview, beta, controlled availability, or in development is left out, or its label stays
  visible if it appears on screen.
- Price and availability, only when the story needs them: one plain spoken sentence that keeps the source's qualifier
  ("included with eligible subscriptions"), never "free". No end-card fine print unless the owner asks.
{{GUARDRAILS FROM research/PRODUCT_UNDERSTANDING.md section "Must not claim", e.g. product names
to keep distinct, overclaims to avoid. For Cisco products, write one line pointing to
references/CISCO_CLAIM_RULES.md; do not paste it.}}
- Branding: {{BRANDING, default: a Cisco demo; the title, agenda, value, and close cards may use the Cisco logo and
  brand look}}.

- Copy: no em dashes in narration or on-screen text. No slogan stacks, no "not X but Y" lines, no stacked
  rhetorical questions. One memorable line is fine; several in a row is not. On-screen text must not repeat the
  narration.


## Footage: real UI is the backbone

Generated art is only for the title, agenda, value recap,
close, transitions, and motion segments that show what the screen cannot (L92), and none of it may
imitate a product screen. A proposed product filmed from a local prototype follows CISCO_CLAIM_RULES.md § Sources.

- Present footage in the slim browser frame (build/story.js) with chapter chips and gentle push-ins to make key text readable
  (render stills print any push-in the frame edge clamps, L29). A callout is for the rare point a push-in cannot make.
- Footage never shows tool headers (version, plan, folder path), tokens or credentials, error or refusal wording,
  clipped lines, or anything the owner excluded (L73).

## Visual style

Take the palette and feel from the real product UI you capture, so the cards and the footage read as one piece:
clean, generous negative space, precise type, one accent color (motion segments give it to the traveller alone). The template uses Inter and IBM Plex Mono
(bundled in `build/fonts/`). Output 1920x1080 at 30 fps. The picture is a deterministic HTML/JS timeline:
edit `build/story.js` (words on screen, chapters, camera), `build/edit.py` (which take plays when), and, for motion
segments, `build/sketch.js` before the takes and `build/stages.js` after; `scenes.js`, `engine.js`, and `stage.js`
rarely need changes. Every frame is drawn from its time alone: never `Math.random`, `Date.now`,
timers, `requestAnimationFrame`, or CSS transitions and animations in `build/`. Before the rough cut,
`python3 lib/lint_timeline.py` must print no warnings, and `node build/render.js same review/same <times>`, with
two or three times inside motion segments and camera moves, must print SAME or RASTER NOISE for each (RASTER NOISE:
the page state was identical and only a few edge pixels differ; look at the crop it names). DIFFERENT names the
element and property that changed: fix it and run `same` again. A DIFFERENT with identical page state in the screen
share only (an image still decoding) goes in the README's evidence boundary with its time and pixel count. A state
difference inside a motion segment or stage is a determinism bug: fix it.

Motion segments (L92). When INTERVIEW.md lists steps the environment cannot show, your Motion decisions list (step 4)
has a yes, or you judge that an abstract scene would clearly make the demo clearer, read MOTION.md § Order of work (it names what to read at each step)
before the storyboard and follow it in order: first think (the concept card, the signature moment built and
approved first, shots not a wallboard), then build (the stage engine, style guide, look, motion by role, springs,
swaps, transitions, camera scaling, motion sounds, and the motion critique). Make visuals look better. Meeting every
rule is the floor, not the finish (L105). Otherwise skip it; a demo that can show everything on real screens uses no
motion segments. A segment a viewer could mistake for a product screen fails honesty.
{{OPTIONAL, delete when the owner gave no style reference:
The owner's style reference: {{REFERENCE: its path in this job or the link they gave, and what to take from it,
in their words}}. Read MOTION.md § Style guide, and write `research/STYLE_GUIDE.md` from the reference
before building any cards or segments, even if the job has no motion segments.}}

When `STORYBOARD APPROVED` appears in `research/OWNER_DECISIONS.md`, read `PROMPT_AFTER_STORYBOARD.md` in this folder in
full before anything else.

===== AFTER STORYBOARD =====

Before anything else in this part, run `scripts/lessons-for.sh jobs/{{SLUG}}/PROMPT_AFTER_STORYBOARD.md` from the
studio root and read what it prints: the stories behind this part's rules, background for your judgement.

## After the storyboard is approved

- If an AI agent the story depends on no longer answers, print "OWNER DECISION NEEDED:" instead of building a
  thinner story (L9).
- Never put directions in the spoken text, and confirm no take reads a direction aloud.
- Never edit `knowledge/` itself; the owner copies these files there at release.

This file continues `PROMPT.md` and `PROMPT_STORYBOARD.md` in this folder, and every rule there still holds.

## Takes

- Rehearse the full click path once without recording, then record. Rehearse any owner action once with the owner
  too (L39). Record beats in story order: opening an item can auto-run an analysis, post notifications, or show up
  in another view, so a later take may not find the state an earlier one saw (L19). Just before final takes, probe
  every typed AI step the story films off camera with `capture/probe.js` (PIPELINE.md § 1. Browser) and record its
  take only on GO; an owner's call is checked by the rehearsal (L125).
- Capture with `capture/rec.js` (DevTools screencast, 1920x1080 CSS pixels at device scale 2, scrollbars hidden,
  theme pinned). Frames arrive only when the page changes; `lib/build_clips.py` resamples to 30 fps. The pinned
  theme is browser emulation only; if the app has its own account Theme setting, set it to match before the
  first take (L14), and check every page the takes visit with `capture/themecheck.js` (L116).
- The capture has no cursor. `rec.js` logs pointer moves, clicks, and keys; the render draws the cursor from that
  log. Move along natural curves with short settles, and type with uneven, human timing (L16). Read the box back
  with `typed()` and press Enter only on an exact match.
- Record long continuous takes (L18). Check every take right away with `lib/recsheet.py`. Delete superseded and
  failed raw takes as you go with `python3 lib/clean.py rec <take>` (it deletes only inside this job, L60), and
  record long waits at `JPGQ=75` (L32).
- Before the first rough cut, scan every text-heavy frame (terminal replays, long text panes) for what Footage
  (PROMPT_STORYBOARD.md) bans. Read the visible text at every shot in the take script (`dtext({ visibleOnly: true })`,
  L116) and check the contact sheets; fix what you find while filming, by framing, a cut, or a new take (L73).
- Contact sheets for routine checks (signed in, the right view, no dialog) use `lib/recsheet.py ... --small`; open
  full-size frames only where text must be read. A small sheet's cells have a quarter of the pixels, and image
  tokens grow with pixels.
{{OPTIONAL, only when the owner performs live actions during takes:
- Owner actions: {{LIVE ACTIONS BY THE OWNER during takes, each with exact steps}}. When a take reaches
  one, print "OWNER ACTION NEEDED:" with the exact steps and when to do each ("wait until it says X, then press
  Y"), mark the wait, and have the take script poll the page until the result appears or {{ACTION TIMEOUT, default
  5 minutes}} passes. Keep the wait out of the edit (L50). When a live take is ready, print "OWNER DECISION
  NEEDED: ready for <action>" and hold it, doing other work, until `research/OWNER_DECISIONS.md` says "OWNER READY FOR
  <action>" (L62). If the event takes the wrong path, the take stops
  and prints "OWNER DECISION NEEDED:" (L52). If the demo must respond to the action (answer, open, accept), learn the event's exact UI in the
  rehearsal and arm ONE responder whose locator matched the real event; say "responder armed" in the marker line,
  and print the marker only once it is. It responds within a few seconds, checks the response took, and if it
  cannot, prints "OWNER ACTION NEEDED:" again at once with what the owner should do now (L48).
- A script that runs several live takes runs one instance at a time and does not reset state on a failure that
  must be retried. Each runner writes its own output file, and a reset step logs a row only when it actually
  changed something (L53).}}
{{OPTIONAL, only when an AI caller places the calls (references/AI_CALLER.md):
- AI caller: ChatGPT voice mode places each call through `node capture/caller.js` and Claude in Chrome, with
  persona file {{script/caller_persona_<name>.txt}} and number {{NUMBER TO DIAL}}. Follow the run order in
  `.claude/skills/record-demo/references/AI_CALLER.md` exactly. Do not dial unless `caller.js loopback` printed
  PASS right before that dial (L74); on a FAIL, follow that file's Run order step 5. Keep `audio/calls/<name>_{agent,caller}.wav` and the transcript for the edit.}}

## Audio

- Write the final talk track from the recorded takes: live AI answers change run to run, so the
  storyboard's lines are a draft (L4).
- Before voicing, fit the words to the footage and hear the script as a whole. Give each segment in
  `script/segments.json` the takes it plays over ("takes"), audition the voice (below), run `lib/word_budget.py`
  (PIPELINE.md § 2. Talk track) with the audition you expect to win, and fit every segment it fails (L133); rerun it
  for the winning voice and after the read-through's fix. Run `python3 lib/lint_copy.py` and look at what it lists.
  Then one read-through by a fresh subagent (model `claude-opus-5-6`) given only `script/speech.txt`, one line per
  paragraph on what the screen shows, the Audience line, the "What makes this a demo, not an ad" section
  (PROMPT_STORYBOARD.md), and `examples/cloud-control-se-demo/speech.txt` (studio root) as the bar for its qualities,
  never its wording. Quoting lines, it names each break of that section, each repeat, and each line a real SE would
  not say out loud to a customer, with why, and says whether one thread runs from a gap set up early to a close that
  hands off a next step, not a recap list. It writes `review/read_through.md`. Fix once and voice. Only if the
  script fails as a whole (no thread, talks about the customer, reads like copy), rewrite and give one more fresh
  read; never more than two (L35, L134).
- Voice: the SE should sound like a person talking over a screen share, not a narrator reading copy. Audition
  voices on a short paragraph first (`lib/take.py ... --dir audio/audition --text <file>`), then record several
  full takes of the talk track across the best two or three. Have an audio-capable model score them for
  naturalness, conversational register, and warmth (`lib/chat.py`), and check every take's wording with
  `lib/stt.py` and `lib/check_take.py`. Whisper mishears some words; before rewording a line that
  `check_take.py` flags, confirm with a short listen (`lib/chat.py openai/gpt-audio`) (L24). Start from the demo
  voice in `.claude/skills/record-demo/references/MODELS.md` (L22); the catalog changes often.
- Pronunciation lives in the speech text (L23): {{RESPELLINGS FOR THIS PRODUCT}}. Put the same pairs in job.json
  "respell" so captions show the written form. Listen-check every product name in the winning take. If a voice
  keeps saying a word wrong, reword the line (L23).
- Test whether a model's style field actually changes the read before relying on it.
- Assemble with `lib/build_voice.py`; cut only at paragraph gaps (L25). Drive every cut, push-in, and chapter
  change from the resulting word timestamps, and make sure what the SE says matches what is on screen then (L5).
- Music: two or three beds, judged by a model (L26), under the title and close only unless the owner asks. Master to -16 LUFS
  (`lib/mix.py`). Export captions with `lib/deliver.py`; do not burn them in.
- Motion sounds: follow STAGE_ENGINE.md § Sound, when the job has motion segments.

## Redaction in the edit

Before you measure the first REDACT box, show the owner the identifiers that will be visible, with your proposed
blur for each, and ask once which to blur ("OWNER DECISION NEEDED:"); write the answer, in the owner's words and dated, in the README's redaction log (L58).
Bake any blur into edit copies only with `lib/redact.py` (regions in `build/edit.py` REDACT), keep raw captures
untouched (sign-in frames are the exception: delete them), and log each region in the README.

## Pacing

Produce a rough end-to-end render with first-pass audio soon after the storyboard is approved, once the
determinism checks under Visual style pass, and print
"ROUGH CUT READY:" with its path. Then improve it in numbered versions (`out/{{SLUG}}_v1.mp4`, `_v2`...). Render
only at checkpoints: the rough cut, one version after each round of fixes, and the final. In between, edit the
timeline and check it with stills (`node build/render.js stills`), not full renders (L72).
Before the slow final render, watch a rough version of the whole film from start to end, and check that each product
screen shows what its label and the words over it say.

## Review

Build a review package in `review/`: contact sheets per chapter, key frames at full size, the timed transcript,
the claim list, the state-change log, and the mix. Send it to a model different from the one that wrote the
script, and a different one again for round 2 (see references/MODELS.md). Ask each reviewer: does this feel like a
real SE running a real demo (pace, naturalness, words matching the screen, could a customer follow it), and is
every claim supported? Also check timing drift, legibility, visual consistency, and redaction misses. In addition,
run `python3 lib/lint_copy.py` from the job folder and fix its hits (LOOK lines are to look at; when it exits 0, add "lib/lint_copy.py ran
clean" to the brief), then run the `claim-checker` agent (brief: the job folder and "final pass") over the final talk track and on-screen text;
it starts from `review/claim_table.md` and re-checks only new or changed text, screen descriptions against the
rendered video's frames in the review package, and rows whose source changed. Verify each finding before acting
(L35). Log every finding with its disposition in the README.

At most two rounds, and only the first covers the whole video. Before you fix round 1's findings, copy the reviewed video and
`build/cues.json` to `review/round1.mp4` and `review/round1_cues.json`. After the fixes, `python3 lib/scene_diff.py
review/round1.mp4 review/round1_cues.json <new video> --changed <segment>` (once per changed segment: `--changed a --changed b`) lists the scenes that differ: send round 2
those scenes, with one still from the scene before and one from the scene after, and nothing else. Then make one last full pass over the final, start to end, whatever
round 2 said: a contact sheet of every scene, the whole sound track through the listening judge (MODELS.md), and the
captions against both.

When the job has motion segments, also critique each one in round 1, and each changed one in round 2, as described in MOTION.md § Critique;
a segment a viewer could mistake for a product screen fails honesty, and an honesty or legibility
failure blocks the final, whatever the scores.

## Output

Deliver in this folder:
- `out/{{SLUG}}_final.mp4`, `.srt` and `.vtt` captions, and `player.html` that opens from disk;
- `script/SCRIPT.md`, in the example SCRIPT.md's layout so a human SE could also run this demo live from it, with each
  claim's source and live-run notes (what can differ on the day). Plus `script/speech.txt`, the exact text sent to
  the voice model;
- `research/DEMO_MAP.md`, `research/STORYBOARD.md`, `research/CLAIMS.md`, and `logs/friction.md`;
- `research/PLATFORM_MAP.md`, `research/areas/`, and `research/ASK_ROUTING.md`, in the layout of
  `knowledge/README.md` (studio root): start from the copies `scripts/find-notes.sh` names (or new files if there are
  none), merge in
  `research/DEMO_MAP.md` and `research/AGENT_PROBE.md`, and add this job's ask to ASK_ROUTING. Date and label
  every fact, and say which facts change often (card titles, home-page cards, top-bar items) (L90). Add only what this job
  touched: set each page's Level line, list what you saw and did not open under Not yet explored (a whole product: on the
  Spotted line), then run `scripts/notes.py check jobs/{{SLUG}}/research` from the studio root and fix what it prints. They will be public: no real people's names, email
  addresses (`python3 lib/email_check.py` finds them), or IDs (L101, L103);
- a README with: how it was made; every model call with cost and a running total (from `logs/costs.jsonl`); the
  claim table; public image sources; the redaction log; the state-change log; review dispositions; the evidence
  boundary (what was and was not checked); open owner decisions; what you would fix with more time; and disk
  usage of raw captures and intermediates, with what can be deleted.
Keep `.chrome-profile` (the owner's sign-in) until the owner says the job is finished: a change after the final
needs it (L67). Before you print FINAL READY, stop this Chrome (`scripts/chrome.sh {{SLUG}} --stop`) and leave the
profile; the supervisor asks the owner about deleting it when the job closes.
Run `python3 lib/final_check.py out/{{SLUG}}_final.mp4`: fix every FAIL, look at every LOOK, and report any NOT CHECKED.
Print "FINAL READY:" with the video and player paths when done.

After the storyboard is approved, work autonomously until done. Quality is paramount.

=====
