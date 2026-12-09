# Cisco Cloud Control: platform map

- **Last verified:** 2026-12-08 (recorded takes, 14:28 to 15:21 EST). Before that: 2026-12-07 evening re-checks
  (22:26 to 22:57) and look-only rehearsals (23:38 to 00:22 into Dec 8); AI surfaces 2026-12-07 (10:18 to 13:44);
  census 2026-12-06 (about 19:27 to 23:35 EST). Each fact carries its own date; older dates are older observations
  kept because nothing later contradicted them.
- **Environment:** dCloud instant demo "AgenticOps with Cisco Cloud Control", organization PseudoCo (fictional
  data), at `cloud.cisco.com`. Shared with other demo users; the lab regenerates data, injects faults on a schedule,
  and auto-resolves actions, so every count below is a snapshot.
- **Identity and role:** the shared dCloud demo login (`sec_ops_user_NN` pattern). Read-only for configuration in
  Cloud Control and in the cross-launched products (Intersight role "demo-role-read-only"; Collaboration Control Hub
  "Read-only admin"; Workflows editor fields disabled on 2026-11-16) [verified 2026-12-06 unless dated].
- **Layout:** this file covers navigation, the Cloud Control shell, and its own pages (Home with Assistant, Canvas
  and Actions; Topology; Inventory; Licensing; Workflows; Identity; Admin Console; Data Fabric; Marketplace, Studio,
  Token Management and the Apps). Each product opened from it has its own file in `areas/` (Meraki, Catalyst
  Center, Intersight, Nexus Hyperfabric, Nexus Dashboard, ThousandEyes, Security, Splunk, Collaboration Control
  Hub), and `INDEX.md` (written by `scripts/index-notes.sh`) lists every file with its size and sections.
- **Source jobs** (job folders in the jobs copy; `scripts/find-notes.sh cloud control` lists them):
  `cloud-control-se-demo` (2026-09-24), `cloud-control-platform-research` (2026-10-01, 2026-10-02, 2026-11-16),
  `splunk-ccc-remediation` (2026-11-16), and `cloud-control-pitch` (2026-12-06 to 2026-12-08: twenty-five census
  explorer reports, four AI sessions, two re-checks, rehearsals and ten recorded takes). The finished September demo
  is in this repo at `examples/cloud-control-se-demo/` (its `DEMO_MAP.md` and `PRODUCT_NOTES.md` hold more September
  detail).
- **Started from:** the knowledge copy dated 2026-11-19 (its facts last verified 2026-11-16). Facts in the knowledge
  copy that the cloud-control-pitch job's map did not carry are kept here with their own dates.
- **Name tags:** "rc1" is the cloud-control-pitch job's look-only re-check and "rc2" its AI and Actions re-check, both
  on the evening of 2026-12-07; "rehearsal" is its look-only rehearsals (2026-12-07 23:38 to 2026-12-08 00:22);
  "take" and "take sheet" are its recorded takes of 2026-12-08. A-numbers (A1 to A54) are entries in that job's
  anomaly log, and S-numbers are its list of official sources (fetched 2026-12-06, page dates in brackets).

Labels: **verified** = seen in the UI on that date; **docs** = official documentation only; **absent** = looked for
in the tenant and not found on that date; **hypothesis** = inferred, not checked. Re-check every fact live before a
storyboard depends on it (L90). Paths in backticks help you recognize where you are; get there by clicking the
product's own menus (L88).

### Changed since 2026-11-19 (each is detailed below)

- Top bar contents; Home lost its "top 3 actions" cards; the Licensing top-bar button is gone.
- Product menu adds Data Fabric, Marketplace, Studio, Token Management under Platform Services.
- Meraki opens inside the Cloud Control shell (about 8 to 11 s), not outside it (20 to 30 s).
- Inventory insight cards replaced: no non-compliant, stale-telemetry, or missing-version cards.
- Intersight 80 servers (53 on 2026-10-01); Nexus Dashboard 7 clusters, 19 nodes, 18 fabrics, 86 switches (5, 13,
  13, 58 on 2026-10-01).
- ThousandEyes, Firewall, Intersight, and Hyperfabric agents answer in Default mode (all errored on 2026-09-24).
- Canvas plus menu now has Workflows (absent 2026-09-24); Reasoning swaps it for Skills.
- A saved Reasoning card shows "Investigation limitations" (not seen in 2026-09 builds). Plan review still not seen.
- Splunk is three stacks; Enterprise Security 8.7 with Mission Control exists (absent 2026-11-16).
- Collaboration Control Hub Troubleshooting opens (did not on 2026-10-01).
- Catalyst Center is reachable by cross-launch from a Meraki organization (not seen before).
- New hazards: the AI "access check" outage (21:37 to at least 22:20), Chrome-wide hangs (21:16 after a Catalyst
  Center Inventory click; 22:26 from one dead tab; 23:02 Catalyst Center Inventory with no click; 23:31 a Meraki
  tab), sign-in tokens in launch addresses, Meraki agent-managed alerts
  that start an analysis on click.
- Nexus Dashboard in Cloud Control has a **Cluster Detail Panel** (advisories, anomalies, nodes, fabrics), a
  fabric detail panel, and a switch detail panel (model, firmware, uptime); none was described before.
- Inventory "View in Nexus Hyperfabric" lands on the switch's own page in a new tab (6.2 s).
- Workflows: 72 workflows (77 on 2026-11-16), 1,245 runs, 1 webhook (none before); still no Run control.
- Identity side navigation renamed "Endpoints" to **Devices** and "ISE Monitoring" to **ISE**.
- Network App Impact and Agent Observability, which worked on 2026-10-01, now say they are unavailable; Studio
  says it cannot verify permissions; "More Cisco Products" is gone from the menu.
- Data Fabric (new): an overview and a Network-to-App Intelligence page over Meraki and ThousandEyes data.
- **2026-12-07:** the AI works again (the access-check outage cleared overnight). Working: Assistant Default and
  Reasoning, Canvas answers, plus-menu Prompts (139) and Agents (15), the @ picker, Data Fabric Search. Failing:
  Canvas Generate summary ("Bad Gateway"), action follow-ups (Deep Network Model DTA error), the plus-menu Workflows
  list, Studio, Agent Observability, Network App Impact. Two front-end builds served (top bar with or without Splunk,
  Collaboration Control Hub, Nexus Dashboard; the "top 3 actions" cards are back in one). Intersight's sng-ai1-srv5
  FRU alarms were acknowledged by another user (server Healthy). Nexus Dashboard Clusters 6, SNG-ND-AI once.
- **2026-12-07 evening and 2026-12-08:** the shared login's Meraki language was switched to Japanese by someone and
  set back to English (A51); the BLR-Access1 action's saved analysis was regenerated twice (A52); **Actions "Reset
  all" also auto-selects the first row** and started a first-open analysis that failed with no request blocking
  (rc2); no action with ThousandEyes evidence exists; the Inventory drawer's Topology preview re-expands on every
  open; LON-ND2's anomalies are no longer led by BGP (lon-aci2's still are); Nexus Dashboard Fabrics 16 and switches
  72 (the duplicate is gone); the ThousandEyes path view first shows an in-progress round; the Cloud Control sign-in
  expired overnight and ThousandEyes asked for a sign-in twice on 2026-12-08.

## Navigation

- The address is `cloud.cisco.com`; `cloudcontrol.cisco.com` does not load [verified 2026-11-16].
- **Top bar on Home (1920 px):** Home, Splunk (dropdown), ThousandEyes, Meraki (dropdown), Collaboration Control Hub,
  Inventory, Topology, Nexus Dashboard; help, bell, profile on the right [verified 2026-12-06]. On other pages it
  compresses to Home, Splunk, ThousandEyes, Meraki, Collaboration Control Hub, Inventory and a "+2" overflow (Nexus
  Dashboard and Topology move into it; "+3" or "+4" inside products), with **Assistant** and **Canvas** buttons on
  the right [verified 2026-12-06]. A click on "+2" did not visibly open a menu once [verified 2026-12-06].
  **Changed:** on 2026-09-24 the bar held Intersight, Nexus Hyperfabric, Security, IQ and a Licensing button; none
  of those is on the bar now.
- **2026-12-07, two builds:** most loads showed a reduced bar, **Home, Inventory, Topology, Meraki, Security,
  ThousandEyes, Identity** (10:23, 10:48, seven readings 12:37:37 to 13:04:38 incl. reloads; bundle
  `v20261205-3976-4bd5273`), with "Good morning/afternoon" greetings and "Here are your top 3 actions that require
  review." cards; one reload at 10:53 brought back the bar above with "There are 152 new actions that require
  review." Cause unknown (hypothesis: a front-end variant per session; A48). Reach Splunk, Collaboration Control Hub and Nexus Dashboard through the product menu, which works on either
  build; inside products the bar compresses to "+3" (Intersight) or "+2" (Control Hub) [verified 2026-12-07].
  **2026-12-07 22:27 (rc1):** Home's bar read Home, Inventory, Topology, Meraki, Security, ThousandEyes, Identity,
  **IQ** (no Splunk, Control Hub or Nexus Dashboard). The buttons move between pages (Identity and IQ are pinned on
  Home): click a top-bar button by its label, never by position [verified 2026-12-07, rc1 and rehearsal].
- **Sessions expire:** the Cloud Control sign-in made on 2026-12-07 had expired by 11:38 on 2026-12-08 (both tabs on
  the sign-in page); sign in again by hand in the job's Chrome. Never record or screenshot a sign-in page
  [verified 2026-12-08].
- **Language per portal (A51):** from about 22:40 on 2026-12-07 Meraki, and the Cloud Control bar on Meraki pages,
  rendered in Japanese (page language "ja") while Cloud Control's own pages stayed English. The cause was the shared
  login's Meraki "preferred language" (Cloud Control user menu > Profile > Meraki My profile > preferred language and
  the Save next to it), changed by someone else; the builder set it back to English (23:17)
  and a fresh Meraki load read English [verified 2026-12-07]. Read `document.documentElement.lang` on every portal
  before a take that enters it [rule from A51]. The Cloud Control profile menu on the way shows the demo user's name,
  email and environment ID: never on camera.
