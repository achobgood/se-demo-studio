# Releasing a new version (owner only)

Teammates only run `git pull` on `main`, so `main` must only ever hold tested, released versions.

## Two copies of the studio

- **Publishing copy** at `~/Documents/se-demo-studio`: you edit here on the `dev` branch. Never run demo jobs here.
  It has `git config --local studio.copy publishing`, so `scripts/setup.sh` reports it as a failure and
  `scripts/new-job.sh` refuses to create a job in it.
- **Jobs copy**: a second clone that stays on `main` and only pulls. Run your real demo jobs here, like a teammate.

## Release steps

1. On `dev`, put the new number in `VERSION` and add a few lines for it to `CHANGELOG.md` with today's date.
   If the release changes what a session does or reads at a step (a new or removed rule, a rule moved to another
   step, a new reading order, a split file), blind-test that change first (L107): give a fresh session only the
   studio files and the script of a job the guidance was not written from, and read where it struggled and whether it
   found each next step from the entry file plus at most two more reads. Keep worked examples on topics no real job
   uses: a blind tester once copied an example because it matched its topic (L107). When outside research (articles,
   repositories) changes how the studio works, write the rule, its numbers, and a worked example into the file a
   session reads at that step (MOTION.md, PIPELINE.md, the job template), never only a link or a job's research folder
   (L106). A wording fix that settles a contradiction
   or corrects a label, and new facts in `knowledge/`, need no blind test.
   If the release adds or moves guidance, give the guidance word count before and after (`scripts/check-repo.sh`
   prints it). Where you can, merge a new rule into an old one or replace the old one, rather than add it beside it.
   When new lessons would add more than about 300 words of guidance, a fresh session that did not write them reads
   each one before it goes in and answers: does an existing rule already cover it, could code do it instead of a
   sentence, and what is cut in exchange. A smaller release skips this. Unlike the blind test, it asks whether the
   guidance should exist. Whatever the release's size, ask those three questions of every new lesson, and sort it
   through the five questions at the top of LESSONS_LEARNED.md before it gets a number.
   CLAUDE.md, SKILL.md, and part 1 of the builder prompt (up to "===== AFTER EXPLORATION =====") are read by every
   job: a release does not grow them without an equal cut there. Compare their word counts before and after.
   Maps point into a file as MOTION.md § Think 1 (a file name, then the start of one of its headings);
   `scripts/check-repo.sh` fails on a pointer that leads nowhere, so rename a heading only together with its pointers.
   If the release changes a file of kind `mixed` in `toolkit/job-template/TEMPLATE_FILES.json` (a template file jobs
   edit, such as `build/comp.html` or `build/scenes.js`), say so in CHANGELOG with the file name: a job that takes the
   change with `scripts/upgrade-job.sh` gets it three-way merged and may have conflicts to settle. A new file in the
   template needs its own line in `TEMPLATE_FILES.json` (`scripts/check-repo.sh` fails until it has one).
   If a job in the jobs copy has newer product notes, copy that newest job's `research/PLATFORM_MAP.md`,
   `research/areas/`, and `research/ASK_ROUTING.md` into `knowledge/<product>/` here, check them against
   knowledge/README.md § Upkeep (it covers a job that wrote one map file), run `scripts/index-notes.sh
   knowledge/<product>`, and add them. Never edit `knowledge/` in the jobs copy: its next `git pull` would abort.
2. Run the repo checks: `scripts/check-repo.sh`. Fix anything it reports.
3. Push `dev` (`git push origin dev`). If the release changes something the test run uses (setup, the test-run
   files, SKILL.md's Step 0, references/TEST_RUN.md, or the job template's capture, voice, mix, render, caption, or player
   code), test it in the jobs copy, which has your key and the installed tools: `git fetch && git checkout dev`,
   start `claude` there and say "do a test run", confirm it finishes and the video plays, then `git checkout main`.
   Do this between jobs, not while a builder is running. The test run never reads the builder prompt, MOTION.md, or `knowledge/`, and never calls
   `scripts/split-prompt.sh` or `lib/lint_copy.py`, so a release that changes only those skips it.
4. Merge into main: `git checkout main && git merge dev`.
5. Tag it: `git tag vX.Y.Z` (the same number as `VERSION`).
6. Publish: `git push origin main dev --tags`, then `git checkout dev`.
7. Tell the team the new version is out and to run `git pull` in their studio folder. A job already under way
   keeps its own copies of the template files; `scripts/upgrade-job.sh <slug>` shows what the new template would
   change in it (a dry run), and `--apply` writes it.
