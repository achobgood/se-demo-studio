# Lessons learned

Collected from four real jobs in September 2026: a 90-second Cisco Cloud Control ad, a 5-minute Cloud Control
virtual SE demo (Mexico City incident), a paused Cloud Control plus Webex Control Hub demo, and a Packet Path
explainer, plus sections added in October 2026.

This file is history, not required reading. Each lesson's rule now sits at the step where it applies (the builder
prompt template, PIPELINE.md, SUPERVISING.md, INTERVIEW.md, AI_CALLER.md, or the toolkit code), and that rule
cites the lesson by number, as (L7). Read a lesson to see why its rule exists, or before departing from the rule.
Every lesson applies to any product; products are named only as the example a lesson came from. Product-specific
notes live with their worked example (for Cisco Cloud Control, `examples/cloud-control-se-demo/PRODUCT_NOTES.md`).

A new lesson: write its rule where the builder reads it at that step (or a check in the script that step runs),
cite the next number there, and add the numbered story here. `scripts/check-repo.sh` fails a push whose citation
has no lesson here.

## Story and truth

L1. **One story the data supports end to end beats a feature tour.** Pick one incident (one site, one user, one
    call) and prove it exists before storyboarding. Check it again right before recording: instant demos reset,
    and scheduled demo workflows can re-trigger or change the data between takes.
L2. **Demo tenants inject faults on a schedule.** The Cloud Control demo ran an "AP-Reboot" workflow every two
    hours "to trigger device unrechability events", plus a switch power-cycle workflow. The incident you film may
    be synthetic. Never narrate a root cause the data does not show, and prefer historical, fixed records over
    "right now" views when you need the same picture on every take.
L3. **Keep causal claims honest when the data does not line up** (different sites, different days, different start
    times). Say what each product shows and let the audience connect it. A viewer later asked why the demo "didn't
    pick up the UTD fault as the root cause"; the honest answer was that the story deliberately scoped to one site
    and never asked. Decide up front what the demo will and will not investigate, and say it on screen or in the
    talk track ("The San Jose piece goes to the SD-WAN team") so the omission is a choice, not a gap.
L4. **Write the final talk track after recording**, from what the take actually shows. Live AI answers change
    run to run; a script written before recording will describe answers that never appeared.
L5. **Every sentence about the screen must match what is visible at that moment**, and a result screen must hold
    long enough to read. A claim-check agent caught a line whose supporting text was only on screen during a
    sped-up wait, and a result that was visible for 0.07 seconds while described.
L6. **Paraphrase is not a quote.** Claim tables must carry verbatim source text. A paraphrased Cisco sentence
    presented as Cisco's words was caught and removed.
L7. **Do not infer facts from names** ("data center router" from a hostname). Say only what the UI states.
L8. **Counts in demo data are not claims.** Do not narrate them. Changed by L137: a number on screen at that
    moment may be said.
L9. **An AI product's agents can be unavailable on the day.** In one session only one of eight product agents
    answered in Default mode; others returned "tools are not available". The Webex job's call-quality agent
    errored on four different prompts. Probe every agent you plan to show, build only on what answers, and
    re-check just before recording. If the feature the story depends on does not work, stop and tell the owner
    rather than building a thinner story around it.
L10. **Check what an integration actually shares before designing the story.** Webex Control Hub gives Cloud
    Control inventory only (no alerts, no topology), so no Webex alert could ever start a Cloud Control story.
    Read the product's integration table first.

## Browser and capture

L11. **One Chrome per job, on its own port and profile.** Two jobs in one Chrome break both. `scripts/new-job.sh`
    assigns a free port; `scripts/chrome.sh` starts it.
L12. **Keep DevTools clients few.** With four exploring agents attached at once the endpoint hung twice (a
    renderer spun at 100% CPU for 30 minutes; later `connectOverCDP` hung while attaching). Each agent drives its
    own tagged tab (`capture/tab.js`), at most job.json `max_explorers` at once (default 4 since December 2026, when
    the owner set it after five explorers ran), and none while recording. A Chrome restart with the same profile
    kept the sign-in every time (PIPELINE.md § When DevTools hangs).
L13. **Chrome can auto-update while running** and the DevTools endpoint then stops answering. A restart fixes it.
L14. **Theme flips mid-take.** Apps follow the OS appearance (dark at night) and some have an account-level Theme
    preference that overrides the browser emulation. Pin `"theme"` in job.json, start every take from a known
    state (a page load, or `capture/park.js` in single sign-on apps, L49), and check the app's own profile theme
    setting. One take flipped to dark halfway through and had
    to be re-recorded.
L15. **Shadow DOM hides chat text.** Assistant and canvas conversations often live in shadow roots, so
    `document.body.innerText` misses them. Use `dtext()`.
L16. **Rich text boxes drop fast keystrokes.** A 30 ms typing run produced "hat is going on?I am seeing ... W".
    Type at 80 to 150 ms per key with jitter (`type()` in rec.js), read the box back with `typed()`, and press
    Enter only on an exact match.
L17. **Links inside embedded product pages open new tabs.** Set `target=_self` on the anchor before clicking to
    keep one continuous screen share.
L18. **Record long continuous takes per segment**, not many short clips, so the edit reads as one screen share.
    Cut only where a real SE would switch views.
L19. **Opening things has side effects.** Opening an action auto-ran an AI analysis and posted notifications;
    searching auto-opened the first result; conversations started in one view appeared in another. Record the
    beats in story order, and log every state change in `logs/state_changes.md`.
L20. **Screenshots can hang** on "waiting for fonts"; `shot()` falls back to a raw DevTools capture.
L21. **A take's first seconds may still be loading.** At one cut the next take started while a "Loading canvas"
    spinner was still up. Check the raw frames and start each clip after the screencast stops sending frames
    (the page has settled).

