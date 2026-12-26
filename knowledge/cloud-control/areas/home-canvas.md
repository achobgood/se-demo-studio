# Cisco Cloud Control: Home, AI Canvas

- **Last verified:** 2026-12-08. Each fact keeps its own date.
- **Level:** Filmed 2026-12-08: new board > ask about a switch and its access point > Submit the organization it suggests > the answer card
- What every job needs is in `../PLATFORM_MAP.md`; signing in again, the top bar, and menus are in `navigation.md`. Name tags (rc1, rc2, rehearsal, take), A-numbers, and
  S-numbers are explained in `history.md`.

## What lives where

- **Canvas** (Home > Canvas sub-tab, about 9 s): Pinned canvases and Recent tables (Title, Last modified, Created
  by, Participants, Actions); filter All canvases / My canvases / Shared with me; 198 boards at 21:35, all created by
  the shared demo address; 10 rows per page; "Integrations" link (not opened); "+ New"; grid and list toggles
  [verified 2026-12-06]. Row menu: Rename, Duplicate, Share, Pin or Unpin, Schedule a refresh. **No Delete** in the
  row menu or the board menu [verified 2026-12-06].
  **2026-12-07:** about 10 s to the list (`/home/canvas/boards`); 197 results at 12:49 with no Dec 6 board on pages 1
  to 6, then 199 at 13:37 with a new 11:05 board no logged session made (A50); no search field; "Created by" shows
  the shared login address and auto-names show the demo login's full name: **never film the Canvas list**
  [verified 2026-12-07]. "+ New" opened a board in about 8 s; inside a board the top bar loses its Assistant
  and Canvas buttons; four suggestion skeletons send on click. A Default answer worked (12:50:34, 32 s; the Meraki
  health card). **View activity:** "Activity timeline" with one entry (the shared login
  created the canvas); the card and question are not listed. **Load template:** "You don't have any saved templates
  yet." (a template is a saved set of prompts the assistant re-runs). **Generate summary fails:** "Generating
  report..." for about 55 s, then the toast **"Bad Gateway"**, no report (12:51:33, 13:00:13, 13:37:34) [verified
  2026-12-07].
  **2026-12-08 (Canvas re-check and takes, one question "What is the current health of the switch BLR-Access1 and
  the access point CW9178I-AP1?"):**
  - **From an action, the DTA error:** Collaborate in Canvas from the BLR-Access1 action, then that question on the
    action's board: no clarifying question, and after about 4 minutes the reply was "Deep Network Model could not
    complete its DTA call. Please retry.", saved in the shared action board's conversation. The same question on a
    new board worked (29 s, a card) [verified 2026-12-08]. Ask on a new board.
  - **A clarifying question asks for the Meraki organization:** on a new board the question raised a clarifying
    question for the Meraki organization with PseudoCo + Bangalore pre-selected; Submit kept that choice and the
    answer followed ("2 steps completed, 1 agents used, 29s"). In the chosen take the question appeared at 166 s and
    the card was on the board from about 208 s [verified 2026-12-08].
  - **No card on 1 of 3 runs:** of three new-board runs (the re-check and two takes), one gave a text answer in 28 s
    with no card; the other two added the card "Device Health: BLR-Access1 & CW9178I-AP1". Probe off camera and
    retake on a miss [verified 2026-12-08].
  - **Generate summary, Bad Gateway 4 of 4:** on the re-check board "Generating report..." for about 55 s, then the
    toast "Bad Gateway", no report: 4 failures in 4 tries across 2026-12-07 and 2026-12-08 [verified 2026-12-08].
  - **Boards are renamed by the product:** after the answer a new board's "HH:MM MM/DD <demo user's full name>"
    auto-name changed to a topic title: "Device Health Analysis", "Switch and Access Point Health Check", and "Device
    Health Analysis (1)" for a second board with a title already used [verified 2026-12-08].
  - Open a board: 12 to 15 s. Left conversation panel; right infinite board at 80% zoom; cards with a product or
    agent tag, minimize, expand, "...", "Last refreshed". Right-hand dock (labels show on hover): Auto layout, Stack
    cards, Add image, Add text annotation, Lock cards, Generate summary, View activity, Show minimap, Expand
    [verified 2026-12-06]. Board menu: Load template, Edit template, Save as template, Rename, Auto-rename,
    Duplicate, Pin canvas, Schedule a refresh, Clear canvas [verified 2026-12-06].
  - "+ New" opens an empty board in under 3 s with "Canvas created successfully", **auto-named "HH:MM MM/DD <demo
    user's full name>"** (rename before any take) [verified 2026-12-06].
  - Canvas plus menu (Default): Prompts, Knowledge bases, Agents, **Workflows**, Add image or file [verified
    2026-12-06]. **Changed:** no Workflows item on 2026-09-24.
  - Saved board "Network Health Overview (1)" (pinned, Nov 4): Meraki-only cards (Network Overall Health with
    Organization Health 93% "Good", 14 networks; Degraded Networks; Buenos Aires Access Policies; Top Clients by
    Bandwidth) and a careful conversation ("This is my inference, not something the data confirms.") about port 6
    on Buenos-Aires-MS130 blocked by an 802.1X policy with no RADIUS servers [verified 2026-12-06].
  - Saved Reasoning board (Dec 4, a 7-day alert review): "3 steps completed, 2 agents used, 1m 54s"; SD-WAN
    "rate-limited", Catalyst Center "no agent for it was available in this session", ThousandEyes data returned. Card
    "7-Day Site Alert History Review" tagged **DeepAgent** under "Deep Reasoning": KPI tiles, yellow "Partial
    review" banner, Recommended actions, Key evidence, **"Investigation limitations (3)"**, "Analysis status:
    Partial" [verified 2026-12-06]. **Changed:** no "Investigation limitations" section was seen on 2026-09-24.
  - A saved board from 2026-09-30 kept a ThousandEyes packet-loss card and an SD-WAN BFD card [verified 2026-10-02].
  - **Earlier Canvas readings:** Share, cards grouped by type with product tags, a conversation panel, and a
    toolbar with Auto layout, Add image, Add text annotation, Lock cards, Generate summary, View activity [verified
    2026-09-24]. The 2026-09-30 board's cards were each marked "Added to canvas", with an activity timeline [verified
    2026-10-02]. The canvas plus menu had no Workflows item in Default or Reasoning on 2026-09-24; the Workflows entry
    in the Assistant composer menu is a different control: re-check both live before a story depends on starting a
    workflow from a canvas [verified 2026-09-24].