- **Product menu:** the grid button "Open product search" (also Cmd+F) next to "dCloud" [verified 2026-12-06]:
  - **Platform Services:** Home, Inventory, Topology, Data Fabric, Marketplace, Workflows, Identity, Studio,
    Licensing, Token Management, Admin Console. **Changed:** Data Fabric, Marketplace, Studio and Token Management
    are new to this list (the earlier map filed Studio and Marketplace under Apps, 2026-10-02).
  - **Products:** Intersight, Nexus Hyperfabric, Security, Collaboration Control Hub, ThousandEyes, IQ, Nexus
    Dashboard, Meraki (">" submenu), Splunk (">" submenu). No Catalyst Center entry [verified 2026-12-06].
  - **Apps:** DefenseClaw, Agentic Security, Agent Security, Agent Observability, Multicloud Fabric, Network App
    Impact. Favorites "No favorites yet" [verified 2026-12-06, 21:59 and 22:22]. **No "More Cisco Products"**
    [absent 2026-12-06].
  - Each item has a separate "Pin <name>" button, a per-user preference: click the name, never the pin.
  - 2026-12-07: lists unchanged (12:40). Playwright `getByRole("button", {name: "Intersight"})` did not match (the
    logo's alt text joins the name); click the button whose trimmed text is exactly the name. The menu stays open
    between calls and its overlay blocks the grid button [verified 2026-12-07]. The grid opens a full-screen menu;
  Licensing 4.6 s, Nexus Dashboard 3.1 to 5.3 s from it [verified 2026-12-07, rc1 and rehearsal].
  - From inside Hyperfabric the menu once rendered only its search field; go Home first, then open it
    [verified 2026-12-06].
- **Meraki dropdown** (top bar): "PseudoCo" and "PseudoCo + Bangalore" (plain text items; match exact text). The
  second is the Meraki organization "PseudoCo - Catalyst Center" [verified 2026-12-06].
- **Splunk dropdown** (top bar and menu ">"): three stacks, `cisco-dcloud.splunkcloud.com` (base),
  `es.cisco-dcloud.splunkcloud.com` (Enterprise Security), `itsi.cisco-dcloud.splunkcloud.com` (ITSI)
  [verified 2026-12-06].
- **Licensing** is reached only through the product menu (Platform Services > Licensing). It shows license balances
  and associated devices for the tenant's products, so a careless frame becomes a licensing claim: see Traps
  [verified 2026-12-06]. Meraki's own Organization > License Info shows "License Required" for the PseudoCo org
  (see Products > Meraki) [verified 2026-12-06].
- **Help menu** (top bar question-mark "Support" button): "TAC Support >" (Open Support Case, Record Screen, Upload
  File), "Cloud Control Documentation", "Submit Feature Ask" [verified 2026-12-06]. Open Support Case opens a popup
  tab on a Cisco sign-in host (`id.cisco.com`); see Traps.
- Typed paths fail where menus work: `/automate/rules` and `/identity` returned "Page not found"; the sidebar
  routes were `/automate/triggers` and `/identity/integrations` [verified 2026-11-16]. Navigate by clicking.
- Agent Observability's landing URL carries a project, stream, time range, and interval; open it from the menu to
  get a current selection; an old URL replays old timestamps [verified 2026-10-01].
- **Product menu on 2026-09-24** (Apps reconfirmed 2026-10-01): Platform Services Home, Inventory, Topology,
  Workflows, Identity, Licensing, Admin Console; Products Meraki, Intersight, Nexus Hyperfabric, Security, Splunk,
  Collaboration Control Hub, ThousandEyes, IQ, Nexus Dashboard; the same six Apps, then Favorites and "More Cisco
  Products". The top bar then held Home, Intersight, Nexus Hyperfabric, Security, Collaboration Control Hub, Meraki,
  IQ, ThousandEyes and a "+2" overflow [verified 2026-09-24]; a Licensing button was on it on 2026-10-01 [verified
  2026-10-01].
- **Tenant administration:** Admin Console (product menu > Platform Services > Admin Console) is view only for this
  login; its Users, Audit Log and Token Usage pages show real people (Traps). Token Management's "Create Token" is a
  state change [verified 2026-12-06].

### Cross-launch behavior

| Product | What happens | Last verified |
|---|---|---|
| Meraki | Top bar Meraki > PseudoCo opens Meraki **in the same tab, inside the Cloud Control shell** (top bar kept, plus "Search Networking"), 8 to 11 s, landing on the Buenos Aires network > Clients. PseudoCo + Bangalore opens the Catalyst Center summary in about 5 s plus 4 s to settle. Every page inside Meraki settles in 10 to 14 s. The launch address and tab title carry a sign-in token while loading. **Changed:** left the shell and took 20 to 30 s on 2026-09-24 | 2026-12-06 |
| Catalyst Center | No menu entry. Meraki > PseudoCo + Bangalore > Organization Summary > Sites table > "India" (external-link icon) opens a **new browser tab** on the lab's Catalyst Center, already signed in, Assurance > Dashboards > Health. Light theme, **outside the Cloud Control shell**, about 10 s. Rehearsal (2026-12-07 23:49): PseudoCo + Bangalore loads Meraki's "PseudoCo - Catalyst Center" Organization Summary in the same tab in 12 s; "India" is a button with the link role; the new tab took 6.7 s and lands on Health under a ThousandEyes upsell banner. Recorded this way on 2026-12-08 | 2026-12-08 |
| ThousandEyes | Same tab, `app.thousandeyes.com`, Cloud Control top bar kept (Assistant, Canvas), about 19 s to the dashboard. At 20:35 one launch showed "Dashboard configuration could not be retrieved", then the ThousandEyes Log In page, while Cloud Control stayed signed in; an existing tab reached the dashboard by about 20:50, and launches from fresh tabs at 22:18 and 22:51 reached the dashboard with no Log In page (under 30 s) (A4, closed: changed). The address carries a sign-in token after `#cl_token=`. Returning to Home reloads Cloud Control. Cookie banner closable. 2026-12-07: same tab, 8.0 s (rc1), about 10 s (rehearsal), no sign-in. **2026-12-08:** a ThousandEyes sign-in page (the launcher sign-in) appeared twice, at 14:22 in a dry run and at 14:58 in a take, while Cloud Control stayed signed in; it was signed in again off camera and the raw take was deleted. The builder's status at 15:02 says ThousandEyes "now opens through a hand-off page" (not described further) | 2026-12-08 |
| Intersight | Same tab, Cloud Control top bar kept, about 10 to 17 s. Reopens on the last-used page (once Dashboards > Advisories, not Servers). A one-time deprecation notice's "Got it" sits inside a user-guide iframe | 2026-12-06 |
| Nexus Hyperfabric | Same tab, `us.hyperfabric.cisco.com`, top bar kept, 7 to 14 s to Fabrics. From the Inventory drawer, "View in Nexus Hyperfabric" opens a **new tab** (5.3 s rc1, 6.5 s rehearsal): the button opens a blank window and then sets its address to a Hyperfabric login hand-off with a token, so it cannot be redirected into the same tab; film the Hyperfabric part as its own take in the new tab (done 2026-12-08) | 2026-12-08 |
| Nexus Dashboard | Inside the Cloud Control shell (side nav "Nexus Dashboard > Clusters, Fabrics"), 3.4 to 5 s, stable by 13 s. The detail panels' **Launch in Nexus Dashboard** button opens a raw dCloud lab address (`https://198.19.x.x/`) in a new tab, not a token cross-launch; captured, never loaded (what loads there is a hypothesis: a Nexus Dashboard sign-in or nothing) | 2026-12-06 |
| Security | Same tab, `security.cisco.com`, top bar kept (search, Assistant, Canvas, "+4"), about 15 s. Renders dark. The Chrome extension needed that site allowed separately on 2026-11-16 | 2026-12-06 |
| Splunk (ITSI, ES) | Same tab inside the top bar, dark, about 22 s; ITSI panels finish later (episode count 0 at 22 s, 1,425 at about 40 s). ES shows a "Welcome to Splunk Enterprise Security 8.7" modal every session (45 s launch at 22:38). The base stack opens Secure Networking Essentials, whose tiles read 0 until about 40 s; ITSI Service Analyzer renders light | 2026-12-06 |
| Collaboration Control Hub | `admin.webex.com` inside the top bar, about 22 s, no sign-in typed; a "Read-only Mode" modal ("No changes will be accepted.") needs Ok first. Renders dark | 2026-12-06 |
| Inventory asset drawer, "View in product" | On a Catalyst Center switch it opened a **new tab on a Meraki Dashboard sign-in page** about 13 s later (19:3x). The target is Meraki's crossLaunch address, because Catalyst Center reaches Cloud Control through a Meraki organization (likely). Targets per source are in Inventory below (captured at 21:5x to 22:0x without opening them). Never on camera | 2026-12-06 |

Earlier cross-launch readings, kept with their dates:

| Product | What happened then | Last verified |
|---|---|---|
| Splunk | Opened the lab's Splunk Cloud site inside the Cloud Control frame, same tab. A brief white page during the launch (cut it). Shell about 6 s, panels about 20 s | 2026-11-16 |
| ThousandEyes | Moved to `app.thousandeyes.com` and kept the Cloud Control top bar (with a Canvas button). 8 to 18 s to the dashboard. A cookie banner can appear | 2026-09-24 |
| Intersight | Opened the regional Intersight site in the same tab and kept Cloud Control navigation | 2026-10-01 |
| Meraki | Left the Cloud Control shell in the same tab, 20 to 30 s. Landed on the Buenos Aires network, not the incident site | 2026-09-24 |
| Collaboration Control Hub | Showed `admin.webex.com/login` briefly, then reached Overview through the existing session with no sign-in typed. Do not call the login URL a blocker until it settles. In September it rendered under the Cloud Control top bar with a "Read-only Mode" notice | 2026-10-01 |
| Inventory asset drawer | "View in Meraki" opened a new browser tab | 2026-09-24 |

### Loading and reading the screen

- An initial zero, empty table, or placeholder can mean loading rather than absence (Nexus Dashboard Fabrics,
  Identity, Agent Observability on 2026-10-01; Splunk ITSI episodes "0 episodes ... 50% complete" then 1,425 on
  2026-12-06) [verified].
- Page text is not what the viewer sees: the collapsed Threads panel's titles (other users' prompts, a Meraki org
  number), Intersight's hidden dialogs (session expiry, "Generate Security Token", licensing), and the canvas
  banner "There is an issue connecting to this canvas..." all sit in hidden markup [verified 2026-12-06]. Use
  screenshots for visual claims and page text only for exact labels.
- The first snapshot after a click can still show the previous page; confirm the heading first [verified
  2026-10-01].
- Several menus open on hover, not click: Meraki sidebar fly-outs, Catalyst Center's left menu (a hidden Policy
  item intercepts clicks), the Canvas right-hand dock labels [verified 2026-12-06].
- Clock times disagree by surface: Assistant cards label UTC columns but show local times (5-hour offset), Splunk
  ITSI and Collaboration Control Hub analytics are UTC [verified 2026-12-06]. Narrate dates, not clock times.
- **Theme:** with the account Theme on System, Inventory and the Assistant flipped between light and dark under a
  pinned dark emulation. The account Theme was set to Dark at 20:25 (reset to System at the end of
  the job), after which every Cloud Control and cross-launched page rendered dark except Catalyst Center, which is
  always light [verified 2026-12-06]. Splunk renders dark regardless [verified 2026-11-16].

