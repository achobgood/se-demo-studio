# Test run

Read this when the person says "do a test run", or when `jobs/` does not exist yet (their first time) and they
agree to one before the interview. It records a short narrated video of a public cisco.com page with the files in
`.claude/skills/record-demo/test-run/`, proving the install, OpenRouter key, capture, voice, render, captions, and player.
No interview, research, claim check, music, or storyboard stop. Run SKILL.md Step 0 first (items 0, 1, and 3).

Tell them first: it takes about 5 to 10 minutes and about 2 cents of OpenRouter credit (the job's cap is $1); a separate
Chrome window opens on a public Cisco page, with nothing to sign in to; leave it alone while it records (about a minute).

1. From the studio root: `scripts/new-job.sh test-run --test-run` (if `jobs/test-run` exists, use `test-run-2`, and
   so on; `<slug>` below). It copies the ready-made test files and settings into the job.
2. `scripts/chrome.sh <slug>`. In `jobs/<slug>/`: `node capture/rec.js take1 capture/takes/test_run.js`, then
   `python3 lib/recsheet.py take1 4 12 26 44` and look at `review/sheet_take1.jpg`: the Cisco page, no cookie banner.
3. Voice: `python3 lib/take.py T1 google/gemini-3.8-flash-tts Iapetus`, `python3 lib/stt.py audio/takes/T1.wav`,
   `python3 lib/check_take.py T1`, `python3 lib/build_voice.py T1` (it must end with `edge check: ok`).
4. Picture and sound: `python3 lib/build_clips.py`, `python3 lib/cursor_tracks.py`, `python3 lib/sfx.py`,
   `python3 lib/sfx_events.py`, `python3 lib/mix.py out/mix.wav`.
5. Render: `build/render_par.sh out/<slug>_v1.mp4 8 out/mix.wav`, `python3 lib/deliver.py <slug>_v1.mp4`,
   `python3 lib/spend.py`. Then from the studio root `scripts/chrome.sh <slug> --stop`.

If a step fails, stop and tell them which part of the setup it points to (key, Chrome, voice, render), using
SETUP.md in this folder. Tell them after: the video is `jobs/<slug>/out/<slug>_v1.mp4` and the player with captions
is `jobs/<slug>/player.html` (offer `open jobs/<slug>/player.html`); what it cost; and that a real demo starts with
the interview, needs a demo environment they sign in to, and takes about 1 to 1.5 hours, depending on video length and demo
complexity (longer if things are added after the final). Offer to start it.
