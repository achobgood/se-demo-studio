# Redo of a finished job

Read this only when the person asks to redo or remake a finished video (for example to use features the studio
gained since it was made).

The old job is input, not the place to work. Read its `INTERVIEW.md`, `research/`, `STORYBOARD_READY.md`, and
`ORCHESTRATOR_NOTES.md`, then ask what should change. Keep the approved order of the old
video unless the person asks to change it. Order: ask what should change and where the old video's
environment is; create the new job early, as for the person's own environment, so every live look happens in its
Chrome; check what survives; only then ask the reuse questions; write `WHAT_CHANGED.md` after the read-back. Plan it
with what the studio can do now, including illustrative motion for steps the product cannot show (INTERVIEW.md
question 6 asks which). Copy narration or footage across only when the person wants them kept; to keep working
in the old folder instead, run `scripts/upgrade-job.sh <slug> --check` first.

Before any question that offers reuse ("keep the old takes?", "reuse the call?"), check what survives and say it in
the question: raw takes in `capture/rec/`, edit clips in `assets/clips/`, call audio in `audio/calls/` (if the old
video played a call), and each record the old video ends on or points to, opened live in the environment (a history
or debug row can expire, some after about 30 days). Raw footage is often deleted after sign-off; when only the
finished video survives, reuse means re-cutting that video, not new edits of old takes. When the old job's notes are
missing, list those records from its `script/speech.txt`, `job.json`, and newest video in `out/`. Kept narration
still goes through the claim rules and the claim checker like new text.

After the read-back, write `research/WHAT_CHANGED.md` in the new job, short, with these headings. The builder reads
it first, instead of the old job's full README and script.
- **Old job**: its slug, date, and length.
- **What survives**: each kind of file above, present or gone.
- **Records checked live**: each record the old video relies on, still there or gone, with the date checked.
- **What the owner wants changed**: in their words.
- **Old files that differ from the template only by known blocks** (only when old code will be carried over): for
  example "`lib/mix.py`: the template plus the call block" (from `diff` against `toolkit/job-template/`), so the
  builder does not diff them again.
- **Facts to re-check**: anything the old video said that the new one may repeat.