## What lives where

### Home (Assistant, Canvas, Actions)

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

### Topology (top bar Topology, or product menu > Platform Services > Topology; `/topology`)

- About 11 s. Sites (52), status Poor 6, Warning 5, Healthy 41; Troubleshoot in Canvas is disabled until a site is
  chosen. The Mexico City site showed only "Misconfigured DNS" warnings, not its AP outage; Open Device Topology
  draws the site's FTD, switches, and APs [verified 2026-09-24]. The cloud-control-pitch job did not open Topology
  (kept off camera); see Traps for the topology views inside products.

### Inventory (top bar Inventory; `/inventory`)

- Load 2.6 to 10 s; insights view by default, table view by the top-right toggle (about 7 s) [verified 2026-12-06].
- **Insights header:** "Status type" dropdown (Critical (5), Warning (0), Info (0)), "5 results", "Last analyzed 1
  minute ago" [verified 2026-12-06]. The documented "AI Insights" status type with "Ask assistant" (S3) is not in
  this build [absent 2026-12-06, two readings].
- The table view is headed **"Assets"** (insights view "Insights"); since about 21:5x the five insight cards also
  sit above the table in table view [verified 2026-12-06].
- **Five Critical cards** (exact titles, 2026-12-06 about 19:30), each with source chips and "Show devices":

| Card | Body | Show devices |
|---|---|---|
| Devices that don't pass quantum readiness assessments | "2 assets have Quantum Readiness assessment findings." | 2 Meraki Dashboard rows (an ISR4431 among them), last collected 11/15/2026 |
| Devices affected by known Cisco security advisories | "105 assets with known Cisco security advisories (42 critical, 87 high, 16 medium)." Chips: 44 Nexus Dashboard, 38 Intersight, 20 Meraki Dashboard, 2 Catalyst Center, 1 Identity. At 21:56 and 22:09: "104 assets ... (41 critical, 87 high, 16 medium)" | 105 rows, Nexus leaves and spines first. The severity numbers overlap: of 103 distinct names (21:59), 24 have both critical and high chips, so the three numbers never add to the total (A2, closed both true). Read again at 23:00: 104 / 41, chips 43 Nexus Dashboard, 38 Intersight. Say "104 assets, 41 of them with critical advisories" only from a live reading |
| Devices reported offline by their management source | "829 assets reported offline or unreachable ... (816 ThousandEyes, 5 Meraki Dashboard, 5 Security Cloud Control, 1 Collaboration Control Hub, 1 Nexus Hyperfabric, 1 Secure Access)" (829 again at 23:19) | Show devices (1.7 s) at 23:20: "1-30 of 827", lon-hf-leaf1 Major, Unreachable among them. The card's 829 and its own list's 827 differ a minute apart (A43, open): never narrate the offline count |
| Active network anomalies need investigation | "147 assets affected." (146 at 19:44) | not opened |
| Devices at or past software vulnerability and security support | "2 assets ... (EOVSS): 2 already past software support end, 0 with software support ending within 90 days." | BLR-C3850-Access1 and -Access2 (Catalyst Center) |

- **Later readings of the same five cards:** 2026-12-07 22:27 (rc1) advisories "105 assets ... (42 critical, 84
  high, 16 medium)", chips 44 Nexus Dashboard, 38 Intersight, 20 Meraki Dashboard, 2 Catalyst Center, 1 Identity;
  offline 831; anomalies 149; EOVSS 2; donut 1,517. Rehearsal 23:39: anomalies 148, donut 1,521. 2026-12-08 take:
  the same five chips [verified]. Titles unchanged since 2026-12-06.
- **Offline list order changed (A54):** lon-hf-leaf1 was the first row of "Devices reported offline by their
  management source" (rc1, 22:3x); from 23:42 on 2026-12-07 six Security Cloud Control firewalls (collected 10:48 PM)
  sort above it and it is row 7, so a take scrolls the table to it [verified 2026-12-07, rehearsal].
- "Show devices" switches the page to table view with the cards still above it [verified 2026-12-07, rehearsal].
- **Changed:** the 2026-10-02 cards (non-compliant assets 40, stale telemetry 66, missing version tracking 40) are
  gone, and there is no compliance card, column, or filter field [absent 2026-12-06].
- "Show devices" filters the table in about 5.5 s and adds an "Insights: <card>" chip and an insight summary panel
  with "Dismiss insight summary" (not clicked) [verified 2026-12-06].
