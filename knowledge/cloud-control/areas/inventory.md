# Cisco Cloud Control: Inventory area (insight cards, table view, AI search, asset drawer)

- **Last verified:** 2026-12-08 (one later reading, 2026-12-21, below). Opened from the top bar Inventory (`/inventory`). Moved out of `../PLATFORM_MAP.md`
  on 2026-12-09 with no fact changed. The main file keeps navigation, the other shell pages, and every cross-page
  section (state changes, slow steps, traps); its header explains the labels, the name tags (rc1, rc2, rehearsal,
  take), and the A-numbers and S-numbers. The rules for every fact are in `knowledge/README.md`.

## What lives where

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
- **2026-12-21 (about 17:50 EST):** 1,604 assets, ThousandEyes the largest source at 951 (1,515 and 948 on 2026-12-06);
  advisories 115 assets (46 critical, 94 high, 18 medium), offline 833 (812 ThousandEyes), anomalies 154 (61 Nexus
  Dashboard, 51 ThousandEyes, 17 SDWAN). Table > Filters > Source > ThousandEyes also returns devices owned by other
  sources (MexicoCity-Campus-Edge1 and Edge2, Miami-Edge, Buenos-Aires-Edge: Warning, Reachable), then many unreachable
  agents. The sort order stays after "Clear All" [verified 2026-12-21].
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
