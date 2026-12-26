# Lessons learned

Collected from real demo jobs since September 2026 (Cloud Control, Webex Contact Center, Control Hub, Splunk, and a
CLI product, among others). L1 to L36 come from jobs in September and October 2026; later sections name their job
and month.

This file is history. At the start of each part of its prompt the builder reads the lessons that part cites, as
background for its judgement (`scripts/lessons-for.sh`, owner decision 2026-12-10); nobody else has to. Each lesson's rule sits at the step where it applies (the builder
prompt template, PIPELINE.md, SUPERVISING.md, INTERVIEW.md, AI_CALLER.md, or the toolkit code), and that rule
cites the lesson by number, as (L7). Read a lesson to see why its rule exists, or before departing from the rule.
Every lesson applies to any product; products are named only as the example a lesson came from. What jobs learned
about one product lives in `knowledge/<product>/`, which `scripts/find-notes.sh` finds.

A new lesson is sorted by the maintainer at release; during a job the builder only writes rows in the job's
friction log (`logs/friction.md`).
- A fact about one product or one demo environment goes in the job's `research/` map and reaches
  `knowledge/<product>/` at release. No lesson number.
- A mistake an existing lesson already covers gets one dated example line on that lesson. No new number.
- Anything else gets a number, a short story, and its rule written once at the step that uses it, citing the
  number.

Numbers are never removed or reused: a retired lesson becomes a one-line stub that starts `L<n>.`.
`scripts/check-repo.sh` fails a citation with no lesson here.

## Story and truth

L1. **One story the data supports end to end beats a feature tour.**
    Pick one incident (one site, one user, one call) and prove it exists before storyboarding. Check it again right
    before recording: instant demos reset, and scheduled demo workflows can re-trigger or change the data between
    takes. The customer's situation must fit the footage too. Example (cloud-control-pitch, 2026-12-09): the story was
    copied from an unrelated meeting example and did not match the screens.
L2. **Demo tenants inject faults on a schedule.**
    A Cloud Control demo ran a fault workflow every two hours, so a filmed incident may be synthetic. The builder's
    storyboard step 3 carries the rule: narrate no cause the data does not show.
L3. **Keep causal claims honest when the data does not line up (different sites, days, or start times).**
    Say what each product shows and let the audience connect it. A viewer later asked why the demo "didn't pick up the
    UTD fault as the root cause"; the honest answer was that the story deliberately scoped to one site and never
    asked. Decide up front what the demo will and will not investigate, and say it on screen or in the talk track
    ("The San Jose piece goes to the SD-WAN team") so the omission is a choice, not a gap.
L4. **Write the final talk track after recording, from what the take actually shows.**
    Live AI answers change run to run; a script written before recording will describe answers that never appeared.
L5. **Every sentence about the screen must match what is visible at that moment, and a result must hold long enough to read.**
    A claim-check agent caught a line whose supporting text was only on screen during a sped-up wait, and a result
    that was visible for 0.07 seconds while described.
L6. **Paraphrase is not a quote.**
    Claim tables must carry verbatim source text. A paraphrased Cisco sentence presented as Cisco's words was caught
    and removed.
L7. **Do not infer facts from names ("data center router" from a hostname).**
    Say only what the UI states.
L8. Folded into L137.
L9. **An AI product's agents can be unavailable on the day.**
    In one session only one of eight product agents answered in Default mode; others returned "tools are not
    available". The Webex job's call-quality agent errored on four different prompts. Probe every agent you plan to
    show, build only on what answers, and re-check just before recording. If the feature the story depends on does not
    work, stop and tell the owner rather than building a thinner story around it.
L10. Moved: the fact is in `knowledge/cloud-control/areas/collaboration-control-hub.md`, the rule in demo-researcher.md.

## Browser and capture