- Charts: "Asset class mix" (Observability Agent 948, Network Device 152, Compute Server 125, Processor 50, Network
  Firewall 33; 23 classes) and "Cisco platform" donut "1,515 ASSETS" (ThousandEyes 948, Intersight 154, SDWAN 126,
  Catalyst Center 82, Nexus Dashboard 76, Meraki Dashboard 52, Secure Access 28, Security Cloud Control 21,
  Collaboration Control Hub 15, Nexus Hyperfabric 12, Identity 1) [verified 2026-12-06]. The donut read 1,516 at
  21:56 and 22:09. It counts components (fans, power supplies, processors) as well as devices; the table counts
  top-level assets with components nested under them, so 1,321 vs 1,516 are both true (A1, closed).
  Narrate one number only. The chart's class names differ from the table's Class filter (chart "Network Device
  152"; filter values Network Switch, Network Router, Network Access Point, Line Card, and so on, 40 values).
- **Table view:** "Search with AI using natural language", Filters, Actions (holds only "Generate report"), two
  chips "Show assets with critical security advisories" and "Show assets with high security risks". Columns Name,
  Health, Reachability, Security Advisories ("C:7" "H:94" chips), Class, Site, Source, Metadata updated, Last
  collected; 30 rows per page, **"1-30 of 1,320"** (1,321 at 21:57 and 22:09); rows with components expand
  [verified 2026-12-06].
- **Search box history:** focusing the search box shows **"Recent searches"** with "Clear history": earlier users'
  and explorers' queries on the shared login (one is a licensed AP serial). No saved-search control. Keep the box
  unfocused on camera and never click Clear history (other users' history) [verified 2026-12-06].
- Health values seen: Healthy, Warning, Major, Critical, None, "Conflict Detected", "Non-Compliant". Nexus leaf
  health changed within minutes (Major 19:31, Healthy 19:38) [verified 2026-12-06].
- **Filter fields:** Asset Environment, Hostname, IP Address, Network Anomaly Status, Operating System and Version,
  Owner, Reachability Status, Role, Software Version, Class, Last Day of Support, Model, Name, Realm, Realm Type,
  Security Advisories, Serial, Site, Site Hierarchy, Site Type, Software End of Vulnerability/Security Support,
  Source, Source Tenant, Topology Scope, Type. No Health or Compliance field [verified 2026-12-06].
- **Source values:** Catalyst Center, Identity, Intersight, Meraki Dashboard, Nexus Dashboard, Nexus Hyperfabric,
  Sdwan, Secure Access, Security Cloud Control, ThousandEyes, Webex. Source = Catalyst Center gives **15 rows**, all
  Bangalore (BLR switches, four CW9178I APs, BLR-C9800-WLC, and "node-0") in about 6 s [verified 2026-12-06, again
  22:03 and 22:14]. **node-0** is a Network Controller with no health, reachability, or site; model DN-SW-APL,
  created in Cloud Control 10/30/2026. It is likely the Catalyst Center appliance itself (A17; the part
  number reading is from memory, not a source), which is why Cloud Control shows 15 Bangalore assets and Catalyst
  Center 14. Keep the blank row off camera. Collaboration Control Hub assets use the Source value "Webex".
- **Asset drawer** (click a Name; 7.6 to 8.1 s at 19:3x, 1.1 to 1.8 s at 22:0x): network devices have tabs General,
  Interfaces & ports, Asset Hierarchy; ThousandEyes agents, Security Cloud Control, Secure Access, Identity, Webex
  and Hyperfabric assets have General and Asset Hierarchy only. **No "Issues" tab** on any of 11 drawers (S3
  documents one) [absent 2026-12-06]; Overview
  (Health, Reachability, Security Advisories), Asset information, Asset metadata, Topology preview (network devices;
  off limits this job), footer "View in Topology" and "View in <product>" [verified 2026-12-06]. Opened from an AI
  search, it adds "AI Match Explanation" with "Relevant Fields". Every drawer read lists **one Source**; none showed
  several sources for one asset [absent in four drawers, 2026-12-06].
  - **BLR-C3850-Access1.dev.pseudoco.com** (best drawer): WS-C3850-24P-E, Healthy, Reachable, "7 critical, 94 high";
    Created in Cloud Control 9/17/2026, Updated 12/2/2026, **Last collected 31m ago**, **Source Catalyst Center**,
    Source Tenant "PseudoCo + Bangalore.<org number>", Site Hierarchy Global/India/Bangalore, Last Day of Support
    4/29/2027, **Software End of Vulnerability/Security Support 7/30/2021**, software 16.6.2. Interfaces & ports "33
    reported ports, 3 Up, 30 Down". Asset Hierarchy 9 rows (stack ports, fans, power supply, uplink module). Its twin
    -Access2 has the same values [verified 2026-12-06]. Re-read 2026-12-07 (rc1) and 2026-12-08 (take): Healthy,
    Reachable, "7 critical, 94 high", EoVSS 7/30/2021, Source Catalyst Center. "Last collected" read "2h ago" at
    22:28 just before the hourly sync landed, "1h ago" at 23:41, "8m ago" on the 2026-12-08 take: never narrate it
    as fresh without reading it [verified].
  - **Drawer sections (rehearsal, 2026-12-07 23:4x):** Overview, Asset information (collapsed by default; it holds
    EoVSS, Source, Last collected, Source Tenant, serial and IP), Asset metadata, and **Topology preview, expanded by
    default and collapsible** (the "Topology preview" button). **It re-expands on every drawer open**: collapse it
    each time, and cut the frames before (for lon-hf-leaf1 it draws a fabric diagram). The footer buttons "View in
    Topology" and "View in product" stay at the drawer bottom: never hover them [verified 2026-12-07].
  - **sng-ai1-srv5** (Intersight): Health "Non-compliant" with no reason given, "2 high"; metadata includes a
    real-looking street address and "Total Memory 2097152 GiB" (implausible) [verified 2026-12-06].
  - **C9200-Access-1** (Meraki Dashboard): Site Mexico City, but metadata latitude and longitude point to
    California [verified 2026-12-06].
  - **SNG-AI1-Leaf3** (Nexus Dashboard): Critical, "1 critical", Realm SNG-ND-AI, "Hardware Conformance healthy,
    Software Conformance healthy", vPC "Consistent Status false"; footer View in Topology only [verified 2026-12-06].
  - **MexicoCity-Campus-Edge1 / Edge2**: SD-WAN Network Routers (C8200-1N-4T parts beneath, Site SITE_105, Warning,
    Reachable), each with a **nested ThousandEyes Observability Agent of the same name** (Site "Mexico City, Mexico,
    MX", Health "Conflict Detected"). Forde-C9300-1, -C9300-2, -C9350 appear twice: Meraki switch and ThousandEyes
    agent [verified 2026-12-06]. That the agents run on those routers is a hypothesis (the nesting suggests it).
- **Search with AI** (table view, typed, Enter): answers show "Results are AI-generated and may not be fully
  accurate. Please verify critical information." and "N results found in X ms". Created no Assistant thread
  [likely, 2026-12-06]. Results on 2026-12-06:

| Query | Result | Time |
|---|---|---|
| non-compliant switches | 0 | 501 ms |
| devices with critical security advisories | 44 | 2,022 ms |
| switches in Bangalore | 9 (all Catalyst Center BLR switches) | 2,716 ms |
| devices past end of software support | 2 (the BLR-C3850 pair) | 2,015 ms |
| SNG-AI1-Leaf3 | 1 | 1,388 ms |
| access points | 13 (CW9162/9164/9172 Meraki, CW9178I Catalyst Center) | 2,027 ms |
| MexicoCity | 3 (two edge routers with nested agents, MexicoCity-Campus-HA firewall) | 1,531 ms |
| licensed AP models or a licensed AP serial | 0 | about 2 s |

  Docs say AI search needs queries "longer than three words" (S3); one-word and three-word queries worked tonight.
  Keep on-camera queries at four or more words.
  **2026-12-07 22:46 (rc2):** "Mexico City edge routers with ThousandEyes agents" returned "2 results found in
  2998ms", "30 search matches in table": MexicoCity-Campus-Edge2 (auto-expanded, with its nested ThousandEyes
  Observability Agent and 12 C8200 component rows, which push Edge1 below the fold: collapse it first) and
  MexicoCity-Campus-Edge1. No MexicoCity-Campus-HA row this time; no Assistant thread saved (Threads list checked)
  [verified 2026-12-07]. **2026-12-08:** the same query was sent four times for the take: one returned "2 results
  found in 2666ms" with both edges and their agents, and at least one retake returned 0 results. The search is not
  repeatable; keep the first good take [verified 2026-12-08, take sheet]. Each search may
  land in the shared Recent searches list. The table and insights toggles have raw-key accessible names
  (`inventory.tableView`, `inventory.insights.title`); the visible UI is English [verified 2026-12-07].
- **No "Ask assistant" on Inventory cards or drawers**: hovered a card and searched every element, aria-label, and
  title [absent 2026-12-06, two explorers]. Docs place it on AI Insights (S3), which is not in this build either.
- The documented suggested search "Show assets with critical PSIRTS" (S3) is not there; only the two chips above
  [absent 2026-12-06]. The chips were not clicked (they likely run AI search).
- **"View in" targets per source** (captured at 21:5x to 22:0x with the new-tab call stubbed, so nothing opened;
  whether each target signs in by itself is not verified):

| Source | Drawer footer | Where the click would go |
|---|---|---|
| Catalyst Center | View in Topology, View in product | Meraki's crossLaunch address (organization, destination, device parameters); landed on a Meraki sign-in at 19:3x |
| Meraki Dashboard | View in Topology, View in Meraki | the Meraki dashboard device page, with a sign-in token |
| Intersight | View in Intersight | Intersight's external-launch address, with a sign-in token. Visited at 23:0x for sng-ai1-srv5: a new tab on the server's General page in 2.2 s, no sign-in |
| Security Cloud Control | View in Security Cloud Control | `security.cisco.com` firewall devices, with a sign-in token |
| Nexus Hyperfabric | View in Topology, View in Nexus Hyperfabric | Hyperfabric's login address with a token. Visited at 23:20 for lon-hf-leaf1: a new tab on the switch page in 6.2 s, no sign-in |
| Identity (ise) | View in ISE | a Cloud Control page (`/identity/ise-monitoring/...`): stays inside Cloud Control, likely the safest one to film (not visited) |
| Nexus Dashboard, SD-WAN | View in Topology only | none |
| ThousandEyes, Secure Access, Webex, node-0 | none | none |

  Every token-carrying address must stay off camera.
- **Earlier Inventory readings:** insight cards for security advisories, active anomalies, non-compliant assets,
  stale telemetry, missing version tracking, and management-source offline read 87, 78, 40, 66, 40, and 5 on
  2026-10-02. "Search with AI using natural language" returned 12 Mexico City assets in about 5 s [verified
  2026-09-24]. Opening "Non-Compliant Assets at Risk" filtered the table, but some rows read Partial or missing
  rather than Non Compliant; the filter's meaning was not established [verified 2026-10-02]. Page load about 11 s
  [verified 2026-09-24].

### Licensing (product menu > Platform Services > Licensing; `/licensing`)

- About 2 s. Filters License Method, Billing Type, Balance, Architecture, Sub-Architecture; "57 results"; Generate
  report (state change). Columns License Name, Available, In Use, Balance, Account, Architecture, Sub-Architecture,
  Billing Type, License Method. Default sort puts the negative balance first [verified 2026-12-06; 57 also on
  2026-10-01]. **No expiration column, tab, or filter** on the list or the record (S6 mentions expiration) [absent
  2026-12-06, 22:20].
- Balance options Fully Used, Overused, Underused, Unknown. **Overused: 1 result**, Aironet DNA Advantage Term
  Licenses, Available 0, In Use 85, **Balance -85**, Wireless, Prepaid, Smart [verified 2026-12-06].
- Detail (row click, 6.5 s; its address starts with "test-"): "Back to Licensing", an "Account: <number> -> <dCloud
  virtual account>" header (the parent-account line S7 dates to Nov 24), tabs **Associated Devices 85** and
  **Purchases And Transactions [disabled]** [verified 2026-12-06; disabled also 2026-10-01].
- Associated Devices: 85 rows over 3 pages (32 C9115AXI-H, 53 C9120AXI-H); columns Device Name, Device Identifier,
  Authorized for Use, Requested, Last Contact, Trust Established; Authorized for Use 0 and Requested 1 on every row
  checked, Last Contact Jan 16, 2025 to Mar 16, 2026. **None of these APs is in Inventory** (model and serial
  searches return 0) [likely, 2026-12-06].
- All 57 names: Meraki (MX/MR/MS/MV/MT, CLOUD), Catalyst 9200/9300/9500, DNAC appliances, Nexus 9300, MDS, Intersight,
  ThousandEyes (Cloud and Enterprise Units 7,532; End User Monitoring agents 66), Splunk (Cloud Ingest 180 GB/day,
  Active Storage 17,900 GB), Duo Advantage 650, SIA/SPA Advantage. **No Cloud Control subscription record**. One
  name renders "Nexus 9300 XF3 ¿ NXOS Advantage" [verified 2026-12-06].
- The Assistant does not reach this data: "Which licenses have a negative balance?" ended "The Catalyst Center
  license lookup needs a Meraki organization to be selected"; naming product and org returned "no records"
  [verified 2026-12-06].
- **Re-checked 2026-12-07 (rc1, rehearsal) and recorded 2026-12-08:** 57 results, Aironet first; Balance > Overused
  gives 1 result (Available 0, In Use 85, Balance -85, alert icon) and adds `?balance=overused` to the address.
  Clicking the row does nothing: click the license **name**. The record opens on **Associated Devices (85)** by
  default; Purchases And Transactions still disabled. "Back to Licensing" kept the Overused filter once and dropped
  it once, so a take clears it conditionally [verified 2026-12-07 and 2026-12-08].

### Workflows (product menu > Platform Services > Workflows; 12.6 s to Workspace)

- Sidebar: Exchange, Workspace, Run Monitoring, User Tasks, Targets, Variables, Rules [verified 2026-12-06].
- **Workspace: 72 workflows** [verified 2026-12-06]. **Changed:** 77 on 2026-11-16. Statuses include Validated,
  Invalid, Created, "Duplicate completed", "Export completed", "Import completed" (likely the last bulk operation,
  not run results; hypothesis). Pitch-relevant titles (names only): "Check Switch Code Versions Across Network",
  "Check Software Version for All Devices in Inventory", "Catalyst-Switch-Upgrade", "Device Discovery to Inventory",
  "Catalyst Discovery and Meraki Onboarding", "VTY Configuration Hardening", "Post Incident Report", "Run Ping from
  Meraki Device", "Remediate Webex Performance Degradation", "Quarantine a Rogue Client", and the lab's fault
  workflows "AP-Reboot", "Power on 9200 Switch", "Shutdown 9200 Switch", "Reduce-APs-Signal".
- **No Run control for this login:** the editor shows only "Used by", "View runs" and a gear; the side panel's More
  Actions offers "View in new tab", "Used by", "View runs" [verified 2026-12-06]. Running a workflow is not possible
  in this tenant for this user.
- Editor ("View workflow", 12.8 s), "Check Switch Code Versions Across Network": Start, Get Organizations (Meraki),
  Find Organization ID, Get Firmware Upgrades (Meraki), Format Report (Python), Set Output Report, error branches,
  End; all reads, no target. The activity palette lists Catalyst Center, Catalyst SD-WAN, FMC, Intersight, ISE,
  Meraki, Nexus Dashboard, ThousandEyes, Nexus Hyperfabric, ServiceNow, Splunk, Webex Control Hub, Terraform,
  Ansible, Infoblox, NetBox and more. Two Meraki tiles render their titles as black bars [verified 2026-12-06].
- **Run Monitoring:** "Reset all" shows **1,245 runs in 1 month** (1,241 on 2026-11-16). At 22:04 the newest were
  AP-Reboot **Running** (started 10:00 PM, rule "Daily Run - Every 2h"), Power on 9200 Switch at 9:47, 9:18, 8:49,
  8:20 PM, Shutdown 9200 Switch 8:45 PM, AP-Reboot 8:00, 4:00, 2:00, 12:00 (each about 20 minutes); all scheduled
  [verified 2026-12-06]. These are the lab's own fault injections, not remediation. A completed run's side panel
  works; "View run details" says "Workflow Instance Not Found. Please contact ... to request the required roles."
  and the running row says "Something Went Wrong" [verified 2026-12-06].
- **Rules:** 4 Schedule rules ("Daily Run - Every 10min", "Power on Switch", "Power off Switch every two hours",
  "Daily Run - Every 2h"); History 120 matches; 21 system Calendars; **Webhooks 1** (a demo login's test webhook,
  11/21; "No Webhooks found." on 2026-11-16) [verified 2026-12-06].
- **Targets** 17 (same as 2026-11-16); **Variables** (first look): six globals including an array "mexico_aps" and
  RF-profile strings, which ties the lab's AP fault workflows to Mexico City (likely); **User Tasks** 0
  [verified 2026-12-06].
- Exchange not reopened: search "webhook" returned 7 items including "Meraki Restrict Client BW -
  Webhook_Driven" (Cisco Verified) [verified 2026-11-16].
- **Earlier Workflows readings:** Workspace 49 workflows on 2026-09-24 and 77 on 2026-11-16, including other users'
  test items; a row opens a read-only side panel and View workflow opens the editor [verified 2026-11-16]. Run
  Monitoring 1,201 runs in 30 days on 2026-09-24 and 1,241 on 2026-11-16, almost all from Schedule rules [verified].
  Rules > Automation Rules: 4 rules, all type Schedule; the Type filter offers Approval Task, Email, Schedule,
  Webhook [verified 2026-11-16]. User Tasks: Approvals and Prompts tabs, 0 tasks, "No User Tasks found." [verified
  2026-11-16]. Targets: 15 on 2026-09-24; 17, all Valid, on 2026-11-16, including Cisco ISE, Identity Fabric, Meraki,
  a PseudoCo Meraki organization, a Catalyst SD-WAN test target, a Cisco Inventory target, several HTTP targets, and
  AI endpoints; the Type list includes Splunk Platform Endpoint, ServiceNow Endpoint, and Webex Control Hub Endpoint,
  but no Splunk target exists [verified 2026-11-16]. Exchange: Meraki webhook items are marked Cisco-Managed, and the
  Integration filter with ISE returns no Exchange workflows [verified 2026-11-16]. Editor fields render disabled and
  Exchange Install buttons are disabled for this login [verified 2026-11-16].

### Identity (product menu > Identity; 16 to 26 s per page)

- Side navigation: Dashboard, Users, Applications, **Devices**, Agents, Non-Human Identities, Checks, Integrations,
  **ISE**, System Logs, settings gear [verified 2026-12-06]. **Changed:** "Endpoints" and "ISE Monitoring" on
  2026-10-01.
- Overview: Organization Posture Score 80 Good, flat over 30 days; recommendations for human identities (853 users
  who never signed in), non-human identities, and MFA (378 users without MFA) [verified 2026-12-06, 23:11 and
  23:18]. The Checks list says "Never Logged In" 856 failing (23:14): A37, open; narrate neither number.
  Other dashboard views: Threats is almost all zeros; Operations "4 of 4 Providers Synced" (AD, Duo, Entra ID, ISE),
  with AD averaging 0 records although its collection reads "Success" (A39, both true, likely); ISA Reports "Inactive
  1,243" where Overview and Checks say 383 inactive internal users (A38, likely different definitions). Posture and
  Compliance views not opened [verified 2026-12-06, 23:20 to 23:21].
- Applications: 28 (Duo 19, Entra ID 9); top by logins "Secure Access PseudoCo.com - Single Sign-On" (94) and "Secure
  Access PseudoCo - VPN" (44); one tagged Agentic. **The "Sensitive" toggle on every row is a state change**, as are
  Saved Filters and share [verified 2026-12-06, 23:12].
- **Agents and Non-Human Identities** show the same 6 identities (Duo 5, Entra ID 1): a Claude Code client, MCP
  clients, and a Copilot connector with 1 failing check. Two rows carry what looks like another lab user's client
  name: blur or avoid [verified 2026-12-06, 23:13 to 23:14].
- **Checks:** 75 (Critical 25); failing include NHI with No Owners Assigned 1, Never Logged In 856, Inactive Users
  383, No MFA 378. The check detail lists frameworks (MITRE ATT&CK, OWASP NHI, NIST CSF, CIS). **"Run checks now",
  "Request check", "Add", "Add tag", "Check Settings", "Notification Settings" are state changes**; the readonly
  role is refused for at least "generateChecksReport" [verified 2026-12-06, 23:14 to 23:15].
- **System Logs:** 136,542 events; Failure filter 1,240; Admin triggered 19,702, many of them ISE proxy commands
  logged by `graphql-mcp` (hypothesis: the Assistant's live path into ISE). Filters or scrolling expose other demo
  logins' emails as initiators: never film past the first rows [verified 2026-12-06, 23:15 to 23:16].
- Devices: 133 devices (Duo 80, Cisco ISE 51, Microsoft Entra ID 2); ISE-sourced rows last seen Aug 13, 2026 while
  the ISE agent is live (A40, both true, likely). These are endpoints and user devices, not network assets; the
  drawer has no switch, port, site or Inventory link [verified 2026-12-06, 23:16].
- **ISE** (click "ISE"; lands straight on the one deployment; **26 s to settle: pre-load before filming**): "ISE
  Health Dashboard", ISE Agent Connected, last heartbeat 56 s ago, uptime 115 days, "Update available"; deployment
  "PseudoCo ISE" 3.4.0.608 Patch 1, one Standalone node, 13 sessions, average auth latency 0.73 ms (0.83 ms at about
  22:20), 24-hour latency and session charts, node CPU 8.3%, memory 67.4%, RADIUS requests 92. All inside Cloud
  Control, no portal jump. **The gear and "Connect another deployment" are configuration: never click.** Blur the
  admin IP and the instance ID in the address [verified 2026-12-06, 23:17; same deployment 2026-10-01].
- Users (people and emails) and Tenant Settings: not opened, never film.
- Integrations: PseudoCo AD Connected with 0 records, last collected Aug 21, 2026; Duo 117 records; Entra ID 0;
  ISE 25 records, collected Dec 7 00:00 UTC [verified 2026-12-06]. "Connected" does not mean recently collected.
- **Earlier Identity readings:** several posture charts showed loading placeholders for a long time [verified
  2026-10-01]. Integrations: AD, Duo, Microsoft Entra ID, and ISE, all labeled Connected; on 2026-10-01 AD's last
  collection was from August and some providers showed zero records; on 2026-11-16 ISE's last collection was that
  day [verified 2026-10-01 and 2026-11-16]. ISE Monitoring was an ISE Health Dashboard marked **Beta** (agent
  connectivity, heartbeat, collected-data age, sessions, authentication latency, a node table), tens of seconds to
  load [verified 2026-10-01].

### Admin Console (product menu > Admin Console; 17 s), view only

- Sidebar: Users, Tenants, Domains, Identity Providers, Environment Settings, Integrations, Audit Log, Token Usage.
  **No Products section** and no connect tiles for Catalyst Center or Nexus Dashboard (S1 documents an Admin
  Console Products page) [absent 2026-12-06].
- **Integrations: 7**, name and date only: Meraki, Nexus Dashboard, Nexus Hyperfabric, Firewall, Webex,
  ThousandEyes, Aws-oauth. No status column, no add or connect control for this login. **Catalyst Center is not
  listed**; it reaches Cloud Control through the Meraki organization "PseudoCo - Catalyst Center" (shown as
  "PseudoCo + Bangalore" in the Meraki dropdown) [verified 2026-12-06; why it is not listed is a hypothesis].
- Users (the landing page) lists thousands of real people's names and email addresses; Audit Log shows names,
  logins, browser strings and public IP addresses; Token Usage shows a top-10 users list. **Not showable.** Token
  Usage also shows quarter totals and a Canvas / Assistant / Studio split [verified 2026-12-06].
- Environment Settings > Data Preferences: the AI training setting is admin-managed and greyed for this login; its
  on/off state is unclear [verified 2026-12-06]. Tenants, Domains, Identity Providers not opened (tenant
  administration).

### Data Fabric (product menu > Data Fabric; 17 s) [new]

- Sidebar: Overview, Search, Network-to-App Intelligence; a "Splunk Cloud" upsell line in the footer.
- **Overview:** "Cisco Data Fabric, powered by Splunk, helps teams correlate operational data across domains in
  real time." Tiles Devices 42 and Sites 14 (Meraki), Tests 228 and Agents 1,093 (ThousandEyes), **Connected
  products 2**; Critical card "1 device is not responding" (Offline 1, Alerting 4, Online 36; "Counts cover the
  connected Meraki organizations."); five Search chips [verified 2026-12-06, 22:12]. Connected products 2 vs the
  Admin Console's 7 integrations: both true, likely (Data Fabric counts its searchable sources; A25).
- **Network-to-App Intelligence** (12 s): the same Critical card, "0 saturated access points", "0 high-memory
  devices", and two cards "Uplink quality could not be loaded" and "Uplink ports could not be loaded" (Retry not
  clicked); a device table whose not-online rows at 22:17 were **Offline CW9162-AP-2 (Mexico City)**, three
  Alerting devices (Buenos Aires and Miami edges, a Buenos Aires AP) and one Dormant hub [verified 2026-12-06]. The
  offline Mexico City AP lines up with the AP-Reboot run that started at 10:00 PM (likely; the run's target is not
  readable).
- **Search** is untested: the one chip click was denied by the session's permission check; whether it uses the
  failing AI access check is unknown. Deferred to a later AI session.
- **2026-12-07 (AI session):** Overview (18 s, "As of Dec 7, 2026, 12:44 PM EST"): Devices 42, Sites 14, Tests 228,
  Agents 1,094, Connected products 2; Insights card **"4 devices are reporting issues"** (warning): Offline 0,
  Alerting 4, Online 37, Source Meraki, "Open in Search" [verified 2026-12-07]. **Changed** from the 22:12 Critical
  card. **Search** (sidebar, 10 s, `/data-fabric/search`): "Explore live operational data across Cisco, Splunk, and
  third-party sources. Start visually, in natural language, or with SPL.", a collapsible Prompt library of seven chips
  (Overview's five plus "Which ThousandEyes events have the broadest impact right now?" and "Which providers have the
  most widespread ThousandEyes outages?"), tabs Natural Language and SPL. The chip "Which sites have the
  biggest offline-device problem right now?" (once, 12:45:33, logged): "Receiving grouped results…" at +3 s, settled
  by +9 s on "0 results (-7d to now)", "Statistics (0)", "No results for this query and time range."; the SPL tab
  shows a search over `index=meraki_device_statuses` joined to `meraki_networks`. No history, saved search or toast
  appeared; whether the SPL is canned or AI-generated is unknown [verified 2026-12-07].

### Marketplace, Studio, Token Management, Apps

- **Marketplace** (13 s): Beta, "Demo only. Marketplace page is for demonstration purposes only and is not
  currently functional."; cards for ServiceNow ITSM, Slack, AWS connectors, Cisco agents and skills; several cards
  repeat [verified 2026-12-06; "Demo only" also 2026-10-02].
- **Studio:** "Studio access is temporarily unavailable. We couldn't verify your Studio permissions." [verified
  22:19 and 22:22; A24, likely the A21 outage]. **Changed:** it opened on 2026-10-02 (Agent and App Quick
  starts, "Install is not available for Apps yet"). **2026-12-07:** the same, now with "No authoring access has been
  granted. Try again, or contact your administrator if the problem continues." at 12:43:22, 13:01:25, 13:36:10 while
  the AI answered: not the outage (A24) [verified 2026-12-07].
- **Token Management:** "User Tokens", Active / Inactive tabs, "No active tokens.", "Create Token" (a state change;
  never on camera) [verified 2026-12-06].
- **Apps** (about 14 s each) [verified 2026-12-06, 22:18 to 22:22]:
  - DefenseClaw: a six-step guided tour over an agent-health dashboard (51 agents). Agentic Security: agent events
    by tool (its "Demo only ... not currently functional" banner seen 2026-11-16 was not re-read). Agent Security:
    setup dashboard. All off-pitch.
  - **Agent Observability:** "Splunk Agent Observability is currently unavailable in your account." **Changed:**
    project "PseudoCo Assistant" on 2026-10-01.
  - **Network App Impact:** "We couldn't verify Splunk Observability Cloud availability." **Changed:** 37 services on
    2026-10-01. Both readings twice, about 4 minutes apart (A24).
  - **2026-12-07:** both still unavailable at 12:43/12:44, 13:01/13:02, 13:36: Agent Observability "Projects
    unavailable", "Unable to connect to Splunk Agent Observability."; Network App Impact "We couldn't verify Splunk
    Observability Cloud availability. Refresh the page or try again later." [verified 2026-12-07].
  - Multicloud Fabric: "We couldn't load the data for this page." with an "Opt-in early API access" button (a
    Meraki org setting change; never click).
- **Earlier Apps and Studio readings** (before the 2026-12-06 "unavailable" messages):
  - **Network App Impact** ("Powered by Splunk"): 37 services. "coreapi" was degraded with "No network signal" and no
    correlated hosts; "assistant-service" was healthy, network correlated, with eight hosts. Service links point to
    the lab's Splunk APM site (not followed) [verified 2026-10-01].
  - **Agent Observability:** project "PseudoCo Assistant", stream "MedAdvice": requests, tool and LLM failures,
    tokens, cost, signals, controls (observed, denied, steered, not triggered), and evaluator trends. The stream holds
    sensitive-content signal categories; read category summaries, do not open raw prompts on camera [verified
    2026-10-01].
  - **Agentic Security:** banner "Demo only. Agentic Security App is for demonstration purposes only and is not
    currently functional." It is about securing AI agents, not security operations [verified 2026-11-16].
  - **Studio** (`/agent-studio`): Agent and App entry points. App Quick starts: Golden Image Compliance, Unified
    Software and Advisory Attention, Connected Clients and VPN Sessions. Agent Quick starts: Meraki operations, Secure
    Access operations. The App prompt is a read-only text area (custom app prompts are not accepted here); Manage
    Applications showed "No applications yet". A Golden Image build produced a draft whose preview loaded, with
    "Install is not available for Apps yet" [verified 2026-10-02].
  - **Marketplace** (`/marketplace`): its listings are illustrative [verified 2026-10-02].

### Products

Each product opened from Cloud Control has its own file in `areas/`: `meraki.md`, `catalyst-center.md`,
`intersight.md`, `nexus-hyperfabric.md`, `nexus-dashboard.md`, `thousandeyes.md`, `security.md`, `splunk.md`, and
`collaboration-control-hub.md`. `INDEX.md` lists them with their sections.

## Real, staged, or empty

| Item | Status | Last verified | Notes |
|---|---|---|---|
| Scheduled faults (AP reboots, switch shutdown) | real, lab-made | 2026-12-06 | Workflows Run Monitoring: AP-Reboot on rule "Daily Run - Every 2h" (running at 22:04), Power on / Shutdown 9200 Switch about every 30 minutes; Meraki unreachable C9200-Access-1 20:44 to 20:55 and auto-resolved in Meraki and Cloud Control; CW9162-AP-2 unreachable 22:04, back 22:20; Data Fabric listed it Offline at 22:17; Catalyst Center AP Reboot Crash times advance |
| Action counts | live, lab churn | 2026-12-06 | Open 319, 115, then 132; Resolved 18,081 in 90 days |
| Bangalore BLR-Access1 action and its saved Catalyst Center analysis | real, saved; title, time and analysis regenerated by the lab | 2026-12-08 | Not stable: port up/up, 43,008 resets (Dec 6); down/down, 43,221, five recommendations (Dec 7 22:47); down/down, 42,668, four recommendations, new title (Dec 8). Same port and switch each time (A12, A52) |
| Action with ThousandEyes evidence for Mexico City | absent | 2026-12-07 | Search "MEXICO-UPLINK" no matches; the only ThousandEyes-sourced open action holds "Something went wrong" (rc2) |
| First-open action analyses | failing | 2026-12-07 | "Deep Network Model could not complete its DTA call. Please retry." at 22:49 on a new action, no request blocking (rc2) |
| Licensing Aironet overuse | real record, devices stale | 2026-12-06 | 85 APs, last contact by Mar 2026, not in Inventory |
| Canvas boards | real, permanent | 2026-12-06 | No Delete; new boards carry the user's full name |
| Webhook receiving (Workflows > Rules > Webhooks) | 1 test webhook now | 2026-12-06 | "No Webhooks found." on 2026-11-16 (capability present, none configured); a demo login's test webhook dated 11/21 on 2026-12-06 |
| Webhook automation rule | absent | 2026-12-06 | All 4 rules are Schedule (2026-11-16 and 2026-12-06) |
| Approval inbox (User Tasks) | empty | 2026-12-06 | Approvals and Prompts tabs, 0 tasks (2026-11-16); User Tasks 0 on 2026-12-06 |
| Request Approval step in workflows | absent in those read | 2026-09-24 | Documented (docs 2026-11-16); none of the workflows opened had one |
| "Agentic Workflows" catalog items (Quarantine User Login Remediation, Cisco Secure Access Remediation) | staged | 2026-11-16 | Validated and well described, but the steps opened are Sleep activities with no target; no runs in 30 days (L84); not rechecked |
| "Quarantine a Rogue Client" | staged (hypothesis: enforcement missing) | 2026-11-16 | Its "Quarantine the Rogue client" step only updates a variable; no apply-policy call seen. Still listed in the Workspace on 2026-12-06 |
| "Meraki Restrict Client BW - Webhook_Driven" (Exchange) | real, not installed | 2026-11-16 | Cisco Verified (partner authored and supported). Details page documents body fields, outcomes, release, and limits; showable without installing (L85) |
| "Remediate Webex Performance Degradation" | real write | 2026-09-24 | Changes Meraki traffic steering and posts to Webex with no approval step |
| Scheduled faults, earlier reading | real, lab-made | 2026-09-24 | "AP-Reboot" runs every 2 hours "to trigger device unrechability events"; "Power on 9200 Switch" and "Shutdown 9200 Switch" cycle a switch. Run Monitoring was still all scheduled runs on 2026-11-16 |
| Canvas keeping cross-product evidence | real | 2026-10-02 | ThousandEyes and SD-WAN cards on one saved board |
| Marketplace, Agentic Security app | staged ("Demo only") | 2026-12-06 (Marketplace), 2026-11-16 | |
| Studio | blocked ("couldn't verify your Studio permissions") | 2026-12-06 | App install absent on 2026-10-02 |
| Network App Impact, Agent Observability | unavailable | 2026-12-06 | Worked 2026-10-01 (A24) |
| Data Fabric uplink cards | "could not be loaded" | 2026-12-06 | Retry not clicked |
| Studio app install | absent | 2026-10-02 | "Install is not available for Apps yet" |

## Actions that change state

The tenant is shared: other demo users see every one of these. Agree in the interview which ones the job may use,
and log each in `logs/state_changes.md` with the real clock time.

- **Selecting an action starts its first-open analysis** if it has none (POST `.../message_sse`) and saves it into
  the shared action [verified 2026-12-06; docs S4]. The Actions tab, each of Open, Resolved, Dismissed, a product
  filter, and a search all auto-select their first row [verified 2026-12-06]. Do not select an unopened action at
  all, even with writes blocked: blocking its context update (`PATCH .../conversations/<id>/context`) may be what
  left two analyses failed (A13, hypothesis). Read titles from the list text and reach the one wanted as the first
  row of a narrow search. **"Reset all" in Actions auto-selects too** (2026-12-07 22:48:52: it selected a new
  "Unreachable device" action, whose first-open analysis then failed with the DTA error and is saved in the shared
  action; no request was blocked, so A13's blocking hypothesis is weaker) [verified 2026-12-07, rc2]. To change a
  search, type the new one over the old; never click Reset all in Actions.
- A request-blocking guard switched on before the page loads breaks sign-in (lands on `/login/request-access`);
  arm it only after the app has loaded, and again after returning from a cross-launch [verified 2026-12-06].
- **Selectors with side effects:** a "Default" substring matched the action card "Default HTTP Alert Rule 2.0"
  [verified 2026-09-24]; `getByText("ThousandEyes")` last match hit an action card's product tag, and
  `button[aria-label*=ser]` matched a suggested-prompt chip and sent it [verified 2026-12-06]. Match by role and
  exact name. Deny list for takes: suggested-prompt chips, Review actions, Try again, Create Canvas, Generate report,
  Add Cluster, Run Instant Test, Snapshot, Set Target Version, Sync policies, Delete thread, Clear history,
  De-register, Reject, View Optimization, Launch terminal, Opt-in early API access, Create Token.
- **Every Assistant prompt** creates or extends a shared thread; threads can be deleted only from Thread options
  [verified 2026-12-06]. A follow-up inside an action extends that action's shared conversation.
- **Canvas:** "+ New" creates a permanent board (no Delete); Collaborate in Canvas opened a board titled after an
  earlier version of the action title and did not add a row to the Canvas list (199 before and after) [verified
  2026-12-06]. Share copies a live invite link; joiners become editors [verified 2026-09-24; editor role docs].
  Generate summary opens a report modal with Download as PDF; whether it saves is unknown [verified 2026-09-24].
  2026-12-07: Generate summary failed 3 of 3 ("Bad Gateway"); "+ New" made a board auto-named with the demo login's
  full name [verified 2026-12-07].
- **Action follow-ups (2026-12-07):** each send, failed or not, is saved into the shared action's conversation;
  ours left two "Something went wrong" turns and one decline in "Repeated Access Point Connectivity and Interface
  Down Issues on BLR-Access1 Switch". Removing the Deep Network Model chip lasts one send [verified 2026-12-07].
- **Data Fabric Search chips** run a search on click (one click 2026-12-07; nothing visible saved;
  server-side job retention unknown). Agree each click in the interview [verified 2026-12-07].
- **Notifications:** opening the bell panel clears the red dot for the shared login [verified 2026-12-06].
- **Inventory:** "Clear history" under Recent searches wipes the shared login's history; Generate report [verified
  2026-12-06].
- **Help:** Open Support Case opens a sign-in popup; Record Screen and Upload File open a screen-capture prompt and
  a file picker that can hang the shared Chrome (not clicked) [verified 2026-12-06].
- **Workflows:** Save, Exchange Install, rule toggles; Workflows Agent answers carry Run and Install buttons
  [verified 2026-11-16]. This login has no Run control at all [verified 2026-12-06]. **Studio:** a Quick start Build
  creates a draft app [verified 2026-10-02]. **Token Management:** Create Token [verified 2026-12-06].
- **Collaboration Control Hub (more):** Add device, Add workspace, report generation, every Download [verified
  2026-12-06].
- **Profile Theme** is an account setting for the shared login: changed System to Dark at 20:25 on 2026-12-06;
  set it back to System at the end of the job [verified 2026-12-06]. Earlier: on 2026-11-16 it was "System" and the
  app caches its resolved theme; pinning the theme in the job instead of changing the account avoids the change
  [verified 2026-11-16].
- **Inventory AI search:** each search may land in the shared Recent searches list; the 2026-12-08 takes sent the
  same query four times [verified 2026-12-08].
- **2026-12-08 takes (all logged):** two Reasoning threads and three two-agent threads (retakes after an incomplete
  answer and an answer with no ThousandEyes alert for Mexico City); the Reasoning mode set back to Default after
  [verified 2026-12-08].
- **Earlier state-change readings:** opening an action also posts notifications, and its analysis took 35 s to 2 min
  40 s [verified 2026-09-24]. A selector for the "Default" mode button matched the Home action card "Default HTTP
  Alert Rule 2.0" by substring and opened it, which started an analysis [verified 2026-09-24]. Collaborate in Canvas
  created a board titled after the action [verified 2026-09-24]. Share copies a live invite link ("Invite link
  copied to clipboard.") [verified 2026-09-24]. Workflows: Run (for logins that have it), Save, Exchange Install, and
  rule on/off toggles; Workflows Agent answers carry Run and Install buttons: never click them [verified
  2026-11-16]. Studio: in the Golden Image preview, "Edit policy" reported "Policy applied" and started a refresh
  [verified 2026-10-02].

## Agent probe results

Probe each agent the story needs, in a new thread, before building on it (L9). Template:
`toolkit/job-template/research/AGENT_PROBE.md`. Full tables are in the cloud-control-pitch job's agent probe
notes and explorer reports.

**2026-12-06, Assistant, Default mode** (one question per new thread):

| Agent | Prompt (short) | Result | Completion line |
|---|---|---|---|
| Inventory Agent | Which of my Catalyst switches have critical security advisories? | data: the two BLR-C3850 switches, 7 critical / 94 high | 18 s |
| Inventory Agent | Which devices in my inventory are non-compliant, and why? | partial: "no compliance status field"; 44 assets with a critical advisory; incomplete-evidence note | 28 s |
| Network Platform + ThousandEyes (two agents, in parallel) | For the Mexico City site, check Meraki device status and ThousandEyes test alerts, and summarize both. | data twice (19:48, 20:03): Meraki "5 unreachable-device alerts affecting Catalyst APs", health 93/100 "fair"; ThousandEyes 2 active alerts incl. MEXICO-UPLINK-PUBLIC-Inet; "The tools don't show whether the unreachable APs are related to the uplink packet loss." Wording differs per run; cards show a 5-hour time offset | 50 s (about 70 to 76 s to settled cards) |
| Network Platform Agent (licensing) | Which licenses have a negative balance? / naming Catalyst Center and PseudoCo | no data: needs a Meraki org selected; then "no records" | 9 to 18 s |

Product agents' rows (Meraki, ThousandEyes, Firewall, Intersight, Hyperfabric, Catalyst Center, Nexus Dashboard) are in
their `areas/` files.

- **Changed since 2026-09-24:** ThousandEyes, Firewall, Intersight and Hyperfabric agents answer; the Nexus
  Dashboard Agent still errors. The failed-agent tell is now the wording ("internal error", "failed lookup"), not a
  `<1s` chip (failures showed 13 to 22 s) [verified 2026-12-06].
- Partial-data footer: "Note: One data lookup did not complete during this request, so the answer above is based on
  incomplete evidence." [verified 2026-12-06].
- **Stuck UI:** after some answers the Stop button stays and the next send clears the box but creates no thread
  (probes 2, 4, 9, and one Hyperfabric send). Reload before each question and check the address changes to
  `/home/assistant/<id>` (A11) [verified 2026-12-06]. A stray "Response started" line can render inside finished
  answers.
- **AI access-check outage, 21:37 to at least 22:20** (A21, open; builder probes from fresh tabs at 21:57, 22:17,
  and 22:20 after signing out and back in all failed in about 3 s, so not one tab and not a stale session;
  likely service or tenant side, not verified). The job then treated the AI as down for the night and deferred every
  AI step to a later AI session. Details: every AI request in Canvas, Assistant (Default and
  Reasoning), an action follow-up, and (21:55, an explorer's log entry) the top-bar Assistant side panel opened from
  Nexus Dashboard failed in about 3 s with "I couldn't load your available tools right now because the access check
  didn't complete. No tools were loaded, so I can't answer this yet"; the Agents list and @ picker said "No agents are
  available.", Workflows "Could not load items. Try again.", Prompts "Unable to load the Prompt Library."; reload did
  not help; a fresh tab failed the same way at 21:57. On reload a saved failure shows only "Something went wrong"
  [verified 2026-12-06]. Notes given to the cloud-control-pitch job name access-check failures as a known issue (refresh,
  then escalate).
- **Reasoning mode:** no live run tonight (both tries hit the outage). A saved Reasoning board shows 1m 54s, a
  DeepAgent card, "Investigation limitations (3)", "Analysis status: Partial" [verified 2026-12-06]. Plan review
  ("You review the proposed plan before the investigation begins", S5) not seen [absent 2026-12-06 and 2026-09-24].
- **Product-side AI (2026-12-06):** Studio said it could not verify permissions (22:19, 22:22). Meraki, ThousandEyes,
  Collaboration Control Hub, and Catalyst Center results are in their `areas/` files.

**2026-12-07, Assistant and Canvas** (one question per new thread; full tables in the cloud-control-pitch job's
agent probe notes):

| Agent | Prompt (short) | Result | Completion line |
|---|---|---|---|
| Inventory Agent (Default) | Which of my Catalyst switches have critical security advisories? | data: the two BLR-C3850 switches, 7 critical / 94 high; UAI card | 19 s (10:27) |
| none listed (Reasoning) | the same | data: the same, plus "8 Catalyst Center-managed switches at the Bangalore site", a recommendation, a scope note; DeepAgent card "Analysis status Complete", "Investigation limitations (1)" | "0 agents used, 10s"; under 37 s wall (10:28) |
| Network Platform (Canvas) | Mexico City health score | data: "92 (Fair), up 1 point", "last 2 hours"; bar-chart card added | 32 s (12:50) |
| Action composer, Deep Network Model + Workflows | interface and AP status on BLR-Access1 | error: "Deep Network Model could not complete its DTA call. Please retry." | none (12:54, 13:03) |
| Action composer, Workflows only | interface status on BLR-Access1 | declined: "the tools I have here only cover Meraki and Security-Sdwan" | none; about 18 s (13:39) |

- Never narrate the agent count: Reasoning said "0 agents used" while it searched inventory [verified 2026-12-07].
- The Agents list has no "Meraki Agent": the documented "@Meraki Agent and @ThousandEyes Agent" (S5) cannot be typed
  as written; Meraki answers come from Network Platform (likely) [verified 2026-12-07].
- Not asked in the 2026-12-07 day sessions: the two-agent Mexico City question, the Firewall, ThousandEyes and Nexus
  Dashboard agents, Inventory AI search, product-side AI (Meraki "Summarize this", ThousandEyes Summarize Event). The
  two-agent question and Inventory AI search were asked that evening (below).

**2026-12-07 evening (rc2, 22:38 to 22:56) and 2026-12-08 takes:**

| Agent | Prompt (short) | Result | Completion line |
|---|---|---|---|
| Network Platform + ThousandEyes, auto-routed | For the Mexico City site, check Meraki device status and ThousandEyes test alerts, and summarize both. | data, both halves; ends with the "One data lookup did not complete ... incomplete evidence" note. Meraki half is an org-wide 12-hour alert summary (unreachable-device alerts across Mexico City and Forde, no per-site count), health 90/100; ThousandEyes: two Minor active alerts incl. MEXICO-UPLINK-PUBLIC-Inet "Packet loss ≥ 10%" | "5 steps completed, 2 agents used, 50s"; 56 s wall, 71 s settled (22:38) |
| the same, agents picked with "@" | the same | data, same facts, no incomplete-evidence note; one card (Network Platform); the answer names a test after a person's email address | "3 steps completed, 2 agents used, 42s"; 48 s wall, 63 s settled (22:43) |
| the same, "@" (2026-12-08 take, third try) | the same | data: Meraki "There were 10 unreachable-device alerts ... The results don't say how many of the 10 are in Mexico City."; ThousandEyes MEXICO-UPLINK-PUBLIC-Inet packet-loss alert active since Dec 5. The first try had no ThousandEyes alert for Mexico City | "4 steps completed, 2 agents used, 42s" |
| none listed (Reasoning) | Which of my Catalyst switches have critical security advisories? | data: "2 of your 8 Catalyst switches", the BLR-C3850 pair, "managed through Catalyst Center", plan a software upgrade; DeepAgent card, Investigation limitations (1), "Analysis status: Complete" | "3 steps completed, 0 agents used, 9s"; 32 s wall (22:54) |
| none listed (Reasoning, 2026-12-08 take, second try) | the same | data: "2 of your 9 Catalyst switches (Bangalore site)", "Both switches are managed through Catalyst Center", "plan IOS-XE upgrades"; Investigation limitations: "Only advisory counts from the inventory summary were used. Individual advisory IDs were not retrieved, and only the Bangalore site was covered."; **Analysis status "Partial"**. A clarifying question came first and expired. The first try was incomplete (a Meraki two-organization lookup) | "3 steps completed, 0 agents used, 11s"; about 2 min 20 s of waiting with the card |
| Deep Network Model (action first open) | auto-started by Reset all on "Unreachable device" (C9200-Access-1) | error: "Deep Network Model could not complete its DTA call. Please retry." / "Internal Server Error" | none (22:48 to 22:49) |

- The two-agent answer's headline can overstate its body ("Meraki shows unreachable devices" over an alert summary
  with no per-site count): narrate the body, as recent alerts [verified 2026-12-07 and 2026-12-08].
- The Reasoning answer's switch scope, status (Complete or Partial) and limitation wording change between runs;
  read the card on the take [verified 2026-12-07 and 2026-12-08].
- No access-check wording all evening (A21 stayed clear) [verified 2026-12-07].

**2026-09-24, Assistant, Default mode** (one question per new thread; failures retried about 8 minutes later):

| Agent | Result | Time chip |
|---|---|---|
| Network Platform Agent (Meraki) | data | 24 to 46 s |
| ThousandEyes Agent | error, "tools are not available for this query category"; retry failed | <1 s |
| SD-WAN Agent | error, "returning an error for tunnel health and BFD session queries"; retry failed | <1 s |
| Nexus Dashboard Agent | error, "not accessible in this session" | <1 s |
| Intersight Agent | error; offered other tools | 1 s |
| Splunk Agent | error, "currently unavailable in this session" | <1 s |
| Firewall Agent | error, "availability error for this query category" | <1 s |
| Secure Access Agent (Beta), Hyperfabric Agent | error inside a multi-agent question | <1 s |

- The 2026-09-24 tell for a failed agent was a `<1s` or `1s` time chip (changed by 2026-12-06, below). Some error
  replies say they are "relaying this feedback to our development team"; keep those off camera.
- Reasoning mode reached ThousandEyes data once in rehearsal (1 min 52 s), then failed during recording (17 s)
  [verified 2026-09-24].
- A Reasoning run in a canvas showed no plan-review step, and the documented "Plan Review Required / Revise / Approve
  Plan" panel was not seen anywhere [absent 2026-09-24]. That run's answer had no "Investigation limitations"
  section; one other saved card ("Network & Datacenter Bottleneck Report") did have one [verified 2026-09-24].

**2026-10-02:** a broad Mexico City request across Meraki and ThousandEyes looped on a Meraki organization question
and was stopped. A narrower prompt naming the PseudoCo organization completed in 57 s (Network Platform Agent,
21 s). A ThousandEyes follow-up completed in 1 min 48 s, but its generated Mean Latency and Mean Packet Loss cards
showed `NaN` labels instead of a plot. Narrow questions with the organization named worked better.

**2026-11-16:** "What Splunk integrations are connected to this tenant?" ran the Splunk Cloud Platform Agent and
answered in about 20 s (answers varied run to run, L4). A question about Exchange workflows started by a webhook ran
the Workflows Agent (Beta label shown) in 29 to 38 s. That agent lists catalog items and quotes docs, but it could
not return workflow definitions (trigger, inputs, steps); the Workflows editor is the source (L86). A thread saved
earlier that day was gone by evening (L100).

## Slow steps

| Step | Time | Last verified |
|---|---|---|
| Assistant reload to a clean page | about 10 s (17 s once) | 2026-12-06 |
| Single-agent Assistant answer | 15 to 47 s on the completion line; 26 to 50 s wall clock | 2026-12-06 |
| Two-agent Assistant answer | 50 s on the completion line; about 70 to 76 s to settled cards | 2026-12-06 |
| Reasoning answer in the Assistant (narrow question) | 10 s on the completion line; under 37 s to the full answer | 2026-12-07 |
| Two-agent answer, agents picked with "@" | 42 s on the completion line; 48 s wall; 63 s settled (rc2) | 2026-12-07 |
| Reasoning answer when a clarifying question appears and expires | about 2 min 20 s of waiting; the completion line still says 11 s | 2026-12-08 |
| Assistant health-score answer (Network Platform) | 31 s on the completion line; 36 s wall; 51 s settled (rc2) | 2026-12-07 |
| Inventory AI search, seven-word query | 2,666 to 2,998 ms; the AI line appears at about 3 s | 2026-12-08 |
| Canvas answer to the card | 32 s on the completion line; about 34 s wall | 2026-12-07 |
| Canvas Generate summary to its failure | about 55 to 57 s, then "Bad Gateway" | 2026-12-07 |
| Plus menu Workflows list to its failure | about 50 s | 2026-12-07 |
| Data Fabric Search chip to settled results | about 9 s | 2026-12-07 |
| Clarifying-question card timeout if ignored | about 2 min | 2026-12-06 |
| Reasoning answer in a canvas (saved) | 1 min 54 s; 1 min 20 s to 5 min 10 s on 2026-09-24 | 2026-12-06 |
| Action list plus auto-selected saved analysis | about 10 s; analysis on first open 35 s to 2 min 40 s (2026-09-24) | 2026-12-06 |
| Collaborate in Canvas | 3.2 s to the board, about 11.6 s settled (15 to 17 s on 2026-09-24) | 2026-12-06 |
| Canvas list; open a board; "+ New" | about 9 s; 12 to 15 s; under 3 s | 2026-12-06 |
| Inventory page; table view; drawer | 2.1 to 11 s; 1.8 to 7 s; 7.6 to 8.1 s at 19:3x, 1.1 to 1.8 s at 22:0x | 2026-12-06 |
| Inventory "Show devices"; Source filter | about 5.5 s; about 6 s | 2026-12-06 |
| Inventory AI search | 0.5 to 2.7 s | 2026-12-06 |
| Licensing page; record detail | about 2 s; 6.5 s | 2026-12-06 |
| Identity pages; ISE Health Dashboard | 20 to 22 s (28 s on a second Dashboard load); 26 s (pre-load) | 2026-12-06 |
| Data Fabric; Network-to-App Intelligence | 17 s; 12 s | 2026-12-06 |
| Identity pages; Admin Console | 16 to 26 s; 17 s | 2026-12-06 |
| Notifications panel | about 4.5 s | 2026-12-06 |
| Workflows Workspace; editor; Run Monitoring | 12.6 s; 12.8 s; skeleton rows about 40 s | 2026-12-06 |
| Exchange | about 6 s | 2026-11-16 |
| Default Assistant question | 14 s to 2 min 30 s; one follow-up took 4 min | 2026-09-24 |
| Generate summary (when it worked) | 12 to 22 s | 2026-09-24 |
| Topology, Inventory, Workflows pages | 11 to 16 s | 2026-09-24 |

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
- **Auto-selecting Actions** (Actions that change state), **including "Reset all"** in Actions: it cleared a search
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
  Security Agent Workforce (BETA), Hyperfabric Multi-Site, non-US regions ("Generally Available in the United States
  only", S1), anything tagged Controlled Availability (Catalyst Center 3.3.1, S1).
- A generated root-cause label is not verified causality.
- A Studio-reported build result (for example "61 passing tests") is the product's claim, not a check we ran.
- On the contested point, say "start with the Cisco products you already run" and "every product you connect adds
  context". Also leave out, or keep on screen with its label: Cloud Control Studio third-party connections and
  autonomous agents.

## Documented, not seen in this tenant

Docs are the cloud-control-pitch job's sources (S-numbers, fetched 2026-12-06, page dates in brackets) unless marked.

- Inventory "AI Insights" status type with "Ask assistant" on each insight; asset "Issues" tab; suggested searches
  such as "Show assets with critical PSIRTS"; saved searches [S3, "Updated December 4, 2026"]. All absent on
  2026-12-06 (two explorers).
- Reasoning "Plan review" [S5, "Updated November 19, 2026"]; not seen on 2026-09-24 or 2026-12-06.
- Inventory sync every 5 minutes for Nexus Dashboard, Hyperfabric, ISE; every 60 minutes for Meraki, Catalyst
  Center, ThousandEyes and others; assets removed after 3 days of inactivity [S3].
- Help > TAC Support > Open Support Case, optionally with visited pages [S2]: in the tenant it opens a sign-in
  popup, so the form was not seen. Audit Log exists (not showable); the AI training preference is admin-managed and
  greyed, its state unclear [S5, S9; verified 2026-12-06].
- Licensing "Purchases and transactions" and expiration views [S6]: the tab is disabled on the one record opened,
  and no expiration column or filter exists [verified 2026-12-06].
- Running a workflow: this login has no Run control; run details need roles it lacks [verified 2026-12-06].
- Workflows webhooks, rules, Request Approval, limits [docs 2026-11-16, Workflows page "Updated November 6, 2026"
  (S11); the earlier map's date "2026-10-27" was wrong, per the cloud-control-pitch job's research comparison].
  Workflows agent "is in beta, and it supports Default only" [S5].
- **Workflows webhooks, in detail** (Cloud Control Workflows documentation, page "Updated November 6, 2026"; quotes and
  URLs are in the `splunk-ccc-remediation` job's sources) [docs 2026-11-16]:
  - Workflows > Rules > Webhooks > New webhook gives a Webhook ID, API key, and URL. POST to it with the
    `x-automate-api-key` header (preferred) or an `api_key` query parameter; it answers 202 with no body. Limits: 30
    webhooks per organization, 10 triggers per minute per event, 5,000 per day, 1 MB payload, 60-minute maximum run.
    Webhook API keys expire after one year by default.
  - A Webhook rule checks headers or body values (ALL, ANY, or Advanced) and maps the request body to one string
    workflow input; one webhook can start several workflows.
  - Request Approval pauses a run for approvers chosen by role or email, with a minimum number of approvals. If the
    request expires, the run resumes, so the workflow must branch on the answer.
  - Availability: "Generally Available in the United States only". The Workflows agent in AI Canvas is beta.
    Workflows are not supported in Reasoning mode.

## Not yet explored

As of 2026-12-06, about 23:40, after the sixth explorer wave of the cloud-control-pitch job's census. That job closed
the product rows as covered at 23:09 and Identity after its last wave; only the AI rows stayed open. These are the
sub-pages not reached (each product's own list is in its `areas/` file):

- **AI steps:** covered on 2026-12-07 by four AI sessions and rc2 (see Agent probe results); the two-agent
  question and Inventory AI search were run that evening and recorded on 2026-12-08. Still not reached: the
  Reasoning-mode plus menu (Skills), the Nexus Dashboard Agent, Reasoning on a canvas, Canvas Share, a
  Meraki-scoped action follow-up, a retry of a failed first-open action analysis, Data Fabric chips other than the
  one approved, Splunk ES and ITSI from the product-menu submenu.
- Identity Users (people and emails), Posture and Compliance views, application and agent detail pages; Admin
  Console Tenants, Domains, Identity Providers (tenant administration, skipped); Workflows Exchange recheck.
- Any write path that needs a role this demo login does not have (webhook, rule, run) [2026-11-16, 2026-12-06].
- Still open from the 2026-11-16 list: Models, IQ, whether Reasoning mode fixes the SD-WAN agent error, and whether
  ISE containment actions are available in Cloud Control Workflows (a Cisco ISE target exists; ISE actions are
  documented only in another product's catalog).
