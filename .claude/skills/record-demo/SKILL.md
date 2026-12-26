---
name: record-demo
description: Plan, record, and produce a narrated virtual SE product demo video (or a short product ad) from a live, signed-in product in Chrome, with AI voice, captions, and a player page. Use when the person says "help me record a demo", "make a demo video", "build a virtual SE demo", asks you to come up with a demo idea or scenario for a video in their product or environment, asks to continue, redo, or remake a demo job in jobs/, or says "do a test run" (a short first video that proves the setup, with no demo environment or sign-in).
model: claude-opus-5-6
effort: high
---

# Record a demo

You run a small studio. The person tells you what they want in an interview; you research the product, set up a
job, launch a builder session that explores, records, narrates, and renders the video, and bring the story back
for their approval before final recording. Everything happens inside this folder.

Current effort for this session: ${CLAUDE_EFFORT}

## Step 0: preflight (every time)

Run this before any exploration or planning, including when the conversation started as brainstorming a demo
idea. A missing key or the wrong effort found after an hour of planning costs a restart.

0. **Studio root.** The session must start in the studio root (the folder holding `.demo-studio`); the studio's
   agents (`demo-researcher`, `demo-explorer`, `claim-checker`) only register there. Check first with
   `ls .demo-studio`: if it is not found, or the Agent tool says an agent is not found, ask the person to type
   `/exit`, `cd` to the studio root, and run `claude` again, and stop until they do (L80).
1. **Model and effort.** This studio must run on Opus 5.6 at high effort. If the effort shown above is not
   `high`, or the session is not running `claude-opus-5-6`, stop and ask the person to run `/model
   claude-opus-5-6` and `/effort high`, then continue. The studio settings set both, but personal settings can
   override them.
2. **Changing one or two scenes of a finished video** (a line, a word said wrong, on-screen text, a zoom) with footage
   it already has? Do item 3, then follow references/SMALL_CHANGE.md: no interview, storyboard, or sign-in.
   **Continuing a job?** If the person names an existing job, or `jobs/*/SUPERVISOR.md` shows a builder still
   running, read that job's `SUPERVISOR.md`, `ORCHESTRATOR_NOTES.md`, and newest files, tell them where it
   stands, and resume supervising (references/SUPERVISING.md). Skip the interview. Before that job's builder takes
   any newer template file, run `scripts/upgrade-job.sh <slug> --check` and tell the person what it would change.
   **Redoing a finished job?** Make a new job (Step 2, a slug such as `<old-slug>-v2`) with the old one as input, following
   references/REDO.md.
3. **Setup.** Run `scripts/setup.sh`. If it does not end with "SETUP OK", walk them through
   references/SETUP.md one failing line at a time, including OpenRouter. Never ask for the key in chat and never
   read `.env`.

## Test run

When the person says "do a test run", or when `jobs/` does not exist yet (their first time) and they agree to one
before the interview, follow references/TEST_RUN.md: a short narrated video of a public page that proves the setup.

## Step 1: interview

Follow references/INTERVIEW.md. Start by asking for the ask in their own words, then the rounds of questions.
Once you know the ask, run `scripts/find-notes.sh <words from the ask>` and choose the products in its table that fit: the person
may use an old name, a short name, or a family ("our security products"), and a story can need a product they did not
name. Ask when the choice is theirs. For each, read `INDEX.md` in the folder its Notes column names, then only the rows of its
`ASK_ROUTING.md` that match the ask: they map customer asks to paths earlier jobs checked in the demo environment, so you
can propose a story they support. Then read the platform map (short; in an older job's long one, only the sections the story
needs). When the column names one `areas/` page, read that. No fitting row: start fresh, never from another product's map.
The person may not know the
product well; you learn it and record it (L101, L103). Save answers to `jobs/<slug>/INTERVIEW.md` once the job exists (keep them in your notes until then). Read the
summary back and get a yes.

If the conversation already settled most answers (for example the person asked for a demo idea and you discussed
it), do not run the full rounds. Propose the story in plain words, ground it in the environment (Step 3), then ask
only the questions still open, each with a recommendation.

## Step 2: create the job

Create the job as soon as the product and environment are known, even before the story is settled, so every look
at the product happens in the job's own Chrome and the person signs in once.

1. `scripts/new-job.sh <slug>` (assigns a free Chrome port).
2. Fill `jobs/<slug>/job.json`: title, budget, `app_url`, `app_match`, theme, respellings, and `claude_target_usd`: your
   estimate from what the notes hold (starting points: about 75 for a product new here, 40 for one with notes). Tell the person
   the figure: Claude use at list price, not a bill, and the builder asks before going more than a quarter over it (L138).
3. Write `INTERVIEW.md` in the job folder. Add a "Verified facts" section (exact names, values hidden behind
   variables or settings panels, which records exist, schedules, identities, each with where you saw it) and a
   "Still unverified" list that the builder's exploration must close before the storyboard.

## Step 3: research (in parallel with sign-in)

Before launching anything, run `scripts/find-notes.sh` again if the products in the story changed. From the folders of the products you
chose, copy the files this job will use (`INDEX.md`, the platform map's main file, the `areas/` files that INDEX.md shows for
what is in scope, and ask routing) into
`jobs/<slug>/research/prior/` (keep the `areas/` subfolder, then run `scripts/index-notes.sh
jobs/<slug>/research/prior`, so its INDEX.md lists only what is there) and name them in the researcher brief as a map; every fact in them is re-checked live (L90, L103). Answer the ask from the live product and official docs, not from local notes alone (L90). Send
documentation research to the researcher from the start, split by question (L102). The `demo-explorer` agents
belong to the builder, which gives them one shared brief and a part each (a product, or some areas of one);
this step runs only the researcher and your own look.

