# Cisco Cloud Control: traps, redaction list, and evidence that is easy to overstate, across pages

- **Last verified:** 2026-12-08. Each fact keeps its own date.
- **Level:** Reference
- What every job needs is in `../PLATFORM_MAP.md`; signing in again, the top bar, and menus are in `navigation.md`. Name tags (rc1, rc2, rehearsal, take), A-numbers, and
  S-numbers are explained in `history.md`.

## Traps

- **Chrome-wide hang:** clicking a device name in Catalyst Center Provision > Inventory hung that tab; then 9 of 12
  tabs stopped answering DevTools, one renderer shared by several sites ran at 100 to 345% CPU, and every Playwright
  attach timed out (it attaches to every tab). Closing the hung tab killed the renderer and the tabs in it [verified
  2026-12-06]. Open Catalyst Center devices from Assurance, not Inventory; keep few tabs open; close finished explorer
  tabs. The Meraki network selector hung the shared Chrome on 2026-09-24; reach networks from Organization > Overview
  instead. Catalyst Center Provision > Inventory hung its tab again at 23:02 with no click, and a tab left there
  blocked an explorer at 23:03: avoid that page entirely. A second hang at about 22:26 came from one dead Cloud
  Control Assistant tab (no hot renderer); closing it at 22:31 cleared it. Both hangs began while a tab sat on
  Hyperfabric lon-hf Assertions (pattern, not proven) [verified 2026-12-06].
  **2026-12-07:** from 10:29 every tagged-tab call hung while two untagged `cloud.cisco.com/login` tabs timed out on
  every DevTools ping (10:31 to 10:37) and the explorer's own tab still answered; likely the attach waits on dead
  pages (hypothesis). At 12:34 the job Chrome was not running at all (cause unknown); it was restarted by hand. Sessions
  at 12:37 and 13:34 had no hang with one page tab open [verified 2026-12-07].
- **One dead tab blocks everyone:** at 23:31 an explorer's Meraki tab stopped answering (Organization > Summary);
  until it was closed at 23:34, three other explorers' helper calls hung, because Playwright and the job's tab helper
  touch every open tab. Close any dead tab before the next browser step [verified 2026-12-06].
- **Sign-in popup from Help:** Help > TAC Support > Open Support Case opens a popup tab on `id.cisco.com` (a Cisco
  sign-in host), then a "popup blocker" modal on Cloud Control. Never on camera; never type into it [verified
  2026-12-06].
- **Pages full of real people:** Admin Console Users, Audit Log, Token Usage top-10; Workflows Owner columns and
  some workflow names. Avoid these pages [verified 2026-12-06]. Product pages of this kind are in the `areas/` files.
- **Shared search history:** Inventory's Recent searches list shows other users' queries when the box has focus
  [verified 2026-12-06].
- **Invisible filters and pagers:** Workflows Run Monitoring keeps a "View runs" filter with nothing on screen ("No
  runs found." until Reset all; A23); typing a Workflows search on page 8 leaves the pager there ("No data" under "7
  matching results") [verified 2026-12-06].
- **AI access-check outage** (A21): plan AI beats with a fallback, and probe minutes before the take.
- **Licensing on screen:** the Licensing page and its record detail read as licensing or entitlement claims if
  filmed by accident [verified 2026-12-06]. Meraki, Security, and Catalyst Center have their own licensing frames
  (see their `areas/` files).
- **Auto-selecting Actions** (`state-and-timing.md`), **including "Reset all"** in Actions: it cleared a search
  and started a failed first-open analysis on a new action at 22:48 on 2026-12-07 [verified 2026-12-07, rc2].
- **Topology preview re-expands** on every Inventory drawer open; collapse it each time [verified 2026-12-07].
- **Sign-ins expire:** Cloud Control overnight, ThousandEyes twice on 2026-12-08 while Cloud Control stayed signed in
  [verified 2026-12-08].
- **Nondeterministic AI:** the same Inventory AI search returned 2 results and then 0 on retakes; the same Assistant
  question came back incomplete, without the ThousandEyes alert, or with a clarifying question on different runs
  [verified 2026-12-08].
- **Topology inside products:** Hyperfabric Summary "Topology" panel, Catalyst Center Tools > Topology and the
  Inventory topology view icon, Cloud Control drawers' Topology preview and "View in Topology". The cloud-control-pitch job kept
  all of them off camera [verified 2026-12-06].
- **Action titles rewrite themselves** (A12); the canvas made from one carried an older title [verified 2026-12-06].
- Workflow names overstate; read step types and run history before building on any "remediation" (L84) [verified
  2026-11-16].
- Dates disagree across surfaces; do not join different dates into one cause [verified 2026-09-24, 2026-10-02].
- Canvas banner "There is an issue connecting to this canvas..." was common on 2026-09-24; on 2026-12-06 it sat in
  hidden markup on every board without showing [verified]. A visible control is not proof it works.
- On another owner's canvas, Lock cards is replaced by "Only the board owner can lock or unlock cards." [verified
  2026-09-24]. Do not edit other users' canvases.
- Names to keep distinct: Cisco Cloud Control is not Security Cloud Control; "Security Cloud Control" also appears as
  an Inventory source name [verified 2026-12-06; docs S1].
- **Redaction list.** Demo user's first and full name (Assistant greeting, avatar letter, Canvas auto-names, bell
  entries, Control Hub and Splunk greetings, ThousandEyes header), the shared login address (Canvas Created by),
  the profile menu (name, email, environment ID: never on camera), the Threads panel, org numbers (Source Tenant
  rows, Related alerts Tenant column, Licensing header, Meraki footers, alert IDs), Meraki network IDs and license
  keys, client names and MACs and IPs on Meraki Clients pages, the Meraki Change Log admin column, Intersight
  "Claimed By" emails and account IDs, real-looking street addresses (Intersight drawer and General tab,
  Hyperfabric Summary), serials, the Security Conversations list (real employee addresses), Knowledge base folder
  names, Actions "Assigned to" IDs, the ThousandEyes test picker, Control Hub worst-users table, Catalyst Center
  user menu and hostname, Agent Observability raw prompts [verified 2026-12-06 and earlier].