## Voice and audio

L22. **Voice that worked:** `google/gemini-3.8-flash-tts`, voice Iapetus, scored 9/10 for a "calm, assured,
    technical demo voice, not a marketing voice", ahead of Charon, which suited the ad better. One call held a
    whole 820-word script (about 4.5 minutes, about $0.08). Gemini TTS has no working style field. Fish Audio
    needs a voice id; Sesame returned 400; MAI Harper said "won" for WAN. Check the catalog
    (`python3 lib/models.py speech`) because newer voices appear often.
L23. **Pronunciation lives in the speech text**, never in style instructions: "S D WAN", "Thousand Eyes",
    "inter-sight", ISE as the word "ice". When a voice keeps saying the wrong word, reword the line.
L24. **Whisper mishears** ("loss chart" became "last chart"; "Generate summary" became one token). Confirm with a
    short listen by an audio model (`lib/chat.py openai/gpt-audio ...`) before rewording.
L25. **Splice only at paragraph gaps**, loudness-matched to the base take (`lib/build_voice.py` does both). A
    listen check rated two borrowed paragraphs indistinguishable from one continuous read.
L26. **Music beds:** one of three Lyria beds had garbled spoken vocals at 0:12. Always have a model judge them.
L27. **Sound effects:** only the recorded clicks and keystrokes, quiet. No whooshes over product footage.

## Edit and render

L28. **Key the camera to recorded click times** (`FOOT.<take>.clicks`), not to word offsets, whenever a take is
    re-recorded. Word-keyed moves drifted onto the wrong click after a re-record.
L29. **The camera clamps to the frame.** A push-in target nearer the edge than `540/zoom` vertically (or
    `960/zoom` horizontally) is silently moved inward and can land on blank space. Check every push-in in a
    rendered still.
L30. **Camera keys must be in time order**; an out-of-order pair snaps the picture for a frame. scenes.js logs it
    as a console error during render; fix any it reports.
L31. **Render speed:** 8,730 frames in about 5 minutes with 8 chunks. Render stills at chosen seconds
    (`node build/render.js stills ...`) for every check instead of full renders.
L32. **Disk:** a 5-minute job reached 9.7 GB (raw screencast 5.4 GB, 30 fps clips 2.6 GB). Delete superseded raw
    takes as you go and report what can be reclaimed at the end. Waits fill the disk fastest: a 10-minute wait
    that clicked refresh every 5 seconds made 4 GB of raw screencast. During long waits poll less often, record at
    a lower JPEG quality (`JPGQ=75 node capture/rec.js ...`), and delete failed wait takes at once.

## Process

L33. **Real schedule:** exploration about 40 minutes, capture about 40, voice and first render about 30. A full
    job took about 4 hours including two review rounds.
L34. **Real cost:** the 5-minute demo spent $2.66 of OpenRouter for 58 calls; the 90-second ad $1.21. Claude usage
    is separate.
L35. **Review with models other than the writer**, at most two rounds, and verify each finding (reproduce,
    measure, or re-listen) before acting. Log every finding with its disposition. Fresh reviewers always find
    something new; stop at two rounds unless a finding is a real accuracy or legibility defect.
L36. **Reaching a running builder:** a NodeTerm `send` waits until the builder is idle, which in an autonomous run
    can mean the end of the job. What worked: append to the job's `ORCHESTRATOR_NOTES.md`, then `write` a
    one-line nudge into the builder's terminal; it queues and arrives at the builder's next step.

## Own environments

L37 to L62 come from a Webex Contact Center demo (2026-10-14) that the studio's author recorded in their own
sandbox, with live calls placed during takes. "The person running that job" below means that author. They are
grouped by when they apply, so their numbers are not in order across the next four sections.

L37. **In the owner's own environment, do reconnaissance in the job's Chrome.** Exploring first in another browser
    meant a second sign-in. Create the job early, look around through `capture/tab.js`, and write what you confirm
    (exact names, values hidden behind variables or settings panels, which records exist) into INTERVIEW.md's
    "Verified facts", with a "Still unverified" list for exploration to close.
L40. **Time windows limit live takes.** Business hours or a reservation can change what the system does (an
    after-hours path instead of the main one). Record the window and its time zone, check the clock before each
    live take, and do everything that does not depend on it (voice, music, edit) outside the window.
L41. **Show the system's own record of what the screen cannot capture.** Phone audio and other devices are not in
    the screencast. A trace, log, or history view showed the exact text the caller heard, which was stronger than
    narrating it. When the product masks an input in that record, point at the result it produced, not the input.
L42. **Allowed state changes are named one by one.** "No administration" blocked the strongest moment; the owner
    allowed one exact change. Make only that change, reset it after every take, and log both in
    `logs/state_changes.md`.
L43. **Other people's content shares the environment.** Other customers' and projects' records and test objects sat
    beside the demo data. Filter or search every list before it is visible, open records by direct link, and avoid
    list pages that cannot be filtered. Blur the owner's own identifiers too, such as their phone number shown as a
    caller.
L44. **Map surfaces and identities before recording.** An admin console and an operator app needed one identity
    that covered both; the operator app allowed one session at a time, so it had to be signed out elsewhere; one
    surface opened in a new tab. Before each take, check every surface is ready: signed in, stray dialogs closed
    (one opened with a preferences dialog still up), status or presence set.
L45. **Test direct links before relying on them.** A direct URL to a list landed on an account page while the same
    page opened fine from the menu. Prefer navigating through the UI when a link is refused. A refused link can
    land on a sign-in page, which must never be recorded (L47).
