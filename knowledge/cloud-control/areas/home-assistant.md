# Cisco Cloud Control: Home, the Assistant

- **Last verified:** 2026-12-08. Each fact keeps its own date.
- **Level:** Filmed 2026-12-08: two agents asked about Mexico City; a Reasoning mode question on switch upgrades
- What every job needs is in `../PLATFORM_MAP.md`; signing in again, the top bar, and menus are in `navigation.md`. Name tags (rc1, rc2, rehearsal, take), A-numbers, and
  S-numbers are explained in `history.md`.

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
  failed during the AI outage (see `agents.md`).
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