L11. Done by `scripts/new-job.sh` (a free Chrome port per job) and `scripts/chrome.sh` (the job's own profile).
L12. **Keep DevTools clients few.**
    With four exploring agents attached at once, the DevTools endpoint hung twice and a renderer spun at 100% CPU.
    `capture/tab.js` caps explorers at job.json `max_explorers` (default 4); PIPELINE.md § When DevTools hangs.
L13. **Chrome can auto-update while running, and the DevTools endpoint then stops answering.**
    A restart fixes it.
L14. **Theme flips mid-take.**
    One take flipped to dark halfway through, and later a one-pixel check misread the theme. job.json `theme` pins it,
    and `capture/themecheck.js` judges each page by median brightness; set the app's own account theme to match.
L15. Done by `dtext()` in `capture/cdp.js`, which reads shadow DOM (demo-explorer.md says to use it).
L16. **Rich text boxes drop fast keystrokes.**
    A 30 ms typing run produced "hat is going on?I am seeing ... W". `type()` in rec.js types at human speed and
    `typed()` reads the box back; press Enter only on an exact match.
L17. **Links inside embedded product pages open new tabs.**
    Set `target=_self` on the anchor before clicking to keep one continuous screen share.
L18. **Record long continuous takes per segment, not many short clips, so the edit reads as one screen share.**
    Cut only where a real SE would switch views.
L19. **Opening things has side effects.**
    Opening an action auto-ran an AI analysis, and searching auto-opened the first result. The builder records beats
    in story order and logs each change.
L20. Done by `shot()` in `capture/cdp.js`, which falls back to a raw DevTools capture when fonts hang.
L21. **A take's first seconds may still be loading.**
    At one cut the next take started while a "Loading canvas" spinner was still up. Check the raw frames and start
    each clip after the screencast stops sending frames (the page has settled).

## Voice and audio

L22. Moved to MODELS.md, which lists the demo voice and the voices that failed.
L23. **Pronunciation lives in the speech text, never in style instructions.**
    For example "S D WAN", "Thousand Eyes", "inter-sight", ISE as the word "ice". When a voice keeps saying the wrong
    word, reword the line.
L24. **Whisper mishears.**
    "Loss chart" became "last chart", and "Generate summary" became one token. Confirm with a short listen by an audio
    model (`lib/chat.py openai/gpt-audio ...`) before rewording.
L25. **Splice only at paragraph gaps, loudness-matched to the base take.**
    Two borrowed paragraphs spliced this way sounded like one continuous read. `lib/build_voice.py` does both.
L26. **Always have a model judge music beds.**
    One of three Lyria beds had garbled spoken vocals at 0:12.
L27. The sound-effects rule is in BUILDER_PROMPT_TEMPLATE.md § What makes this a demo (the Sound bullet).

## Edit and render

L28. **Key the camera to recorded click times (`FOOT.<take>.clicks`), not to word offsets, whenever a take is re-recorded.**
    Word-keyed moves drifted onto the wrong click after a re-record.
L29. **The camera clamps to the frame.**
    A push-in target near the frame edge was moved inward and landed on blank space. The renderer prints each clamped
    camera key with the value to paste (`build/scenes.js`).
L30. Folded into L57.
L31. Folded into L72.
L32. **Disk fills fast.**
    A 5-minute job reached 9.7 GB, and one 10-minute wait made 4 GB of raw screencast. `lib/clean.py` deletes
    superseded takes, and the builder records long waits at `JPGQ=75`.

## Process

L33. Removed: its schedule figures were out of date.
L34. INTERVIEW.md question 12 gives a cost figure; each job's real spend is in its `logs/costs.jsonl`.
L35. **Review with models other than the writer, at most two rounds, and verify each finding before acting.**
    Verify by reproducing, measuring, or re-listening. Log every finding with its disposition. Fresh reviewers always
    find something new; stop at two rounds unless a finding is a real accuracy or legibility defect.
L36. Folded into L120.

## Own environments

L37 to L62 come from a Webex Contact Center demo (2026-10-14) that the studio's author recorded in their own
sandbox, with live calls placed during takes. "The person running that job" below means that author. They are
grouped by when they apply, so their numbers are not in order across the next four sections.

L37. **In the owner's own environment, do reconnaissance in the job's Chrome.**
    Exploring first in another browser meant a second sign-in. Create the job early, look around through
    `capture/tab.js`, and write what you confirm (exact names, values hidden behind variables or settings panels,
    which records exist) into INTERVIEW.md's "Verified facts", with a "Still unverified" list for exploration to
    close.
L40. **Time windows limit live takes.**
    Business hours or a reservation can change what the system does (an after-hours path instead of the main one).
    Record the window and its time zone, check the clock before each live take, and do everything that does not depend
    on it (voice, music, edit) outside the window.
L41. **Show the system's own record of what the screen cannot capture.**
    Phone audio and other devices are not in the screencast. A trace, log, or history view showed the exact text the
    caller heard, which was stronger than narrating it. When the product masks an input in that record, point at the
    result it produced, not the input.
L42. **Allowed state changes are named one by one.**
    "No administration" blocked the strongest moment; the owner allowed one exact change. Make only that change, reset
    it after every take, and log both in `logs/state_changes.md`.
L43. **Other people's content shares the environment.**
    Other customers' and projects' records and test objects sat beside the demo data. Filter or search every list
    before it is visible; when parking before a take, open a record by an address the product gave you (copied from
    the record, never guessed, never in a single sign-on app); and avoid list pages that cannot be filtered. Blur the
    owner's own identifiers too, such as their phone number shown as a caller. Park next to the filmed state, not on
    the way to it. Example (cloud-control-pitch, 2026-12-08): every take of one flow recorded a list of other users'
    items and creator addresses before the part that was used.
L44. **Map surfaces and identities before recording.**
    An admin console and an operator app needed one identity that covered both; the operator app allowed one session
    at a time, so it had to be signed out elsewhere; one surface opened in a new tab. Before each take, check every
    surface is ready: signed in, stray dialogs closed (one opened with a preferences dialog still up), status or
    presence set.
L45. **Test direct links before relying on them.**
    A direct URL to a list landed on an account page while the same page opened fine from the menu. Prefer navigating
    through the UI when a link is refused. A refused link can land on a sign-in page, which must never be recorded
    (L47).
L46. **Show the version that is live.**
    An editor header said "Draft" while the list said "Published". Confirm the configuration on screen is the version
    live traffic uses before narrating it.
L47. **Sign-in screens are never recorded.**
    The owner asked that no sign-in be recorded and that any recording that caught one be erased. `rec.js`, `park.js`,
    and `shot()` refuse such pages and delete a take that reaches one; PIPELINE.md § Sign-in guard.
L49. **In apps with single sign-on, a full page load can pass through the sign-in page.**
    A `page.goto` and every brand-new tab passed through it for a moment, and the guard (L47) killed the take.
    job.json `"sso": true`, `ADOPT`, and `capture/park.js` carry it; PIPELINE.md § Single sign-on and parking.

## Any job: waits, voice, edit, and shell

L50. **Never show polling or idle waiting.**
    A first cut showed a list's refresh button being clicked while the voice described the owner's live action. The
    person running that job: "That doesn't show well in a demo". While an event happens off screen, show something
    meaningful that follows the narration (for example walk the path the event takes in the configuration), then cut
    to the result already present, starting at the first frame where it is listed. The same goes for an empty screen
    waiting for something to arrive: cut it to a short beat. Keep speed-ups for on-screen progress worth watching,
    such as an answer being generated.
    Example (October 2026, was L61): a storyboard planned "wait for the call (sped up, labeled)" and the owner
    rejected that footage, so the storyboard now says what the screen shows while each live event happens off screen.
L51. **A duration stated as fact comes from the system's own timestamps.**
    A stated duration counted sped-up footage with the waiting included: 80 seconds against 45 in the system's own
    timestamps. The builder prompt's Pace bullet and PIPELINE.md carry the rule.
L55. **A paragraph's last word can be cut off.**
    Speech-to-text put a paragraph's last word in the gap after it, and the voice cut dropped it. `lib/build_voice.py`
    prints `EDGE MISMATCH <segment>`; take that paragraph from another take.
L56. **Measure joins; do not ask a listening model about them.**
    Asked "is there an audible jump?", the audio judge said "no" on both versions in one test and "yes, noticeable" on
    the same kind of join earlier. Asked in detail, it gave different answers for two byte-identical files. Use the
    listening model for gross faults (missing or misread words, artifacts heard on a re-listen of a short clip).
    Decide level questions with a number: the active-speech level in dB in about 3 seconds either side of the join,
    compared with the same spot in the original continuous take.
L57. **Edit keys fail quietly (with L28).**
    `W(word, seg)` took the first match of a generic word, and the dropped key made the footage drift.
    `lib/timeline.py` stops on a key that is out of time order and warns on a cue found inside a longer word;
    `lib/build_clips.py` warns about gaps between shots.
    Example (by 2026-10-19, was L30): an out-of-order pair of camera keys snapped the picture for one frame.
L58. **Keep redaction as data, and confirm its scope with a concrete list.**
    The owner narrowed the scope three times, ending at "Only blur caller numbers". Regions kept in `build/edit.py`
    REDACT and applied by `lib/redact.py` made each change a one-minute rerun. After exploration, show the owner the
    exact items that will be visible on screen and ask which to blur, rather than asking in the abstract. The approved
    list can go stale by the edit: confirm it again before measuring the first box. Example (cloud-control-pitch,
    2026-12-08): hours of scroll-tracked boxes, then "we don't need to blur".
    2026-12-10: the list is shown once, before the first box is measured, and no longer at the storyboard.
L60. **Shell small print.**
    `ffmpeg` in a `while read` loop ate its input, and the safety check blocked `rm` after a `cd`. `run_ff` passes
    `-nostdin`, `lib/clean.py` deletes inside the job, and the builder prompt's Tools section has the rest.

## Canvas apps: read only if the job films a zoomable canvas (a whiteboard, diagram, or flow editor)

L38. **Pick the zoom that fits the page.**
    Browser zoom reflowed the layout. The app's own zoom and pan read best on a canvas, the edit's push-in on a dense
    page (BUILDER_PROMPT_TEMPLATE.md § Understand before you film; PIPELINE.md § Canvas apps).
L54. **Canvas mechanics (with L38).**
    Start a drag pan on empty canvas: drags that began on a node or link were swallowed, and checking
    `document.elementFromPoint(x, y)` for the canvas background before pressing made every pan exact. Check that a
    click selected the element you meant: automatic layout drew one box under another, and the click landed on the top
    one. Zoom steps can be coarse (labels 5, 10, 15 px per step), so measure label height per step before choosing app
    zoom plus an edit push-in. The app's own search (type a name, press Enter) was the most reliable way to bring an
    element on screen.

## Live actions by the owner: read only if the owner acts live during takes

L39. **Owner actions during a take.**
    When the story needs the owner to do something live (place a call, send a message), print "OWNER ACTION NEEDED:"
    (or the marker the job's PROMPT.md names) with the exact steps, append it to STATUS.md, `mark()` the start of the
    wait, and poll the page until the result shows or the timeout passes (PIPELINE.md has the pattern). Keep the wait
    itself out of the edit (L50). Rehearse the action once with the owner before final takes; the rehearsal also
    checks schedules and data that only a live event reveals. If the demo must respond to the action, arm a tested
    responder first (L48).
L48. **Arm one tested responder before cueing the owner.**
    In a rehearsal the owner sat on hold through several re-offers: the first watcher crashed, the second looked for
    the wrong button label, and a third attempt missed because the button sat where ordinary text selectors could not
    reach it. When the demo must respond to an owner action (answer a call, open a message, accept a submission),
    learn the exact UI of the event during the rehearsal: the label, where it appears, whether it sits in a frame or
    shadow DOM, and how long it waits before re-offering or giving up. Build ONE responder from that, prove its
    locator matched the real event, and cue the owner only after confirming it is armed. Nothing else drives that tab
    while it is armed. It responds within a few seconds, checks the response took, and escalates at once if it cannot,
    rather than waiting silently.
L52. **Owner cues say when to act, not only what to press.**
    The owner pressed a key while a prompt was still playing; the system ignores input during such prompts, so the
    event took the wrong path. Write the moment into the cue ("wait until it says X, then press Y"). Make the take
    detect the wrong path itself and stop with "OWNER DECISION NEEDED:" rather than carrying a bad result into the
    next take.
L53. **Runners for a live sequence.**
    A script that ran several live takes in order reset the allowed change on any exit, so stopping it to re-arm a
    later take would have reset the change between cause and effect. Two copies of it overwrote each other's output.
    It also logged a state change before the take that made it, leaving three false rows. Run one instance at a time
    with its own output file; when a step fails and the state must hold for a retry, stop without the reset; write a
    state-change row only after the take's own marks confirm it (a `saved` or `connected` mark); and have a reset step
    log only when it actually changed something.
L59. Removed.
L61. Folded into L50.
L62. **Owner availability gates live takes.**
    A cue sat unanswered for 10 minutes while the owner was away. The builder holds live takes until the supervisor
    writes "OWNER READY FOR <action>" in `research/OWNER_DECISIONS.md`.

## Speed and scope (October 2026, a CLI product ad with a Contact Center act)

L66. **Prove the builder can type into a take node before the first take.**
    A permission check refused the builder's NodeTerm `write` and a take waited 30 minutes. The studio settings
    pre-approve that write, and the builder sends a test write before the first take (SUPERVISING.md § Launch).
L67. **Settle the whole scope before the first final, and keep the sign-in until the job is closed.**
    One ad grew three times after its final (a Contact Center act, then a live call, then a knowledge base). Each
    round needed a new storyboard, a restarted Chrome, a new sign-in (the profile had been deleted at the first
    final), and new renders. Ask for the must-show list per product area with a length ceiling, and delete
    `.chrome-profile` only when the owner says the job is finished.
L68. **When the product is a conversational agent, read its question rules before writing requests.**
    The agent under demo always confirmed the target and asked for plan approval, whatever the request said. Requests
    written without knowing that went through two storyboard rounds. Read the agent's own instructions, list what it
    will ask, put the details that matter in the request, and plan the rest of the answers.
L69. **Run independent sessions side by side.**
    Five builds ran one after another for about 35 minutes; later two unrelated builds ran at once in separate nodes
    with no conflict. The storyboard marks which requests depend on which, and independent ones run in parallel, two
    or three at a time.
L70. **Check the sign-in right before a take that changes the product.**
    A product session expired three times in one job, once in the middle of a filmed import. Re-park the tab and
    confirm it is signed in immediately before any take whose action cannot be repeated freely.
L71. **A compacted builder sits idle.**
    With auto-compact off, the builder compacted on the owner's command and then waited at an empty prompt. The studio
    settings turn auto-compact on, and the supervisor checks for idle with work pending (SUPERVISING.md § Launch).
L72. **Render only at checkpoints.**
    While waiting on a second builder, the first rendered four interim versions nobody had asked to see, and the owner
    asked why. Render the rough cut, one version after a round of fixes, and the final; edit the timeline in between.
    Example (by 2026-10-19, was L31): stills at chosen seconds (`node build/render.js stills ...`) served every check.
L73. **Scan every text-heavy frame before the first rough cut.**
    Terminal replays showed the tool's header (version, plan, and folder path), a paragraph about a rejected login
    token, and a clipped line. The supervisor caught them in the rough cut, which cost a render. A per-frame text scan
    for banned strings, error wording, and clipping, run while filming, caught the rest before review.

## Sharing with new users (October 2026, an independent review of the October jobs)

L75. **A marker the supervisor never sees helps nobody.**
    `rec.js` printed LOGIN NEEDED in the builder window only, so the owner was not told. `rec.js`, `park.js`, and
    `shot()` now append their own lines, and the builder writes every other marker with `lib/status.py`.
L76. Folded into L120.
L77. **Run the claim check before the storyboard is shown, not after.**
    One storyboard was approved less than two minutes after STORYBOARD READY, while the status line still said the
    claim check was "landing now"; another job fixed eight unsupported claims between v1 and v2. The builder now runs
    the claim checker on the draft and puts its result in STORYBOARD_READY.md.
L78. **Show the picture at the storyboard.**
    The first time anyone saw a frame was the rough cut, where the owner found a tool header with a folder path, a
    token paragraph, a clipped line, and refresh clicks under narration. Each cost a render and a review round.
    2026-12-10: the owner chose a short storyboard hand-off without the contact sheet; the builder still looks at
    the key screens for banned content before any take.
L79. **Relay in plain words.**
    Status lines that reached the owner said "added a setSinkId pin" and "WATCHER ARMED". Markers and relays now say
    what happened, what the person must do, and how long it takes, without tool names.
L80. **The wrong folder fails quietly.**
    Two supervising sessions started one folder above the studio root, so the researcher ran as a general-purpose
    agent with its brief pasted in. Setup now refuses to pass outside the studio folder, and preflight checks for
    `.demo-studio` first.
L81. **Live actions cost the owner hours.**
    One job sent 9 call cues for 3 usable calls and waited about two hours on the phone side, an hour of it with the
    owner away; another spent about two hours on AI caller audio before the first usable call. For a person's first
    job, recommend no live actions, and present the AI caller as an advanced option that needs them for an hour or
    more.

## AI caller: read only if ChatGPT places the calls (references/AI_CALLER.md)

L63. AI_CALLER.md holds the two-cable table and the swapped-device check.
L64. AI_CALLER.md Setup step 3: ChatGPT runs in the regular Chrome, not the job's Chrome.
L65. Done by `caller.js watch`, which decides the call is live from the recorded audio (AI_CALLER.md).
L74. **Claude in Chrome sees only its own tab group, and a reload drops the audio patch.**
    A builder could not see the owner's open ChatGPT tab, opened its own in a new tab group, and found it signed out.
    Later a page reload left the call silent: the call reached the product, but nothing reached the cable. Open
    chatgpt.com in the builder's tab group and have the owner sign in there first, never reload a patched tab, and run
    `loopback` right before each dial.
L82. **The Mac's sound output goes on the cable too.**
    AI_CALLER.md said to leave the Mac's sound output alone and let the tab patch route ChatGPT's voice. In two jobs
    (a Contact Center outage agent and a bike-shop repair agent) the call side heard ChatGPT only once macOS sound
    output was set to BlackHole 16ch. Setup now sets it, and the after-job list sets it back.

## Feasibility first: a customer asks "can product A act on product B's decision?" (November 2026)

L83. **Break the customer's ask into links and mark each one before exploring screens.**
    The ask was "after the analytics product decides, can the operations platform remediate?" The useful map was the
    chain: decide, send, receive, approve, act, verify, report back. For each link, write verified (seen in the
    tenant), docs (official documentation only), or absent. In that job the receiving feature existed but had nothing
    configured (an empty webhooks list), and the deciding product's response module was not installed at all. Both
    facts surfaced after an hour of screen tours; a ten-minute pass over the chain would have found them first and set
    the demo's honest boundary.
L84. **Open the steps before trusting a workflow's name.**
    Demo catalogs contain validated, well-described "remediation" workflows whose steps are wait timers with no
    target: a storyboard, not enforcement. Another workflow's "quarantine" step only stored a variable. Before
    building a story on any automation, open two or three of its action steps and read the step type and target, and
    check its run history. Never film or narrate one as if it acts: say what its steps really do, or leave it out.
L85. **Search the product's marketplace for verified items before calling a capability undemonstrable.**
    The only real, documented example of the pattern the customer asked about was an uninstalled, vendor-verified item
    in the product's exchange. Its details page carried the request body, the outcomes, the release path, and the
    limits, which made it showable without installing anything in a read-only tenant.
L86. **Treat the product's AI assistant as a lead, not a source.**
    It listed matching catalog items and quoted the right documentation, but could not return the definitions it was
    asked about, and said so. Use its answer to pick what to open, then confirm in the editor or settings page. Its
    quoted documentation still needs the real page.
L87. Folded into L102.
L88. **While exploring, click the product's own links; never type a guessed or built address.**
    Guessed paths returned "page not found" twice where the menu path worked, and the owner stopped a constructed
    search URL. Clicking is also the path a presenter uses on camera. The browser extension may also refuse a linked
    domain until the owner allows that site in the extension; ask for it at the start, since spoken permission does
    not change the setting.

## Owner coaching (November 2026, the same cross-product job as L83 to L88)

L89. Folded into L90.
L90. **Find the workspace's earlier research, then re-verify it live.**
    The owner had to point at an existing research folder for the same product, and then asked for live exploration on
    top of it rather than reliance on it. Spend two minutes searching `jobs/*/research` for the product before
    exploring, use what you find as a map, and re-check every fact you build on. A map is a dated snapshot: in
    December 2026 a map three weeks old was stale on cards, the top bar, and which agents answered, and a story beat
    had to be reworked. When you propose a story from notes, tell the owner the date its card and menu names were
    checked (INTERVIEW.md question 5).
    Example (November 2026, was L89): asked whether a demo existed for a customer's question, the session searched
    local files first; the owner sent it to the signed-in product and the official docs.
L91. **Know the studio's own tools before proposing a format.**
    The session proposed a silent explainer, and the owner pointed out that the studio already makes AI narration and
    music through OpenRouter. Setup had just printed the OpenRouter key line, and the pipeline has voice, music, and
    click sounds. Read SKILL.md, PIPELINE.md, and the setup output before proposing any deliverable.
L92. **Cover what cannot be shown; do not shrink the video to fit.**
    The session proposed 25 seconds, then 90; the owner wanted the full 5 minutes, with motion graphics and on-screen
    text standing in for the parts the environment could not demonstrate. Keep the asked length and bridge each
    missing step with an abstract motion-graphics scene (now built as a stage, MOTION.md): no mock product screens, no
    logos, no timing claims, and a cut back to the real screen that backs it up. Example (cloud-control-pitch, 2026-12-09): a story trim took a 7-minute ask to 5 minutes.
    2026-12-10: the asked length is a target, not a floor. The owner chose "about that length": close to it, a little
    over or under by the builder's judgement, never far below. Storyboards for a 7:00 ask had come out at 8:45 and 9:18.
L93. **Read a shared reference for what it changes in the build.**
    A video about motion-graphics technique was judged unrelated because it was not about the product; the owner meant
    it as input on technique. Ask what a reference changes in technique, style, or process, not only whether its topic
    matches.
L94. **Opus where reasoning matters; a cheaper model or a script for mechanical work.**
    An evaluation subagent went to a cheaper model, and the owner moved it to Opus, then set the rule: Opus for
    subagents whose work needs reasoning, Sonnet or Haiku acceptable for mechanical work, and no expensive model calls
    for renders. Research, evaluation, storyboard, script, and claim work run on Opus. Renders and scans run as
    scripts; render checks, screenshot passes, and file sweeps may use Sonnet or Haiku. Name the model when you launch
    the subagent.
L95. **Assume a desktop presentation unless the owner says otherwise.**
    A render check spent effort at phone widths that the owner did not need. Assume a desktop presentation unless told
    otherwise, and skip phone-width checks.
L96. **Look before asking the owner for a link or an identifier.**
    The session asked for the product's address, then found it in the open tabs a minute later, and later asked for a
    launch link again. Check open tabs, other jobs' `job.json` `app_url`, and research notes first; ask only for what
    you cannot find. Signing in stays with the owner.
L97. **Write the resume prompt and a friction log in the first hour.**
    The owner had to ask for both: a prompt the next session can resume from, and an honest account of where the work
    was slow. Keep both in the job from the first checkpoint, so lessons come from notes, not recall.
L98. **No mirrored pairs in copy.**
    A walkthrough headline read "[Product A] decides. [Product B] carries it out.", and several talk-track lines used
    the same shape, although the copy rules already banned slogan stacks. The owner rejected the pattern as generic AI
    writing. Before showing narration or on-screen text, search it for two short parallel sentences with swapped
    subjects, "X, not Y" turns, and tidy closing lines, and rewrite each as one plain sentence that says what happens.
    2026-12-10: four replay storyboards each had 2 to 8 such lines although the builder had this rule and the claim
    checker ran. A writer does not see its own, so the `copy-reader` agent now reads the draft at the storyboard; on
    those four storyboards it listed 22 of the 23 lines counted by hand.

## Building against a deadline (November 2026, the same cross-product job, builder phase)

L99. **Under a sign-in deadline, record look-only screens before approval.**
    The owner had about 1 hour 50 minutes left on the demo sign-in. The builder explored for 40 minutes, wrote the
    storyboard, and recorded every live screen as a provisional take while waiting for approval; the approved
    storyboard matched, the takes became finals, and the final video was done as the window closed. Only look-only
    takes qualify: no state change before approval.
L100. **Saved assistant threads can disappear before the take.**
    A thread used in planning earlier the same day was gone when the builder explored. Rehearse the questions off
    camera and type them on camera; treat a saved thread as a bonus, and check it still opens intact before building a
    shot on it.

## Learning the platform for the person who asked (November 2026, owner direction after the same job)

L101. **Learn the platform yourself and write down what you learn.**
    The person asking for a demo often cannot show you the product: they may be selling it, not operating it. In the
    cross-product job the session had to find every click path, what each screen held, and which features were real or
    staged, without a guide. Explore the signed-in product until you can drive it unaided, and record it as you go in
    a platform map (surfaces, click paths, what is real, what is staged or empty, what changes state, what failed)
    that the next job on the same product can start from.
L102. **Send research out to subagents from the start.**
    Exploration and documentation research ran faster when separate agents took separate areas in parallel with one
    shared brief, and slower when one session did everything in sequence. Split exploration by product area and
    documentation by question, give each agent the same brief and its own area (the explorer limit is in L12).
    Example (November 2026, was L87): two research agents with narrow briefs, launched as soon as the chain in L83
    showed which links needed documentation, returned the deciding facts in about three minutes.
L103. **Notes help only if the next session can find them at launch.**
    Lessons, platform maps, and research written in one job sat in folders no new session would look in. Every place
    knowledge is kept needs a pointer in the studio CLAUDE.md, which every session reads at launch, and a helper that
    finds prior notes for a product, so the first step of a new job is reading what earlier jobs learned.

## Concept before mechanics (November 2026, Splunk and Cloud Control motion redo)

L104. **Find the picture of the outcome before designing any motion.**
    The first redo of this job's motion segments followed every motion rule (a camera on a world, one request that
    changed shape, drawn connectors, easing by role, sampled colours) and still read as grey boxes, lines, and a
    sliding pill. The owner's verdict was "That was it?" The rules said how things should move, never what the viewer
    should see happen. The better plan started from the story's verb (what changes in the world when the product acts)
    and asked what that would look like if you could watch it happen. Before any shot list, name the one change the
    segment exists to show and draw it as a physical event a stranger would recognise with the words covered; build
    that moment first (MOTION.md, Think 1 and 2).
L105. **A clean checklist is a floor, not the finish.**
    The same draft stopped at 47 of its 150 minutes because no P0 was open. Passing the rules proved it was not
    broken, not that it was good. Before stopping, look at the middle frames and ask whether anyone would remember
    them; spend the time left on the signature moment.
L106. Moved to RELEASING.md step 1 (a rule for whoever edits the studio: outside research goes into its files).
L107. Moved to RELEASING.md step 1 (a rule for whoever edits the studio: the blind test).

## Read and relate (November 2026, a Contact Center AI agent redo with motion segments)

L108. **Every drawn object must be recognisable without a label and stand for something real in the demo.**
    A queue of waiting calls was drawn as four thin side-view chairs; at their size on screen they read as the letter
    "h". A blind reader said the chairs could also be letter-like shapes, and the builder filed that as polish and
    rendered two cuts with them. The owner asked what the odd shapes were and why they were there: motion graphics
    exist to make the demo clearer, so every element must make sense to a viewer and belong to this demo. The caller's
    phone in another segment was too faint to see until it changed colour. For each object, write a prop line in the
    concept card (the real thing it stands for, the public-sign convention it follows, its smallest size on screen),
    crop it at that size for an Object reading, and treat a misread as a failed drawing (MOTION.md, read and relate,
    firm).

## Know the whole platform first (December 2026, a Cloud Control pitch demo)

L109. **Look once at every area before choosing the story, then go deeper by your own judgement.**
    The builder explored only the surfaces the owner's proposed story named and posted a storyboard; the owner
    scratched it: "How can you ever build a demo without knowing what a platform shows?" The census that followed had
    no depth limit and ran past four hours with 25 explorer reports; the owner: "we can't boil the ocean."
    2026-12-10: the row-by-row census, its script, and the owner stop before the storyboard are gone. The owner: "The
    demo doesn't have to show every surface but if it's not learned how can it be decided if it's needed to be shown?"
    and "I want the model to act like a human SE here and use discretion and judgement ultimately"
    (BUILDER_PROMPT_TEMPLATE.md § Understand before you film, step 1).
    2026-12-26: dated notes count as having looked, so a known product need not be toured again; how much to
    look at is the builder's judgement.
L110. **A limit is the owner's only if the owner said it.**
    A prompt's Allowed line listed limits the owner never set, and AI Canvas was left out of the story; the owner:
    "Everything is on the table that the demo environment allows." Write permissions in the owner's words and ask
    about anything inferred (INTERVIEW.md question 7).
L111. **Use the docs as well as the menus to know where to look.**
    The docs named controls no menu shows (an "AI Insights" filter, a per-asset "Issues" tab, the assistant's @ agent
    picker), and an explorer called one absent without opening the filter the docs name. Look where the docs put each
    documented feature.
L112. **Audience and status are asked every time, never defaulted.**
    The interview offered "Internal draft (default)", and the builder listed "audience: pitch-contest judges, SE
    leadership and peers" and "internal draft" as defaults for the owner to confirm. The owner: "There should never be
    default audiences or status, those should be asked every time." Ask both in the interview (INTERVIEW.md questions
    3 and 10) and write the owner's own answer into the prompt.