- **Lab data moves:** scheduled workflows reboot APs and cycle a switch every two hours, and an action dated "today"
  changed between takes; a historical action with fixed related alerts was steadier [verified 2026-09-24].
- **Dates disagree, earlier examples:** an action from September 20 sat beside live answers dated September 24; a
  saved canvas narrative listed BFD event times four hours apart from the times on its own card [verified 2026-09-24,
  2026-10-02].
- **Canvas banner, earlier:** "There is an issue connecting to this canvas. Some features are temporarily disabled
  while the connection is down." was common on 2026-09-24 and 2026-10-02; reload once [verified].
- **Theme emulation:** a light-theme emulation mixed light and dark pages and one take was discarded [verified
  2026-11-16].
- **Debug port hangs, earlier:** the shared Chrome's debug port hung twice during exploration on 2026-09-24, after
  the Meraki network selector and under several browser-driving agents (L12). After the 2026-12-06 hangs,
  `cdp.js` checks tabs first (L122).
- **Look-alike target names:** Workflows Targets include HTTP targets named "Secure Cloud Control" and "scc"; do not
  narrate them as Cloud Control [verified 2026-11-16].
- **Redaction, earlier finds:** Owner columns in Workflows Rules, Targets, and Workspace (employee email addresses),
  workflow and target names that include a person's name, the Exchange install panel's target, and one Reasoning
  output that named real people as script authors [verified 2026-09-24, 2026-11-16]. Change the Theme in the profile
  menu before takes, never on camera.

## Evidence that is easy to overstate

Planning notes for storyboards and claim checks. Do not copy these "X is not Y" lines into narration (L98).
- Late readings (23:11 to 23:35): Identity "Never Logged In" 853 vs 856 (A37); inactive 383 vs 1,243 (A38); AD
  "Success" with 0 records (A39); ISE endpoints from Aug 13 beside a live agent (A40); the Inventory offline card
  829 vs its list 827 (A43).
- Counts that look like one number and are not: Inventory table 1,320 vs donut 1,515 (A1, closed: devices vs
  devices plus components); advisories card "105 assets" vs severities 42+87+16 = 145 (A2, closed: assets counted
  once per severity, 24 with both critical and high); Data Fabric 42 devices (connected Meraki organizations only)
  vs Inventory; Data Fabric "Connected products 2" vs 7 integrations (A25); "42 critical" on the card vs 44 in AI
  search and in the Assistant; Catalyst Center 82 in the donut vs 15 in the Source filter (likely components)
  [verified 2026-12-06].
- Actions Resolved 7,138 and Dismissed 65 (builder, about 19:45, no screenshot) vs 18,081 and 3,153 (21:44,
  screenshot). Not in the anomaly log; treat both as snapshots and re-read on the take.
- The offline card's 829 assets are 816 ThousandEyes agents [verified 2026-12-06].
- "Non-compliant" exists only as an Intersight Health value without a reason, Nexus conformance fields, and the
  Firewall Agent's licensing answer; Inventory has no compliance field [verified 2026-12-06].
- The 85 licensed Aironet APs do not appear in Inventory: Licensing and Inventory do not join on those APs.
- A Meraki RCA "Root cause" and a Cloud Control analysis are generated findings; S4 calls them "a possible cause".
  The 2026-12-08 BLR-Access1 analysis says the outage "was driven by physical/link/PoE instability"; narrate it as a
  possible cause.
- An Assistant answer's completion line ("42s", "11s") is not the wait the viewer sat through (48 s wall; about 2
  min 20 s with an expired clarifying question). A sped-up chip that names a duration next to a different on-screen
  number shows two durations at once [verified 2026-12-07 and 2026-12-08].
- The two-agent answer's Meraki half is a 12-hour org-wide alert summary, not live device status: Meraki's own
  landing showed everything online at the same time (rc2, 22:41). Never cut from it to the Meraki landing
  [verified 2026-12-07].
- An Assistant health score and Meraki's page agree only over the same window (A7; rc2: 90 over 2 hours vs 87 over
  a day) [verified 2026-12-07].
- Connected is not the same as recently collected; device online is not clients having service; a healthy
  controller cluster is not a healthy managed fabric; a healthy server is not accepted HCL [verified 2026-10-01,
  reconfirmed by tonight's readings].
- A missing network metric is not zero loss; a within-threshold evaluator with zero observations is not a pass
  [verified 2026-10-01].
- A catalog listing, "Validated", or "Added" badge is not a configured integration [verified 2026-11-16].
- Contested, keep out of narration: whether one connected product is enough to start.
- Leave out, or keep on screen with its label: the Workflows agent (beta), Agent Studio, Marketplace ("Demo only"),
  Cloud Control Studio third-party connections, autonomous agents (both September 2026), Security Agent Workforce (BETA), Hyperfabric Multi-Site, non-US regions ("Generally Available in the United States
  only", S1), anything tagged Controlled Availability (Catalyst Center 3.3.1, S1).
- A generated root-cause label is not verified causality.
- A Studio-reported build result (for example "61 passing tests") is the product's claim, not a check we ran.
- On the contested point, say "start with the Cisco products you already run" and "every product you connect adds
  context". Also leave out, or keep on screen with its label: Cloud Control Studio third-party connections and
  autonomous agents.