L46. **Show the version that is live.** An editor header said "Draft" while the list said "Published". Confirm the
    configuration on screen is the version live traffic uses before narrating it.
L47. **Sign-in screens are never recorded.** The person running that job asked that no password entry at sign-in
    be recorded, and that any recording that caught one be erased. Start takes and screenshots only on a signed-in page and never pass
    through sign-in, SSO, password, or one-time-code pages. If the job's `capture/cdp.js` has `signInReason`,
    `rec.js` refuses to start on such a page and deletes a take that reaches one, and `shot()` will not save one;
    jobs copied before that guard existed lack it, so check by hand there. If a raw frame or screenshot still shows
    one, delete the raw files (not just edit copies), log it, and print "LOGIN NEEDED:".
L49. **In apps with single sign-on, a full page load can pass through the sign-in page** even when the session is
    valid. `page.goto` to an in-app URL, and any brand-new tab, redirected through a sign-in URL for a moment, and the
    guard (L47) rightly killed the take. Record in the long-lived signed-in tab, navigate by in-app clicks, and do no
    page loads mid-take. Put the tab in the take's starting state with a separate park step (`capture/park.js`, not
    recorded), and have the take check where it starts instead of navigating there (`atStart`, PIPELINE section 1).

## Any job: waits, voice, edit, and shell

L50. **Never show polling or idle waiting.** A first cut showed a list's refresh button being clicked while the
    voice described the owner's live action. The person running that job: "That doesn't show well in a demo". While an event happens off
    screen, show something meaningful that follows the narration (for example walk the path the event takes in the
    configuration), then cut to the result already present, starting at the first frame where it is listed. The
    same goes for an empty screen waiting for something to arrive: cut it to a short beat. Keep labeled speed-ups
    for on-screen progress worth watching, such as an answer being generated.
L51. **A speed-up label describes the footage, not the event.** "Sped up · the call took about 80 seconds" was the
    length of the sped-up footage, waiting included; the system's own timestamps showed the call lasted about 45
    seconds. Name what was compressed ("about 80 seconds of waiting"), and take any duration stated as a fact from
    the system's own timestamps.
L55. **A paragraph's last word can be cut off.** Speech-to-text put a paragraph's last word into the gap after it,
    so the voice cut dropped "queue" while the caption kept it. `lib/build_voice.py` now ends with an edge check that
    prints `EDGE MISMATCH <segment>` when a segment's first or last aligned word differs from its script paragraph;
    take that paragraph from another take. A number word can show up as digits and trip it; check those by ear.
L56. **Measure joins; do not ask a listening model about them.** Asked "is there an audible jump?", the audio judge
    said "no" on both versions in one test and "yes, noticeable" on the same kind of join earlier. Asked in detail,
    it gave different answers for two byte-identical files. Use the listening model for gross faults (missing or
    misread words, artifacts heard on a re-listen of a short clip). Decide level questions with a number: the
    active-speech level in dB in about 3 seconds either side of the join, compared with the same spot in the
    original continuous take.
L57. **Edit keys fail quietly** (with L28). `W(word, seg)` takes the first match, so generic words ("Here", "open",
    "after") hit an earlier occurrence; `mono()` then dropped the out-of-order key and the footage drifted. It now
    prints `WARNING <clip>: key ... dropped`; treat that as an error. Prefer distinctive cue words, and use the
    transcribed form of numbers ("3", not "three"). Separately, a 0.2 second gap between two shots flashed a later
    take, because the renderer shows the last shot in the list wherever no shot covers the time. `lib/build_clips.py`
    now warns about gaps between shots and about shots that run past their clip's keys.
L58. **Keep redaction as data, and confirm its scope with a concrete list.** The owner narrowed the scope three times,
    ending at "Only blur caller numbers". Regions kept in `build/edit.py` REDACT and applied by `lib/redact.py` made
    each change a one-minute rerun. After exploration, show the owner the exact items that will be visible on screen
    and ask which to blur, rather than asking in the abstract.
L60. **Shell small print.** `ffmpeg` inside a `while read` loop eats the loop's input unless it has `-nostdin` (the
    toolkit's `run_ff` now passes it). The command safety check blocks `rm` after a `cd` or with a glob: use absolute
    paths without globs, and write re-runs to a fresh folder instead of clearing one. macOS has no `timeout` command;
    run long takes in the background and wait for the notification.

## Canvas apps: read only if the job films a zoomable canvas (a whiteboard, diagram, or flow editor)

L38. **Pick the zoom that fits the page.** When the app has its own zoom and pan controls (a whiteboard, a diagram
    or flow canvas; most have them), use them on camera: hold the whole canvas for about two seconds as an
    establishing shot, then zoom in until labels are readable and pan between areas, the way a person would. When a
    page has no zoom of its own (a regular web page, a dense console or report), push in and pan with the edit's camera in
    `build/story.js` instead, for readability or emphasis; captures are at device scale 2, so push-ins up to about
    2x stay sharp (mind the edge clamp, L29). Avoid browser zoom: it reflows the layout. Say which zoom you used.
    Click an element to open its settings panel so real configuration is on screen; if a click only selects it,
    look for a panel toggle.
L54. **Canvas mechanics** (with L38). Start a drag pan on empty canvas: drags that began on a node or link were
    swallowed, and checking `document.elementFromPoint(x, y)` for the canvas background before pressing made every
    pan exact. Check that a click selected the element you meant: automatic layout drew one box under another, and
    the click landed on the top one. Zoom steps can be coarse (labels 5, 10, 15 px per step), so measure label height
    per step before choosing app zoom plus an edit push-in. The app's own search (type a name, press Enter) was the
    most reliable way to bring an element on screen.

## Live actions by the owner: read only if the owner acts live during takes