## Look without touching (December 2026, the same Cloud Control pitch)

L113. **A write block is not a neutral observer.**
    Opening an Actions list started an analysis, and a block armed before load broke sign-in twice. The studio's write
    block and the explorer's list of what never to open were removed on 2026-12-11 (owner decision): the block stopped
    Cloud Control's cross-launch to Splunk (its sign-in hand-off sends POSTs), a block by request type cannot tell
    opening a product from a change, and it was on in practice because the builder prompt and PIPELINE.md told every
    builder to set it. The owner: "There's nothing to guard against." Nothing in these demos needs guarding.
L114. **Click by role and exact name.**
    Loose selectors hit a product tag and a prompt chip that sent a question to a shared thread. `safeClick` carries
    it (PIPELINE.md § Browser commands). The job.json list of blocked clicks was removed on 2026-12-11 (owner
    decision): "Do not block clicks either, nothing is risky in these demos."
L115. **Never print an address as it is.**
    A cross-launch address carried a sign-in token after `#cl_token=`, and `tab.js` printed it on every call.
    `C.safeUrl` in `capture/cdp.js` prints addresses without it.
L116. **Judge what the viewer sees from the whole picture.**
    Three "scrolled" screenshots were identical, and page text held a collapsed panel's thread titles. `shot()` warns
    about identical screenshots, and `dtext({ visibleOnly: true })` keeps only visible text.
