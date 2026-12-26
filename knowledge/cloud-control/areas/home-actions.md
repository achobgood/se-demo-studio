# Cisco Cloud Control: Home, Actions and notifications

- **Last verified:** 2026-12-08. Each fact keeps its own date.
- **Level:** Filmed 2026-12-08: Actions > type the search while the list loads > one interface action > Related alerts > the saved analysis
- What every job needs is in `../PLATFORM_MAP.md`; signing in again, the top bar, and menus are in `navigation.md`. Name tags (rc1, rc2, rehearsal, take), A-numbers, and
  S-numbers are explained in `history.md`.

## What lives where

- **Actions** (Home > Actions sub-tab, about 10 s with the selected action): tabs **Open** (132 at 21:43; 319 at
  about 19:45), **Resolved** (18,081 "Past 90 days" at 21:44, screenshot), **Dismissed** (3,153 at 21:44). The
  builder read Resolved 7,138 and Dismissed 65 at about 19:45 (no screenshot found); see
  `traps-and-evidence.md` [verified 2026-12-06]. **Clicking the Actions tab, any of the three tabs, a product filter, or a search
  auto-selects the first row** (see `state-and-timing.md`). **So does "Reset all"** (it clears the search): at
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
