# A small change to a finished video

Read this when the person wants one or two scenes of a finished video changed and the footage already recorded can
carry it: a reworded or shorter line, a mispronounced word, on-screen text, a zoom, or a cut inside a recorded take.
No interview, storyboard, sign-in, or builder session: work in the finished job's own folder, in this session, and
make the next numbered version. The old video stays.

It is not a small change when it needs a new recording, a new scene, or a new story order, or when the product screen
itself has changed. For those, say what they cost (SUPERVISING.md § Final report to the person) or follow REDO.md.

**Use the job's own tools, and do not upgrade them for this.** An older job can lack a tool or a mode named here: skip
that step and do the check it names by hand. `lib/scene_diff.py` is the one file to copy in.

## Before you change anything

1. Find the scene: the paragraph in `script/speech.txt` and its name at the same place in `script/segments.json`.
2. Check that the job still has `build/cues.json`, `build/edit.py`, the takes named in `build/cues.json`
   (`base_take` and `overrides`, in `audio/takes/`), and the raw recordings `build/edit.py` uses (`capture/rec/`). If
   the raw recordings are gone, only on-screen text and zooms can change; say so and stop.
3. Read the job's README, `STATUS.md`, and `PAUSED.md` if there is one, for which file is the current final, how many
   versions there have been (`out/` may hold only `_final.mp4`), and steps this job adds to the usual order (a script
   of its own in `build/`, a fade after the render).
4. List the words this scene's picture depends on: every `W('word', '<segment>')` in `build/edit.py` and
   `build/story.js`. The new line keeps them, in the same order, or you move those cues. If the job has
   `lib/fit_report.py`, run it once now, so that it can tell later which cues moved.
5. Show the person the old and new line, or the old and new text, and get a yes. A new or changed product claim goes to
   the `claim-checker` agent first (brief: the job folder and only the changed lines).
6. Copy what the job has of these to `review/small_change/<current version>/`: `script/speech.txt`,
   `script/segments.json`, `script/SCRIPT.md`, `job.json`, `player.html`, `audio/voice.wav`, `out/mix.wav`, and from
   `build/`: `edit.py`, `story.js`, `stages.js`, `cues.json`, `footage.json`.

## Change the voice (skip when no words change)

1. Edit the paragraph in `script/speech.txt`. Keep the number of paragraphs the same.
2. Put that paragraph alone in `review/small_change/<segment>.txt` and voice it with the take's own model and voice (in
   `logs/costs.jsonl`): `python3 lib/take.py T7_me <model> <voice> --text <file>`, with the next free take number. Then
   `lib/stt.py` and `lib/check_take.py` on the new take only. It lists every other paragraph as unaligned and prints
   the rest of the script as one long difference; only a difference in your paragraph matters.
3. **Never rerun `check_take.py` on the older takes.** It rewrites `audio/takes/<take>_paras.json`, where an earlier
   session may have corrected a cut by hand.
4. `python3 lib/build_voice.py <base_take> <every override already in cues.json> <segment>=<new take>`. Leaving out an
   old override brings back a line that was replaced earlier.
5. Compare the new `JOIN` lines with the base take's. When a line now ends on different words, a different step after it
   can be natural: if one is more than 2 dB off, voice the paragraph once more with its neighbours in one file, and
   compare with the step inside that read (L56).
6. Copy `toolkit/job-template/lib/scene_diff.py` into the job's `lib/` and run
   `python3 lib/scene_diff.py --gap review/small_change/<version>/cues.json <segment>`. When it names a new gap, set it and
   run `build_voice.py` again. It moves the later scenes by a whole number of frames, so their pictures stay the same.

## Rebuild and render

Run in this order, with the job's own extra steps where they belong. Commands and arguments: PIPELINE.md § 4. Picture,
PIPELINE.md § 5. Sound and mix, and PIPELINE.md § 6. Render and deliver.

1. `lib/fit_report.py`: fix any MOVED, FAST, or not found line in the changed scene.
2. `lib/build_clips.py`, `lib/redact.py`, `lib/cursor_tracks.py`. **Rebuilding a clip removes its blur**, and an older
   `build_clips.py` rebuilds every clip. So when `build/edit.py` has REDACT rows, always run `redact.py`, then look at a
   still inside every REDACT row, in every scene, before you render. `scene_diff.py` cannot be relied on to see a lost
   blur.
3. Stills of the changed scene and of the cut on each side of it that exists; look at them.
4. `build/render.js motioncues` (only when the job's `render.js` has that mode), `lib/sfx_events.py`, `lib/mix.py`.
5. `build/render_par.sh out/<slug>_v<next>.mp4`, always the whole video, then `lib/deliver.py`. It rewrites
   `player.html` to play the new version.

## Check

1. `lib/scene_diff.py` (copied in above, or now):
   `python3 lib/scene_diff.py out/<old>.mp4 review/small_change/<version>/cues.json out/<new>.mp4 --changed <segment>`.
   A NOT ASKED line is a mistake to fix, or something to show the person; never pass over it.
2. `python3 lib/final_check.py out/<new>.mp4` when the job has it. If not, cut the changed line out of the new video
   (`ffmpeg -ss <start> -t <seconds> -i out/<new>.mp4 -vn -ar 48000 review/small_change/line.wav`, with the ffmpeg in
   `toolkit/node_modules/ffmpeg-static/`) and run `lib/stt.py` on that.
3. Put the new line in `script/SCRIPT.md`, if the job has one, and a dated line in the README with the old and new text.
4. Tell the person: the new file, which is now the final one, and that the old video is still there; the time of the
   changed scene; what `scene_diff.py` said; the cost; and to listen to the changed line and what follows it.