L117. **Let the machine write the time.**
    Hand-typed state-log times were wrong (20:05 logged as "~20:55"). `lib/logchange.py` writes the real clock time.
L118. Folded into L90.
L119. **Ask which products and tools the demo may show or name.**
    The scope moved three times after launch (security content, IQ, ServiceNow, third-party tools). Ask it in the
    interview (INTERVIEW.md question 6).
L120. **Only the owner's quoted words are instructions.**
    A supervisor note said "Drop Cisco IQ (and ServiceNow)"; the owner had never named ServiceNow. A general remark
    ("most home pages don't show everything") was taken as an order and cost about 75 minutes of explorer time.
    Storyboard answers typed in the builder's chat left it unclear whether recording could start. Owner decisions now
    live in `research/OWNER_DECISIONS.md`, quoted with the time; anything else is confirmed first
    (BUILDER_PROMPT_TEMPLATE.md § Orchestrator notes channel).
    Example (by 2026-10-19, was L36): a NodeTerm `send` waits until the builder is idle, so the supervisor writes the
    note and then `write`s a one-line nudge (SUPERVISING.md § Reaching the builder).
    Example (October 2026, was L76): the owner asked "who approves the storyboard? me?"; the supervisor now says
    plainly that the person approves and that the supervisor's window is the usual place to answer.