L39. **Owner actions during a take.** When the story needs the owner to do something live (place a call, send a
    message), print "OWNER ACTION NEEDED:" (or the marker the job's PROMPT.md names) with the exact steps, append
    it to STATUS.md, `mark()` the start of the wait, and poll the page until the result shows or the timeout
    passes (PIPELINE.md has the pattern). Keep the wait itself out of the edit (L50). Rehearse the action once with
    the owner before final takes; the rehearsal also checks schedules and data that only a live event reveals. If
    the demo must respond to the action, arm a tested responder first (L48).
L48. **Arm one tested responder before cueing the owner.** In a rehearsal the owner sat on hold through several
    re-offers: the first watcher crashed, the second looked for the wrong button label, and a third attempt missed
    because the button sat where ordinary text selectors could not reach it. When the demo must respond to an owner action (answer a call, open a
    message, accept a submission), learn the exact UI of the event during the rehearsal: the label, where it
    appears, whether it sits in a frame or shadow DOM, and how long it waits before re-offering or giving up. Build
    ONE responder from that, prove its locator matched the real event, and cue the owner only after confirming it
    is armed. Nothing else drives that tab while it is armed. It responds within a few seconds, checks the response
    took, and escalates at once if it cannot, rather than waiting silently.
L52. **Owner cues say when to act, not only what to press.** The owner pressed a key while a prompt was still
    playing; the system ignores input during such prompts, so the event took the wrong path. Write the moment into
    the cue ("wait until it says X, then press Y"). Make the take detect the wrong path itself and stop with "OWNER
    DECISION NEEDED:" rather than carrying a bad result into the next take.
L53. **Runners for a live sequence.** A script that ran several live takes in order reset the allowed change on any
    exit, so stopping it to re-arm a later take would have reset the change between cause and effect. Two copies of
    it overwrote each other's output. It also logged a state change before the take that made it, leaving three false
    rows. Run one instance at a time with its own output file; when a step fails and the state must hold for a retry,
    stop without the reset; write a state-change row only after the take's own marks confirm it (a `saved` or
    `connected` mark); and have a reset step log only when it actually changed something.
L59. **The disclosure must not overstate "fictional".** "All caller data are fictional" was untrue: a real person
    placed the calls from a real phone. When the owner performs live actions, say the company, its customers, and
    the story data are fictional, and blur the real identifiers.
L61. **Plan the live-event picture at the storyboard.** The storyboard planned "wait for the call (sped up,
    labeled)", and the owner rejected that footage. The storyboard says what the screen shows while each live event
    happens off screen (L50).
L62. **Owner availability gates live takes.** A cue sat unanswered for 10 minutes while the owner was away. What worked:
    the builder held live takes and did other work until the supervisor wrote "OWNER READY FOR <action>" in
    `ORCHESTRATOR_NOTES.md`; only then did it arm the responder and print the cue.

## Speed and scope (October 2026, a CLI product ad with a Contact Center act)

L66. **Prove the builder can type into a take node before the first take.** A product driven through a terminal
    agent was filmed from separate NodeTerm nodes, and the builder answered each session's questions with NodeTerm
    `write`. Claude Code's permission check refused that write on the first take; the take waited about 30 minutes
    until the owner approved it. The studio settings now pre-approve that write, and the builder sends one test
    write to an idle node before the first take, so any approval is asked for before filming starts.
L67. **Settle the whole scope before the first final, and keep the sign-in until the job is closed.** One ad grew
    three times after its final (a Contact Center act, then a live call, then a knowledge base). Each round needed a
    new storyboard, a restarted Chrome, a new sign-in (the profile had been deleted at the first final), and new
    renders. Ask for the must-show list per product area with a length ceiling, and delete `.chrome-profile` only
    when the owner says the job is finished.
L68. **When the product is a conversational agent, read its question rules before writing requests.** The agent
    under demo always confirmed the target and asked for plan approval, whatever the request said. Requests written
    without knowing that went through two storyboard rounds. Read the agent's own instructions, list what it will
    ask, put the details that matter in the request, and plan the rest of the answers.
L69. **Run independent sessions side by side.** Five builds ran one after another for about 35 minutes; later two
    unrelated builds ran at once in separate nodes with no conflict. The storyboard marks which requests depend on
    which, and independent ones run in parallel, two or three at a time.
L70. **Check the sign-in right before a take that changes the product.** A product session expired three times in
    one job, once in the middle of a filmed import. Re-park the tab and confirm it is signed in immediately before
    any take whose action cannot be repeated freely.
L71. **A compacted builder sits idle.** With auto-compact off in the owner's personal settings, the builder hit its
    context limit, compacted on the owner's command, and then waited at an empty prompt with work pending. The
    studio settings now turn auto-compact on, and the supervisor checks for "idle with work pending" after any
    quiet stretch.
L72. **Render only at checkpoints.** While waiting on a second builder, the first rendered four interim versions
    nobody had asked to see, and the owner asked why. Render the rough cut, one version after a round of fixes, and
    the final; edit the timeline in between.
L73. **Scan every text-heavy frame before the first rough cut.** Terminal replays showed the tool's header (version,
    plan, and folder path), a paragraph about a rejected login token, and a clipped line. The supervisor caught them
    in the rough cut, which cost a render. A per-frame text scan for banned strings, error wording, and clipping,
    run while filming, caught the rest before review.

## Sharing with new users (October 2026, an independent review of the October jobs)

L75. **A marker the supervisor never sees helps nobody.** In one job a take was deleted because a sign-in page
    appeared, and `rec.js` printed LOGIN NEEDED in the builder window only; STATUS.md never got the line, so the
    owner was not told. `rec.js`, `park.js`, and `shot()` now append their own LOGIN NEEDED lines, and the builder
    writes every other marker with `python3 lib/status.py`, one pre-approved command that prints and logs it.
