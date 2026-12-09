# Cisco Cloud Control: Home area (Assistant, Canvas, Actions, notifications)

- **Last verified:** 2026-12-08. Home is the landing page (Assistant, with the Canvas and Actions sub-tabs) and the
  notifications bell. Moved out of `../PLATFORM_MAP.md` on 2026-12-09 with no fact changed. The main file keeps
  navigation, the other shell pages, every cross-page section (state changes, slow steps, traps), and the
  Assistant's agent probe results (its section Agent probe results). The main file's header explains the labels,
  the name tags (rc1, rc2, rehearsal, take), and the A-numbers and S-numbers. The rules for every fact are in
  `knowledge/README.md`.

## What lives where

- **Assistant** (`/home/assistant`): greeting with the demo user's first name and "There are N new actions that
  require review." with a **Review actions** button (it opens the newest action). N read 319 at 19:27, 115 at about
  20:40, then 132 steadily from 21:34 to 21:53 (lab adds and auto-resolves actions; A3 closed). Reload to
  a clean Assistant about 10 s (17 s once to a usable plus menu) [verified 2026-12-06]. **Changed:** the "top 3
  actions" cards are gone (present 2026-09-24).
  **2026-12-07:** the reduced-bar build shows "Here are your top 3 actions that require review." with three action
  cards (e.g. OSPF peering loss on Bangalore-Campus-Edge2; "Splunk Alert"; Leaf2 interface utilization) and footer
  "Assistant disclosures"; the other build shows "There are 152 new actions that require review." and "AI Assistant
  disclosures" [verified 2026-12-07]. The cards open actions (an unopened one starts an analysis): never click them.
- Left rail: "Expand Threads", "New thread" (pencil), "Canvas overview". Threads panel collapsed by default; its
  titles stay in the page text [verified 2026-12-06].
  **2026-12-07 evening:** the Threads panel was **open** in every Assistant frame (rc2); with it open the new-thread
  link reads **"Create new"**, with it collapsed the pencil button reads "New thread". Collapsing it persists
  between loads (rehearsal). Its titles include the demo login's full name and another user's login ID: collapse it
  before any take [verified 2026-12-07]. "Ask anything" no longer shows on Home (rehearsal, 2026-12-08 00:0x);
  the greeting with the demo login's first name read "Hey, <first name>." on 2026-12-08
  [verified 2026-12-08, take sheets].
- **Typing can scramble:** one question typed about 2 to 3 s after Create new came out rotated (the caret jumped);
  it was caught before Send. Wait about 3 s after Create new, then check the composer text before sending
  [verified 2026-12-07, rc2].
- Composer: contenteditable `div[aria-label="Message to AI Assistant"]`, placeholder "Ask anything, / for prompts,
  # for knowledge"; buttons "Prompts, knowledge, agents, and attachments" (plus), "Select response mode" (Default
  or Reasoning, "Answers right away" / "For complex queries"; the choice sticks for the next thread), "Start
  speech-to-text", "Send". Typing one character at a time with the selection collapsed to the end matched every
  prompt exactly [verified 2026-12-06].