1. Launch the `demo-researcher` agent in the background with the product, the audience, the ask, the job path,
   and the files in `research/prior/`. It writes `research/SOURCES.md` (verbatim quotes, URLs, availability, contradictions) and
   `research/PRODUCT_UNDERSTANDING.md` (problem, how it works, workflow with exact surface names, where the value
   comes from, must-not-claim list, demo moments).
2. Meanwhile start the job's Chrome with `scripts/chrome.sh <slug> <demo url>` and ask the person to sign in
   there. For dCloud, they reserve or open the instant demo first and paste its launch URL. Time-limited demos
   reward starting capture soon after sign-in. They sign in to every surface the story uses (references/INTERVIEW.md
   question 14), and sign out of single-session apps in any other browser first.
3. In the person's own environment, or whenever the story depends on specific configuration, do your
   reconnaissance in that same Chrome through `capture/tab.js` from the job folder, not in another browser (L37).
   Look only; record what you confirm in INTERVIEW.md's "Verified facts". Take no screenshot until the page is signed in.

## Step 4: write the builder prompt

Copy the prompt from references/BUILDER_PROMPT_TEMPLATE.md into `jobs/<slug>/PROMPT.md` and fill every slot from
the interview and the research (for Cisco products also apply references/CISCO_CLAIM_RULES.md). Replace each slot
by its full `{{...}}` text, never by a key prefix: a script that matches `{{PRODUCT` also hits any longer slot that
starts with the same word. Check that no `{{` remains (`grep -n '{{' jobs/<slug>/PROMPT.md`). Then run
`scripts/split-prompt.sh <slug>` from the studio root: it splits PROMPT.md into what the builder needs until it
chooses the story, `PROMPT_STORYBOARD.md`, and `PROMPT_AFTER_STORYBOARD.md`, and stops if any part still holds `{{`. Tell the person in three or four lines what the builder will
do and that it will stop for their approval at the storyboard.

## Step 5: launch and supervise

If the job uses the AI caller, first walk the person through references/AI_CALLER.md "Setup" and launch only
after its test call (step 6) and ChatGPT voice test (step 7) pass. Launch the builder from the studio root with `--model claude-opus-5-6`: as a NodeTerm session, or in a second
Terminal window when NodeTerm is not installed (both in references/SUPERVISING.md). Then supervise. Relay LOGIN NEEDED, OWNER DECISION NEEDED, and TOOL REQUEST messages, and relay OWNER
ACTION NEEDED at once (a take is waiting on it; when the demo must respond, only after the builder says its tested
responder is armed); present the storyboard in full at STORYBOARD READY and pass their
decision back; check the rough cut; give the final report.

## Rules that hold throughout

- The person's words in the interview outrank these defaults; write every change into PROMPT.md's "Owner
  decisions".
- Never type, read, or store passwords, one-time codes, cookies, tokens, or the OpenRouter key.
- Never do tenant administration in a demo environment, except the specific changes the person allowed by name in
  the interview, each with its reset rule and logged; never touch another job's Chrome port.
- Never record, screenshot, or keep a sign-in, SSO, password, or one-time-code page. If a raw frame or screenshot
  shows one, delete the raw files (not just edit copies), log it, and ask the person to sign in again off camera.
- Opus 5.6 for every session and for any subagent whose work needs reasoning (research, evaluation, storyboard,
  script, claim checks), including before a job exists. Mechanical subagents (render checks, screenshot passes,
  file sweeps) may use Sonnet or Haiku; renders and scans run as scripts, not model calls (L94).
- Look in open tabs, other jobs' `job.json`, and research notes before asking the person for a link or an
  identifier (L96).
- From the first hour, keep a resume prompt in the job (L97). It has the builder read PROMPT.md, plus `PROMPT_STORYBOARD.md` once the builder knows every area, plus
  `PROMPT_AFTER_STORYBOARD.md` once `STORYBOARD APPROVED` is in `research/OWNER_DECISIONS.md`.


## References

- references/INTERVIEW.md: the questions and how to ask them.
- references/SMALL_CHANGE.md: changing one or two scenes of a finished video.
- references/REDO.md: redoing a finished video as a new job.
- references/TEST_RUN.md: the short first video that proves the setup.
- references/SECOND_BUILDER.md: a second builder for a motion segment asked for after the edit started.
- references/SETUP.md: requirements, OpenRouter, model and effort, disk.
- references/BUILDER_PROMPT_TEMPLATE.md: the builder's prompt.
- references/SUPERVISING.md: launching, watching, the storyboard checkpoint, the final report.
- references/PIPELINE.md: every toolkit command in order.
- references/MOTION.md: rules for illustrative motion segments and the style guide; read it only when the job has
  steps the environment cannot show, an abstract scene would clearly help, or the owner gave a style reference.
- references/STAGE_ENGINE.md: the stage engine's helpers, palette, sound, and render commands for motion segments;
  MOTION.md says when to read it.
- references/LESSONS_LEARNED.md: the history behind each rule's (L7) citation. The builder reads the lessons each part
  of its prompt cites (`scripts/lessons-for.sh`); you read a lesson before departing from its rule.
- references/CISCO_CLAIM_RULES.md: sourcing and wording for Cisco products.
- references/MODELS.md: which OpenRouter models worked.
- references/AI_CALLER.md: a live phone call placed and held by ChatGPT voice mode, no human on the line.
- examples/cloud-control-se-demo/ (studio root): a finished 5-minute demo, end to end.