L76. **Say who approves, and where.** At one storyboard the owner asked "who approves the storyboard? me?", and
    the approval was typed into the builder's chat instead of the supervisor's, so the notes channel went quiet. The
    supervisor now says plainly that the person approves, and answers in the supervisor's window.
L77. **Run the claim check before the storyboard is shown, not after.** One storyboard was approved less than two
    minutes after STORYBOARD READY, while the status line still said the claim check was "landing now"; another
    job fixed eight unsupported claims between v1 and v2. The builder now runs the claim checker on the draft and
    puts its summary in STORYBOARD_READY.md.
L78. **Show the picture at the storyboard.** The first time anyone saw a frame was the rough cut, where the owner
    found a tool header with a folder path, a token paragraph, a clipped line, and refresh clicks under narration.
    Each cost a render and a review round. STORYBOARD_READY.md now carries a contact sheet of the key screens.
L79. **Relay in plain words.** Status lines that reached the owner said "added a setSinkId pin" and "WATCHER
    ARMED". Markers and relays now say what happened, what the person must do, and how long it takes, without tool
    names.
L80. **The wrong folder fails quietly.** Two supervising sessions started one folder above the studio root, so the
    researcher ran as a general-purpose agent with its brief pasted in. Setup now refuses to pass outside the
    studio folder, and preflight checks for `.demo-studio` first.
L81. **Live actions cost the owner hours.** One job sent 9 call cues for 3 usable calls and waited about two hours
    on the phone side, an hour of it with the owner away; another spent about two hours on AI caller audio before
    the first usable call. For a person's first job, recommend no live actions, and present the AI caller as an
    advanced option that needs them for an hour or more.

## AI caller: read only if ChatGPT places the calls (references/AI_CALLER.md)

L63. **Two cables, and check which track the call lands on.** One virtual cable cannot carry both directions; each
    side hears itself. With two, the Webex speaker and microphone are easy to swap: on 2026-10-16 the call's
    ringback and the phone user's voice landed on the 16ch track and ChatGPT heard nothing for three calls. The
    call side belongs on the `agent` (2ch) track; check it before blaming anything else.
L64. **ChatGPT runs in the regular Chrome, not the job's Chrome.** A DevTools microphone grant in the job's fresh
    profile lasted only while the command was connected; voice mode then lost the microphone and showed "Enable
    microphone access in Settings". The page log said "mic BlackHole 2ch" because it logged the request, not the
    result. Log results only, and use the Chrome where chatgpt.com already has the microphone.
L65. **Decide "is the call live" from audio, not the transcript.** Voice turns can reach the ChatGPT page late or
    not at all, and nothing appears while the phone rings. A transcript silence timer hung up before the call was
    answered. `caller.js watch` reads the live recordings instead.
L74. **Claude in Chrome sees only its own tab group, and a reload drops the audio patch.** A builder could not see the
    owner's open ChatGPT tab, opened its own in a new tab group, and found it signed out. Later a page reload left
    the call silent: the call reached the product, but nothing reached the cable. Open chatgpt.com in the builder's
    tab group and have the owner sign in there first, never reload a patched tab, and run `loopback` right before
    each dial.
L82. **The Mac's sound output goes on the cable too.** AI_CALLER.md said to leave the Mac's sound output alone and
    let the tab patch route ChatGPT's voice. In two jobs (a Contact Center outage agent and a bike-shop repair
    agent) the call side heard ChatGPT only once macOS sound output was set to BlackHole 16ch. Setup now sets it,
    and the after-job list sets it back.

## Feasibility first: a customer asks "can product A act on product B's decision?" (November 2026)

L83. **Break the customer's ask into links and mark each one before exploring screens.** The ask was "after the
    analytics product decides, can the operations platform remediate?" The useful map was the chain: decide, send,
    receive, approve, act, verify, report back. For each link, write verified (seen in the tenant), docs (official
    documentation only), or absent. In that job the receiving feature existed but had nothing configured (an empty
    webhooks list), and the deciding product's response module was not installed at all. Both facts surfaced after
    an hour of screen tours; a ten-minute pass over the chain would have found them first and set the demo's honest
    boundary.
L84. **Open the steps before trusting a workflow's name.** Demo catalogs contain validated, well-described
    "remediation" workflows whose steps are wait timers with no target: a storyboard, not enforcement. Another
    workflow's "quarantine" step only stored a variable. Before building a story on any automation, open two or
    three of its action steps and read the step type and target, and check its run history. Say "illustrative" on
    screen for anything that is a storyboard.
L85. **Search the product's marketplace for verified items before calling a capability undemonstrable.** The only
    real, documented example of the pattern the customer asked about was an uninstalled, vendor-verified item in the
    product's exchange. Its details page carried the request body, the outcomes, the release path, and the limits,
    which made it showable without installing anything in a read-only tenant.
L86. **Treat the product's AI assistant as a lead, not a source.** It listed matching catalog items and quoted the
    right documentation, but could not return the definitions it was asked about, and said so. Use its answer to
    pick what to open, then confirm in the editor or settings page. Its quoted documentation still needs the real
    page.
L87. **Start the documentation research in parallel at the beginning.** Two background research agents with narrow
    briefs returned in about three minutes with the deciding facts (the sending product's built-in action cannot set
    an auth header; a verified exchange item already implements the pattern). Launch them as soon as the chain in
    L83 shows which links need documentation, while the browser explores the rest.
L88. **Click the product's own links; do not type or guess URLs while exploring.** Guessed paths returned "page not
    found" twice where the menu path worked, and the owner stopped a constructed search URL. Clicking is also the
    path a presenter uses on camera. The browser extension may also refuse a linked domain until the owner allows
    that site in the extension; ask for it at the start, since spoken permission does not change the setting.

