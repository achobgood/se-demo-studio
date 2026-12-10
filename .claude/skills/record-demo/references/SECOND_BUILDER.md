# A second builder for a late motion segment

When the owner asks for a motion segment (often an opening) after the edit has started, launch a second builder for
it and let the first keep cutting (L127). Give it its own folder (for example `intro/`) with a `MOTION_BRIEF.md` and
a `LAUNCH.txt` whose line is
`Read jobs/<slug>/<folder>/MOTION_BRIEF.md in full and execute it. You build one motion segment only; do not run the steps in PROMPT.md and do not use the job's Chrome.`
(the job's own LAUNCH.txt would run the whole job), and launch it as in SUPERVISING.md § Launch, step 2. The brief holds the owner's
request in their words; that the rules in PROMPT.md and PROMPT_STORYBOARD.md hold and it follows MOTION.md § Order
of work, approval step included; the file split below; and that each of its `STATUS.md` lines starts with "Motion
builder:". Before it starts, put the main builder's half of the split in `ORCHESTRATOR_NOTES.md` and nudge the main
builder (it confirms the note with the owner, L120).
The file split: the motion builder owns `build/stages.js`, `build/sketch.js`, and its own folder (for example `intro/`), and renders
only with `--sketch`; the main builder owns `build/story.js`, `build/edit.py`, `script/`, `audio/`, and every render
of the cut. The motion builder's handoff file, in its folder, holds the exact lines to paste (the new paragraph, its
`script/segments.json` entry, any `story.js` and `edit.py` lines), the literal times in those files the new segment
will shift, the commands it ran with their output, and what it could not test before the new voice take.