L121. **Recheck what looks off; the environment changes.**
    Counts, health scores, and agent answers changed or contradicted a page within minutes, and explorers moved on.
    Recheck such readings live twice with times and close each in `research/ANOMALIES.md` before the storyboard builds
    on either side (demo-explorer.md).
L122. **One hung tab froze every agent.**
    Playwright's connect attaches to every tab, so one dead or frozen tab stalled every agent, four times in one
    session. `capture/cdp.js` checks each tab on its own, and `capture/tabs.js` wakes or closes a failing one.
L123. **The storyboard shrank to what was seen today.**
    A note to re-check one screen became a rule to use only today's screens, a limit nobody gave.
    2026-12-10: the "Not used" table, its three kinds of reason, and `lib/storyboard_check.py` are gone; the rule that
    stays is one line in BUILDER_PROMPT_TEMPLATE.md § From exploration to storyboard, step 4.

## The edit and late changes (December 2026, the same pitch demo, after the rough cut)

L124. **Ask about each chapter, and about the opening, before anything is recorded.**
    A chapter was recorded, edited, and rendered, then cut at the rough cut, and the opening was built last because an
    answer about motion between screens was taken to cover it. Example (cloud-control-pitch, 2026-12-08): "no motion
    graphics" meant the gaps, not the intro.
    2026-12-10: the question per chapter is gone. The owner chose a short storyboard hand-off; the builder asks only
    what it cannot settle itself. The interview still asks about the opening.