## Owner coaching (November 2026, the same cross-product job as L83 to L88)

L89. **Answer from the live product first, local notes second.** Asked whether a demo existed for a customer's
    question, the session started by searching local files, and the owner redirected it to the signed-in product
    in the browser. When the ask is what a product can do, open the signed-in product and its official docs first,
    and think as the SE would: what each customer role must believe by the end.
L90. **Find the workspace's earlier research, then re-verify it live.** The owner had to point at an existing
    research folder for the same product, and then asked for live exploration on top of it rather than reliance on
    it. Spend two minutes searching `jobs/*/research` for the product before exploring, use what you find as a
    map, and re-check every fact you build on. A map is a dated snapshot: in December 2026 a map three weeks old was
    stale on cards, the top bar, and which agents answered, and a story beat had to be reworked. When you propose a
    story from notes, tell the owner the date its card and menu names were checked (INTERVIEW.md question 5).
L91. **Know the studio's own tools before proposing a format.** The session proposed a silent explainer, and the
    owner pointed out that the studio already makes AI narration and music through OpenRouter. Setup had just
    printed the OpenRouter key line, and the pipeline has voice, music, and click sounds. Read SKILL.md,
    PIPELINE.md, and the setup output before proposing any deliverable.
L92. **Cover what cannot be shown; do not shrink the video to fit.** The session proposed 25 seconds, then 90; the
    owner wanted the full 5 minutes, with motion graphics and on-screen text standing in for the parts the
    environment could not demonstrate. Keep the default length and bridge each missing step with an abstract
    motion-graphics scene (now built as a stage, MOTION.md) and on-screen text labeled illustrative: no mock product screens, no
    logos, no timing claims, and a cut back to the real screen that backs it up.
L93. **Read a shared reference for what it changes in the build.** A video about motion-graphics technique was
    judged unrelated because it was not about the product; the owner meant it as input on technique. Ask what a
    reference changes in technique, style, or process, not only whether its topic matches.
L94. **Opus where reasoning matters; a cheaper model or a script for mechanical work.** An evaluation subagent went
    to a cheaper model, and the owner moved it to Opus, then set the rule: Opus for subagents whose work needs
    reasoning, Sonnet or Haiku acceptable for mechanical work, and no expensive model calls for renders. Research,
    evaluation, storyboard, script, and claim work run on Opus. Renders and scans run as scripts; render checks,
    screenshot passes, and file sweeps may use Sonnet or Haiku. Name the model when you launch the subagent.
L95. **Ask the viewing surface once, then check only that.** A render check spent effort at phone widths that the
    owner did not need. Assume a desktop presentation unless told otherwise, and skip phone-width checks.
L96. **Look before asking the owner for a link or an identifier.** The session asked for the product's address,
    then found it in the open tabs a minute later, and later asked for a launch link again. Check open tabs, other
    jobs' `job.json` `app_url`, and research notes first; ask only for what you cannot find. Signing in stays with
    the owner.
L97. **Write the resume prompt and a friction log in the first hour.** The owner had to ask for both: a prompt the
    next session can resume from, and an honest account of where the work was slow. Keep both in the job from the
    first checkpoint, so lessons come from notes, not recall.
L98. **No mirrored pairs in copy.** A walkthrough headline read "[Product A] decides. [Product B] carries it out.",
    and several talk-track lines used the same shape, although the copy rules already banned slogan stacks. The
    owner rejected the pattern as generic AI writing. Before showing narration or on-screen text, search it for two
    short parallel sentences with swapped subjects, "X, not Y" turns, and tidy closing lines, and rewrite each as
    one plain sentence that says what happens.

## Building against a deadline (November 2026, the same cross-product job, builder phase)

L99. **Under a sign-in deadline, record look-only screens before approval.** The owner had about 1 hour 50 minutes
    left on the demo sign-in. The builder explored for 40 minutes, wrote the storyboard, and recorded every live
    screen as a provisional take while waiting for approval; the approved storyboard matched, the takes became
    finals, and the final video was done as the window closed. Only look-only takes qualify: no state change before
    approval.
L100. **Saved assistant threads can disappear before the take.** A thread used in planning earlier the same day was
    gone when the builder explored. Rehearse the questions off camera and type them on camera; treat a saved thread
    as a bonus, and check it still opens intact before building a shot on it.

## Learning the platform for the person who asked (November 2026, owner direction after the same job)

L101. **Learn the platform yourself and write down what you learn.** The person asking for a demo often cannot
    show you the product: they may be selling it, not operating it. In the cross-product job the session had to
    find every click path, what each screen held, and which features were real or staged, without a guide.
    Explore the signed-in product until you can drive it unaided, and record it as you go in a platform map
    (surfaces, click paths, what is real, what is staged or empty, what changes state, what failed) that the
    next job on the same product can start from.
L102. **Send research out to subagents from the start.** Exploration and documentation research ran faster when
    separate agents took separate areas in parallel with one shared brief, and slower when one session did
    everything in sequence. Split exploration by product area and documentation by question, give each agent the
    same brief and its own area (the explorer limit is in L12).
L103. **Notes help only if the next session can find them at launch.** Lessons, platform maps, and research written
    in one job sat in folders no new session would look in. Every place knowledge is kept needs a pointer in the
    studio CLAUDE.md, which every session reads at launch, and a helper that finds prior notes for a product, so
    the first step of a new job is reading what earlier jobs learned.

## Concept before mechanics (November 2026, Splunk and Cloud Control motion redo)