- Plus menu: **Default** lists Prompts /, Knowledge bases #, Agents @, Workflows, Add image or file. **Reasoning**
  lists Prompts, Knowledge bases, Agents, **Skills**, Add image or file (no Workflows, matching S5) [verified
  2026-12-06]. Knowledge bases loaded (folders created by other users, some with personal-looking names); Skills
  opens "No skills yet / Add a Markdown (.md) skill file" [verified 2026-12-06]. Prompts, Agents, Workflows lists
  failed during the AI outage (see Agent probe results).
  **2026-12-07 (Default):** **Prompts** loads: categories Health & Availability, Performance, Incidents, Anomalies &
  Alerts, Topology, Security, Policy & Access, Discovery & Inventory, each with a product list and counts, 139
  prompts in all (full list: the cloud-control-pitch job's first AI session report); "/" in the composer opens the same list;
  no prompt names Splunk, the Inventory, or a cross-product question ("Splunk (2)" showed once at 10:23 and was gone
  after a reload, A49). **Knowledge bases**: about 47 folders, many named after people: never open on camera.
  **Agents** ("Cisco agents", checkboxes, "Show more"): Aidefense Assets, Aidefense Investigate, Aidefense Protect,
  Collaboration Control Hub, Deep Network Model, firewall, Hyperfabric, intersight, Network Platform,
  NexusDashboard, sdwan-routing, secure-access, Splunk, ThousandEyes, Workflows (15; no Inventory, Meraki or Catalyst
  Center agent by name). The **@ picker** lists the same. **Workflows** shows four skeleton rows for about 50 s, then
  "Could not load items. Try again." / Back (10:26:12, by 10:50:45, about 13:35:48) while every question answers
  [verified 2026-12-07]. Reasoning-mode menu not re-read.
  **The @ picker (rc2, 2026-12-07 22:43):** typing "@" opens "Cisco agents" (3 rows and "Show more", then 15). The
  rows are **checkboxes and the picker stays open** for more picks; Escape closes it and leaves one chip per agent
  under the composer ("Remove Network Platform Agent", "Remove ThousandEyes Agent"). Text typed after "@" does not
  filter the list: it goes into the composer and the picker closes. While the picker is open the composer shows grey
  ghost text (a suggested prompt): **never press Tab**. The chips stay in the composer after sending [verified
  2026-12-07; recorded the same way 2026-12-08]. The mode menu items read "Default / Answers right away" and
  "Reasoning / For complex queries" [verified 2026-12-07].
- Suggested prompt chips rotate per load and **send on click** (state change). Seen 2026-12-06: "How is the
  overall health of my Catalyst sites?", "List the 10 worst performing Catalyst SD-WAN sites in the last 24 hours",
  "Are any switches out of sync in my Nexus Dashboard environments?", "List all fabrics in my Hyperfabric
  organization.", "Are any Nexus Dashboard certificates expired or expiring soon?", "Which users and devices are
  connected to Secure Access?", "Assess UCS compute health and alarms in Intersight.", "Which users had Secure
  Access authentication failures in the past 24 hours?" [verified 2026-12-06].
- **Answer anatomy:** "Analyzing...", "Response started", one row per agent with logo, live status line ("Calling
  API getLicenseUsage") and a running time chip; then "Completed / N steps completed, N agents used, Ns", bullets,
  tables, "Download <tool>_<id>.json" links, thumbs, copy, a "Context N / Clear context" bar, and a "Create Canvas"
  button (state change). Some answers add generated cards [verified 2026-12-06].
- **Clarifying-question card** (new since 2026-09): yellow bar "This question expires in 1m 48s. The assistant will
  continue if no action is taken.", checkbox options, free-text box, Submit. Seen for Nexus Dashboard (six cluster
  names) and licensing (product list). Ignored, it continues after about 2 minutes with a default; it does not
  appear every time for the same prompt [verified 2026-12-06]. Name the product and site in the prompt to avoid it.
  **2026-12-08:** a Reasoning question that names no site ("Which of my Catalyst switches have critical security
  advisories?") raised a clarifying question in the recorded take; it went unanswered and expired, and the answer
  followed. With the card's wait, the take had about 2 minutes 20 seconds of waiting, which the edit speeds up and
  cuts [verified 2026-12-08]. On 2026-12-07 (10:28, 22:54) the same question answered in under 37
  s wall, so no card held it then [likely].
- The top-bar **Assistant** button opens an Assistant side panel on other pages (seen from Nexus Dashboard and
  Inventory in an explorer's log, 21:55 and 22:03); its questions create shared threads like Home's [verified
  2026-12-06, log only]. On `admin.webex.com` the same button opens Control Hub's own "Cisco AI Assistant" instead.
- **Earlier Assistant readings:** "top 3 actions" cards, a Default or Reasoning mode picker, and a Threads panel
  shared by all demo users; load 10 to 12 s [verified 2026-09-24]. The composer menu listed Prompts, Knowledge bases,
  Agents, Workflows, and Add image or file [verified 2026-10-02]. The first typing attempt in the contenteditable
  composer moved a trailing period to the start; collapsing the selection to the end before each character fixed
  it [verified 2026-09-24].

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

- **Actions** (Home > Actions sub-tab, about 10 s with the selected action): tabs **Open** (132 at 21:43; 319 at
  about 19:45), **Resolved** (18,081 "Past 90 days" at 21:44, screenshot), **Dismissed** (3,153 at 21:44). The
  builder read Resolved 7,138 and Dismissed 65 at about 19:45 (no screenshot found); see Evidence that is easy to
  overstate [verified 2026-12-06]. **Clicking the Actions tab, any of the three tabs, a product filter, or a search
  auto-selects the first row** (see Actions that change state). **So does "Reset all"** (it clears the search): at
  22:48:52 on 2026-12-07 it selected a brand-new action and started its first-open analysis [verified 2026-12-07,
  rc2]. Licensing's own "Reset all" clears only Licensing filters [verified 2026-12-07, rehearsal].
  - **Filters** ("Filter actions"): Sort by Severity or Time; Severity Critical to Informational; **Product:
    Catalyst Center, Intersight, Meraki, Nexus Dashboard, Nexus Hyperfabric, SD-WAN, Security, Splunk,
    ThousandEyes**; Assigned to: Assigned to me, Unassigned, then raw user IDs and "Show 3369 more..." [verified
    2026-12-06]. **Changed:** Catalyst Center and SD-WAN are new to the Product list (2026-09-24 had seven sources).
  - **Product = ThousandEyes, Open: 1 result**, "Splunk Alert" (a ThousandEyes HTTP Server test alert with that
    rule name, Low priority, 7:27 PM) [verified 2026-12-06].
  - Search matches title and summary text: "Mexico" returned 20, led by Bangalore-titled multi-product actions
    whose summaries mention a Mexico City AP ("32 devices across catalyst_center, sdwan, and meraki"; "41 devices
    across catalyst_center, SD-WAN, Meraki and security") [verified 2026-12-06].
  - **Action detail:** title, priority pill, time, Copy link, **Collaborate in Canvas**, Summary, "Related assets /
    View all in Inventory", "Related alerts" table (Product, Title, Description, Tenant, First logged, Last updated,
    Status; Tenant shows org numbers), the saved analysis, a composer with "Deep Network Model" and "Workflows"
    chips [verified 2026-12-06]. No Assign, Resolve, or Dismiss for this login (docs: only Environment Admins assign,
    S4; permissions govern resolve and dismiss, S7).
  - **Strong saved analysis:** "Repeated interface down events on BLR-Access1 affecting AP connectivity" (Catalyst
    Center, High; the lab rewrites its title and time, A12): 100 related Catalyst Center alerts
    (Fi1/0/1 down, AP disconnects); Catalyst Center CLI evidence (port up/up, 43,008 interface resets, 0 CRC, PoE
    15.4 W, access VLAN, portfast, bpduguard), an open Catalyst Center issue switch_port_flaps, an "Affected device /
    port" table, four numbered recommendations [verified 2026-12-06].
    **Regenerated since (A52):** on 2026-12-07 22:47 (rc2) the title read "Repeated Interface Down Events on
    BLR-Access1 Affecting Access Point Connectivity" (High, "Today, 10:41 PM"): port **down/down (notconnect)**,
    43,221 interface resets, 0 CRC, 1 input error, no PoE figure, open issues P1 infra_link_down and P3
    switch_port_flaps, peer CW9178I-AP1, **five** recommendations. On 2026-12-08 (take sheet) it read "Repeated
    Interface Down Events on BLR-Access1 Causing AP Disconnections" ("Today, 2:57 PM"): down/down (notconnect),
    42,668 interface resets, 1 input error, 0 CRC; "The repeated AP outage was driven by physical/link/PoE
    instability"; **four** numbered recommendations; related alerts all Catalyst Center 'Interface
    "FiveGigabitEthernet1/0/1"' rows, Status Resolved. The switch is a C9300-48UN, not the C3850 pair in Inventory's
    lifecycle card. The conversation ends with two failed follow-up turns that no logged session made ("Something
    went wrong"): never scroll to the end on camera [verified 2026-12-07 and 2026-12-08]. Read it right before a
    take and narrate only that reading.
  - **Meraki briefing:** "Meraki assurance incident in Forde" (Low, 7:42 PM) shows a "Briefing" tagged meraki_rca:
    "Trunk port VLAN allow list on Forde-C9350 excludes VLAN 14 used by the wireless SSID on Forde-CW9172-2", with
    Impact and one recommended action "Update the VLAN settings" [verified 2026-12-06, screenshot].
  - **Weak saved analysis:** "Repeated Access Point Connectivity and Interface Down Issues on BLR-Access1 Switch"
    (Critical, Dec 3, Catalyst Center + SD-WAN + Meraki) holds only a Workflows Agent (Beta) analysis that "read only
    the first part of the record" and "didn't query any product tools" [verified 2026-12-06].
  - **Auto-resolved Meraki alert:** Resolved > "Unreachable device" (Meraki, High): related alert C9200-Access-1
    first logged 8:49 PM, resolved 8:55 PM, "This action was resolved on Sunday, 12/6" [verified 2026-12-06,
    screenshot]. Matches the docs line "Open and resolved Meraki alerts are now synchronized in Actions." [docs S7].
  - **Failed saved analyses:** "Splunk Alert" and "Application performance degradation detected by ThousandEyes"
    (Meraki, Buenos-Aires-Edge MX75, Dec 2; search returns two rows with that title) show only "Something went
    wrong" with no Retry. At 19:58 the first read "Deep Network Model could not complete its DTA call. Please retry."
    (A13, cause unknown) [verified 2026-12-06].
  - Dismissed > "Hyperfabric - <device MAC>" (Critical, 9:40 PM) holds an analysis "Priority 1: BGP Peer Not
    Established (rtp-hf-spine1)" [verified 2026-12-06].
  - The Open list is mostly Nexus Dashboard (Leaf2 buffer drops, GPU utilization on SNG-AI1-Leaf1), Catalyst
    Center (BLR-Access1), and Meraki (Forde) items, many created minutes earlier [verified 2026-12-06].
  - **2026-12-07:** Open 156 at 12:53. The tab auto-selected "Meraki assurance incident in Forde" (12:53) and the
    BLR-Access1 "Repeated Interface Down Events" action (13:02, its time moved 12:42 to 12:58 PM, A12); at 13:39 a
    search typed while the list was still a skeleton selected only the searched action. **Follow-ups fail:** in
    "Repeated Access Point Connectivity and Interface Down Issues on BLR-Access1 Switch" (Critical, December 3, 12:48
    AM; a census explorer's 2026-12-06 follow-up is not saved in it), sends with the preselected chips Deep Network Model and
    Workflows ended "Deep Network Model could not complete its DTA call. Please retry." / "Error / Internal Server
    Error" at about 36 s (12:54:44, 13:03:19); saved turns then read "Something went wrong". With "Remove Deep Network
    Model Agent" clicked (13:39:55) it answered in about 18 s with no completion line and declined: "I can't check
    that. BLR-Access1 looks like a Catalyst-type switch, not a Meraki device, and the tools I have here only cover
    Meraki and Security-Sdwan." The chip returns when the conversation reopens. An action conversation also appears
    in Home Threads under an AI-written title [verified 2026-12-07].
  - **2026-12-07 evening (rc1, rc2):** three brand-new Nexus Dashboard actions led Home's top-3 cards at 22:27, so
    new unopened actions arrive constantly and the Actions tab click is riskier than before. Open 116, then 117 at
    22:48. **No open action carries ThousandEyes evidence for Mexico City:** search "MEXICO-UPLINK" returned "No
    matches found"; Product = ThousandEyes returned only "Splunk Alert" (saved "Something went wrong"); two
    Meraki-sourced "Application performance degradation detected by ThousandEyes" rows (Dec 2) were not opened. The
    action auto-selected by Reset all, "Unreachable device" (Meraki, C9200-Access-1, Mexico City switch, 10:48 PM),
    failed its first-open analysis with "Deep Network Model could not complete its DTA call. Please retry." /
    "Internal Server Error" by 22:49:29, with **no request blocking in that tab**, which weakens the A13 blocking
    hypothesis; the failure is saved in the shared action [verified 2026-12-07].
  - **Safe way in (used for the 2026-12-08 take):** click the Actions tab and type the search (for example
    "BLR-Access1") at once, while the list is still loading, so only the searched action is selected (the 13:39
    method); to change a search, type over it, never Reset all [verified 2026-12-07 and 2026-12-08]. Never click the
    Home top-3 action cards.
  - **Earlier Actions readings:** Source filter values Intersight, Meraki, Nexus Dashboard, Nexus Hyperfabric,
    Security, Splunk, ThousandEyes; the Open list was mostly single-product ThousandEyes and Nexus Dashboard items,
    and multi-product actions surfaced through search or filters; the action detail had Copy link and Collaborate in
    Canvas, no Assign, Resolve, or Dismiss [verified 2026-09-24].

- **Notifications** (bell, top right; no aria-label): panel in about 4.5 s, "114,229 total", "Today ... 102", "77
  unread"; entries from Assistant (activity completed with errors), Nexus Hyperfabric (BGP peer, VLAN traffic
  assertion), Meraki (Forde VLAN allow list; Mexico City access-policy port), ThousandEyes, Nexus Dashboard, Catalyst
  Center, Splunk. One Meraki entry shows a raw Markdown link to a dashboard address. Opening the panel clears the red
  dot for the shared login [verified 2026-12-06].