L125. **Probe an AI step that varies before filming it, and never overwrite a good take.**
    Example (cloud-control-pitch, 2026-12-08): an AI search gave 2 results, then 0 twice, and a retake deleted the
    only good take. `capture/probe.js` prints GO or NO-GO, and `rec.js` keeps an earlier take as `<take>.1`.
L126. Folded into L58.
L127. **A motion segment added late gets its own builder.**
    Example (cloud-control-pitch, 2026-12-08): a second session built the opening in its own files while the main
    builder cut; its handoff file of exact lines took about 20 minutes to paste in and needed no fixes
    (SECOND_BUILDER.md).
L128. Folded into L43.

## Narration that sounds like a sales SE (December 2026, the same pitch demo, three rewrites)

L129. **Sales voice, not legal, spoken to "you".**
    The fact check passed "X describes..." as an attributed paraphrase, so attribution, hedges, and a pricing
    reservation reached the speech. Example (cloud-control-pitch, 2026-12-09): the owner, "Quit being a lawyer." and
    "all things said should be said as the SE. They are one "delivering" the demo." Sources stay in the claim table,
    never in the sentence. In the same script the SE greeted the customer, then talked about them in the third person.
L130. Folded into L129.
L131. Folded into L1.
L132. Folded into L92.
L133. **Fit the words to the footage before voicing.**
    Example (cloud-control-pitch, 2026-12-09): about 60 s of speech on a take of 56.6 s, read as 47.2 s from its last
    frame instead of its end mark.