L104. **Find the picture of the outcome before designing any motion.** The first redo of this job's motion
    segments followed every motion rule (a camera on a world, one request that changed shape, drawn connectors,
    easing by role, sampled colours) and still read as grey boxes, lines, and a sliding pill. The owner's verdict was
    "That was it?" The rules said how things should move, never what the viewer should see happen. The better plan
    started from the story's verb (what changes in the world when the product acts) and asked what that would look
    like if you could watch it happen. Before any shot list, name the one change the segment exists to show and draw
    it as a physical event a stranger would recognise with the words covered; build that moment first (MOTION.md,
    Think 1 and 2).
L105. **A clean checklist is a floor, not the finish.** The same draft stopped at 47 of its 150 minutes because no
    P0 was open. Passing the rules proved it was not broken, not that it was good. Before stopping, look at the
    middle frames and ask whether anyone would remember them; spend the time left on the signature moment.
L106. **Put what research taught into the studio's own files.** The ideas behind L104, the stage engine, and the
    numbers in MOTION.md came from articles and repositories read during one job. A later session never reads those
    sites, only this project. When outside research changes how the studio works, write the rule, its numbers, and
    a worked example into the reference file a session will read (MOTION.md, PIPELINE.md, the job template), not a
    link and not a job's research folder.
L107. **Test new guidance blind, on a different job, before trusting it.** After the motion guidance was rewritten, a
    fresh session given only the studio files and another job's script found its own concept, but two of its first
    drafts were still boxes and arrows, and it copied a worked example that happened to match its topic. The guidance
    had also carried the original job's own answer as an example. When guidance changes, have a fresh session use it
    on a job it was not written from, and read where it struggled; keep worked examples on topics no real job uses.

## Read and relate (November 2026, a Contact Center AI agent redo with motion segments)

L108. **Every drawn object must be recognisable without a label and stand for something real in the demo.** A
    queue of waiting calls was drawn as four thin side-view chairs; at their size on screen they read as the letter
    "h". A blind reader said the chairs could also be letter-like shapes, and the builder filed that as polish and
    rendered two cuts with them. The owner asked what the odd shapes were and why they were there: motion graphics
    exist to make the demo clearer, so every element must make sense to a viewer and belong to this demo. The
    caller's phone in another segment was too faint to see until it changed colour. For each object, write a prop
    line in the concept card (the real thing it stands for, the public-sign convention it follows, its smallest size
    on screen), crop it at that size for an Object reading, and treat a misread as a failed drawing (MOTION.md, read
    and relate, firm).

## Know the whole platform first (December 2026, a Cloud Control pitch demo)

L109. **Touch every surface quickly before choosing the story, then let the owner pick the depth.** The builder
    explored only the surfaces the owner's proposed story named and posted a storyboard; the owner scratched it: "How
    can you ever build a demo without knowing what a platform shows?" The census that followed had no depth limit and
    ran past four hours with 25 explorer reports; the owner: "we can't boil the ocean." When the AI went down, its
    rows had no status. One quick pass over every surface, then the owner sees the census and story candidates and
    picks where to go deeper (BUILDER_PROMPT_TEMPLATE.md § Understand before you film, step 1).
L110. **A limit is the owner's only if the owner said it.** A prompt's Allowed line listed limits the owner never
    set, and AI Canvas was left out of the story; the owner: "Everything is on the table that the demo environment
    allows." Write permissions in the owner's words and ask about anything inferred (INTERVIEW.md question 7).
L111. **Build the census from the docs as well as the menus.** The docs named controls no menu shows (an "AI
    Insights" filter, a per-asset "Issues" tab, the assistant's @ agent picker), and an explorer called one absent
    without opening the filter the docs name. Give each documented feature its own row and look where the docs put it.
L112. **Audience and status are asked every time, never defaulted.** The interview offered "Internal draft (default)",
    the job template's disclosure began "Internal draft.", and the builder listed "audience: pitch-contest judges,
    SE leadership and peers" and "internal draft" as defaults for the owner to confirm. The owner: "There should never
    be default audiences or status, those should be asked every time." Ask both in the interview (INTERVIEW.md
    questions 3 and 10) and write the owner's own answer into the prompt.

## Look without touching (December 2026, the same Cloud Control pitch)

L113. **A write block is not a neutral observer.** Opening an Actions list started an unopened action's analysis; a
    hand-built block armed before load broke sign-in twice, and blocking a context update may have failed two
    analyses. `capture/guard.js` arms only on a loaded, signed-in page; still, never open an item whose first open
    starts server work (demo-explorer.md).
L114. **Click by role and exact name.** Loose selectors hit a product tag on an action card and a prompt chip that
    sent a question to a shared thread. Use `safeClick`, and list state-changing controls in job.json `deny_click`
    (PIPELINE.md § Browser commands).
L115. **Never print an address as it is.** A cross-launch address carried a sign-in token after `#cl_token=`, and
    `tab.js` printed it on every call. Print addresses through `C.safeUrl`.
L116. **Judge what the viewer sees from the whole picture.** A one-pixel theme check gave a wrong diagnosis, three
    "scrolled" screenshots were identical, and page text held a collapsed panel's thread titles. Use
    `capture/themecheck.js`, heed `shot()`'s identical-screenshot warning, and read `dtext({ visibleOnly: true })`.
L117. **Let the machine write the time.** Hand-typed state-log times were wrong (20:05 logged as "~20:55"). Use
    `python3 lib/logchange.py "what" "where" "why"`.
L118. Folded into L90.
L119. **Ask which products and tools the demo may show or name.** The scope moved three times after launch (security
    content, IQ, ServiceNow, third-party tools). Ask it in the interview (INTERVIEW.md question 6).
