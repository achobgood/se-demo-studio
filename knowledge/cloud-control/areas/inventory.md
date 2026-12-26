# Cisco Cloud Control: Inventory area (insight cards, table view, AI search, asset drawer)

- **Last verified:** 2026-12-08 (one later reading, 2026-12-21, below). Opened from the top bar Inventory (`/inventory`). One asset, its drawer,
  and AI search are in `inventory-assets.md`; `history.md` explains the name tags (rc1, rc2, rehearsal, take), A-numbers
  and S-numbers. The rules for every fact are in `knowledge/README.md`.
- **Level:** Filmed 2026-12-08: insight cards > the card for devices past the end of security support > its first switch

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

|---|---|---|
|---|---|---|

- **Earlier Inventory readings:** insight cards for security advisories, active anomalies, non-compliant assets,
  stale telemetry, missing version tracking, and management-source offline read 87, 78, 40, 66, 40, and 5 on
  2026-10-02. "Search with AI using natural language" returned 12 Mexico City assets in about 5 s [verified
  2026-09-24]. Opening "Non-Compliant Assets at Risk" filtered the table, but some rows read Partial or missing
  rather than Non Compliant; the filter's meaning was not established [verified 2026-10-02]. Page load about 11 s
  [verified 2026-09-24].