L134. **Hear the whole script once before voicing.**
    Example (cloud-control-pitch, 2026-12-09): no review judged how the script sounds as a whole, and the owner had it
    rewritten three times.
L135. **A subsession is a separate visible session.**
    Work handed to a "subsession" or "session" goes to a NodeTerm canvas session with the exact model id, never an
    in-process subagent (SUPERVISING.md § Launch). Asked for in the cloud-control-pitch studio pass, 2026-12-09.
L136. **No footers, lower thirds, or fine print on the picture.**
    The template put a frame footer, a lower third, card fine print, an "Illustrative" line on every motion scene,
    "Sped up" chips, and a player-page line on screen. The owner had them all removed: "They are OBVIOUS"
    (cloud-control-pitch studio pass, 2026-12-09).
L137. **Sales voice, owner's answers.**
    Example (the hardcoded-rules review after cloud-control-pitch, 2026-12-09), the owner's answers to the advisor:
    numbers, "Screen + vendor figures"; experience lines, "General lines yes, stories no"; still pictures, "Remove
    that concept as a defect entirely. a 5-10 second pause is fine if there is relevant talking."; the runtime
    ceiling, "Ask me each job"; word count, "There should be no guidance for word count as an overall rule because
    every video could be a different length", so the speaking rate comes from the job's own voice.
    2026-12-10: the ceiling question is gone; the owner chose "about that length" (L92).
L138. **Spend Claude use where it shows in the video.**
    Measured on 2026-12-26 at list price: four product demos cost about $36 to $400 each. In two recent ones review
    was over a third of that and learning the product about a fifth; in the largest, learning was over half. The owner: "come up with a
    framework to make amazing but token efficient videos. There is obviously a balance." So a job starts from what the notes hold,
    round 2 reviews only what changed, and each job has a target. What makes the video right is never what gets cut.
    The first version matched product names in code and fixed the number of explorers per level. A test asked for "our
    security products" and the code found nothing. The owner: "leave both to the model". Code lists and counts; the model chooses.