L120. **Only the owner's quoted words are instructions.** A supervisor note said "Drop Cisco IQ (and ServiceNow)";
    the owner had never named ServiceNow. A general remark ("most home pages don't show everything") was taken as an
    order and cost about 75 minutes of explorer time. Storyboard answers typed in the builder's chat left it unclear
    whether recording could start. Owner decisions now live in `research/OWNER_DECISIONS.md`, quoted with the time;
    anything else is confirmed first (BUILDER_PROMPT_TEMPLATE.md § Orchestrator notes channel).
L121. **Recheck what looks off; the environment changes.** Counts, health scores, and agent answers changed or
    contradicted a page within minutes, and explorers moved on. Recheck such readings live twice with times and close
    each in `research/ANOMALIES.md` before the storyboard builds on either side (demo-explorer.md).
L122. **One hung tab froze every agent.** Playwright's connect attaches to every tab, so one dead tab stalled every
    agent's browser calls, four times in one session. Next morning six of seven tabs failed the same check while
    healthy: Chrome had frozen them in the background (hypothesis), and bringing each to the front woke it. `cdp.js`
    checks each tab on its own, wakes a failing one first, and closes only one that stays dead (`capture/tabs.js`).
L123. **The storyboard shrank to what was seen today.** A supervisor note said to re-check a screen not seen today
    before the storyboard depended on it; the builder told the owner the storyboard would use only today's screens,
    a limit nobody gave, and beats were about to be dropped. The storyboard's shot list now names the story candidate
    each shot uses, and a "Not used" table gives every other candidate a checkable reason: the owner's quoted words,
    a quoted rule, or a live check from the last 24 hours with the fix that was tried. `lib/storyboard_check.py`
    checks it and `lib/status.py` will not post STORYBOARD READY until it passes. A re-check is a step, not a limit.

## The edit and late changes (December 2026, the same pitch demo, after the rough cut)

L124. **Ask about each chapter, and about the opening, before anything is recorded.** A chapter was recorded,
    edited, and rendered, then cut at the rough cut; an answer about motion between screens was taken to cover the
    opening, so the opening was built last. Ask keep, shorten, or cut per chapter at the storyboard, and ask about the
    opening on its own (INTERVIEW.md question 6). Example (cloud-control-pitch, 2026-12-08): "no motion graphics"
    meant the gaps, not the intro.
L125. **Probe an AI step that varies before filming it, and never overwrite a good take.** The same question gave a
    result, then none, then a result, and each miss cost a full take; a retake under the same name deleted the only
    good one. Example (cloud-control-pitch, 2026-12-08): an AI search gave 2 results, then 0 twice.
L126. **Confirm the blur list before measuring any box.** A storyboard's blur list can go stale by the edit. Example
    (cloud-control-pitch, 2026-12-08): hours of scroll-tracked boxes, then "we don't need to blur".
L127. **A motion segment added late gets its own builder.** Example (cloud-control-pitch, 2026-12-08): a second
    session built the opening in its own files while the main builder cut; a handoff file with exact lines took
    about 20 minutes to integrate, with no fix (SUPERVISING.md § A second builder).
L128. **Park next to the filmed state, not on the way to it.** Example (cloud-control-pitch, 2026-12-08): every take
    of one flow recorded a list of other users' items and creator addresses before the part that was used.

## Narration that sounds like a sales SE (December 2026, the same pitch demo, three rewrites)

L129. **Sales voice, not legal.** The fact check passed "X describes..." as an attributed paraphrase, so
    attribution, hedges, and a pricing reservation reached the speech. Example (cloud-control-pitch, 2026-12-09):
    the owner, "Quit being a lawyer." and "all things said should be said as the SE. They are one
    "delivering" the demo." Sources stay in the claim table, never in the sentence.
L130. **The SE talks to "you".** Example (cloud-control-pitch, 2026-12-09): the script greeted the customer, then
    talked about them in the third person.
L131. **The customer story fits the footage.** Example (cloud-control-pitch, 2026-12-09): the story was copied from
    an unrelated meeting example and did not match the screens.
L132. **The asked length is a floor.** Example (cloud-control-pitch, 2026-12-09): a story trim took a 7-minute ask
    to 5 minutes.
L133. **Fit the words to the footage before voicing.** Example (cloud-control-pitch, 2026-12-09): about 60 s of
    speech on a take of 56.6 s, read as 47.2 s from its last frame instead of its end mark.
L134. **Hear the whole script once before voicing.** Example (cloud-control-pitch, 2026-12-09): no review judged
    how the script sounds as a whole, and the owner had it rewritten three times.
L135. **A subsession is a separate visible session.** Work handed to a "subsession" or "session" goes to a NodeTerm
    canvas session with the exact model id, never an in-process subagent (SUPERVISING.md § Launch). Asked for in
    the cloud-control-pitch studio pass, 2026-12-09.
L136. **Only the title card discloses.** The template also put a frame footer, an AI-voice lower third, value- and
    close-card fine print, an "Illustrative" line on every motion scene, "Sped up" chips, and a player-page line on
    screen. The owner kept only the title card and said of the labels: "they are't important to disclose. They are
    OBVIOUS" (studio pass, 2026-12-09). Add no other on-screen disclosure unless the owner asks for one.
L137. **Sales voice, owner's answers (2026-12-09).** Asked by the hardcoded-rules advisor: numbers, "Screen + vendor
    figures" (a number on screen at that moment, or one the vendor publishes as a general claim; never invented,
    never one customer's result as everyone's); experience lines, "General lines yes, stories no"; still pictures,
    "Remove that concept as a defect entirely. a 5-10 second pause is fine if there is relevant talking."; the
    runtime ceiling, "Ask me each job". With "There should be no guidance for word count as an overall rule because
    every video could be a different length", the speaking rate comes from the job's own voice, not a fixed number.
