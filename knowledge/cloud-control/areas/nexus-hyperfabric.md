# Cisco Cloud Control: Nexus Hyperfabric area

- **Last verified:** 2026-12-08. Opened from the product menu (Products > Nexus Hyperfabric) in the same
  tab, or from a Cloud Control Inventory drawer's "View in Nexus Hyperfabric" (new tab). Navigation and cross-launch timing are in `../PLATFORM_MAP.md`, the
  Assistant in `home.md`; the main file's header explains the labels, the name tags (rc1, rc2, rehearsal, take), and the
  A-numbers and S-numbers. The rules for every fact are in `knowledge/README.md`.

## Navigation

- From inside Hyperfabric the product menu once rendered only its search field: go Home first, then open it
  [verified 2026-12-06].
- **Entitlement page:** Subscriptions (left rail) shows "12 Needed for compliance" in red; it reads as a
  compliance claim on camera (Traps) [verified 2026-12-06].

## What lives where

- **Fabrics** (7 to 14 s): org PseudoCo, 3 fabrics, each "Created by automation", Essentials, 2 HF6100-32D spines +
  2 HF6100-60L4D leaves: **lon-hf** (London, "Pending changes", red spine and leaf groups), **rtp-hf** (no pending
  changes), **sng-hf** ("Pending changes"). Left rail: PseudoCo, Multi-Site ("No data found"), Fabrics, Inventory
  (12 devices bound, all Connected), Subscriptions ("No subscriptions found"), Notifications (1 default policy)
  [verified 2026-12-06]. Never commit or discard pending changes.
- Fabric tabs: Summary, Bill of materials, Insights, On-site, Software management, Multi-Site. Summary has a fabric
  diagram panel titled **"Topology"** (Spine Tier, Leaf Tier, Discovered devices): off limits this job, not opened
  [verified 2026-12-06]. A ">_" console icon in the header (not clicked).
- **Assertions** (Summary > left list "Assertions"; default filter Status Critical or Warning, **Latch state
  Latched**) [verified 2026-12-06]:
  - **lon-hf** ("Assertions 6", read 20:4x): Device 3 warnings (leaf2 "No traffic is observed on one or more
    configured logical networks"); Port 12 (**6 critical**: spine Ethernet1_1 and 1_2 "Port pluggable ID does not
    match with the expected fabric/host link", Expected QSFP-H40G-CU1M, Observed UNKNOWN_PID; leaf Ethernet1_32
    Expected QSFP-H40G-CU1M, Observed QSFP-H40G-CU0-5M; "Port link is unexpectedly up" on unused ports). All Nov 19,
    2026 05:03 to 05:05 PM, Latched. Read again at 22:25 (19.4 s to load) and at 22:43, 22:58 and 23:05: identical
    rows. With the Latched chip removed (22:47, 22:58) one more unlatched row appears (Device 4); the removal does
    not persist on the next visit.
  - **What "Latched" means** (the "Latched & unlatched" control next to the filter chips is an explanation popover,
    not a toggle): "Latched assertions count toward overall health." "Unlatched assertions are monitored but do not
    count toward overall health. New assertions start unlatched." [verified 2026-12-06, 22:25]. So lon-hf's 6 critical
    port rows count in its current health, and the row dates are when each was raised. This contradicts the
    Hyperfabric Agent's "No Hyperfabric fabric has failed assertions" (20:4x): A5, closed as a real
    conflict: never pair the page with the Hyperfabric Agent (agent recheck deferred, AI down). The row "..." force
    latch / unlatch is a state change.
  - **rtp-hf** (21:13): Device 5 warnings; Port 14 warnings ("Port link is unexpectedly up"; "Port configuration
    mismatch for observed VLAN" with "View expected VLANs"); 0 critical. All Nov 19.
  - **sng-hf** (21:14): Device 6 warnings; Port 10 warnings (one Dec 02); **Network 1: sng-hf-leaf1 "External BGP
    peer is not established", VRF Vrf1**.
  - Insights tab, last hour: "No results / No data found" on lon-hf and rtp-hf.
- **Reached from Cloud Control Inventory** (22:58 to 23:03): the card "Active network anomalies need investigation"
  (146 assets, chip "8 Nexus Hyperfabric") > **Show devices** (about 10 s) > Filters > Field "Source" > Value "Nexus
  Hyperfabric" > Apply Filter: "1-8 of 8"; **lon-hf's four switches Major**, the other fabrics' switches Minor, and
  **lon-hf-leaf1 Unreachable** (last collected 9:09 PM). The lon-hf-leaf1 drawer: General and Asset Hierarchy only (no
  "Interfaces & ports" for Hyperfabric switches, so a port mismatch is not visible in Cloud Control), Health Major,
  Reachability Unreachable, software named "SONiC.202405c..." where Hyperfabric says "20260217" (do not show both in
  one beat). The product menu jump took 4.1 s (about 15 s the first time), Fabrics > lon-hf 2.4 s, Assertions 3.5 s,
  and Hyperfabric Home back to Cloud Control Home 11.5 s [verified 2026-12-06]. Hyperfabric Inventory says
  lon-hf-leaf1 **Connected**, and lon-hf On-site says "Management port does not have network connectivity"
  (A32, closed below).
- **"View in Nexus Hyperfabric"** (23:20 to 23:24): Inventory card **"Devices reported offline by their management
  source"** > Show devices (1.7 s) > **lon-hf-leaf1** (Major, Unreachable, Source Nexus Hyperfabric) > drawer (its
  Topology preview is expanded by default: off limits, do not dwell) > **View in Nexus Hyperfabric** opens a **new
  tab in 6.2 s on the lon-hf-leaf1 switch page**, Cloud Control top bar kept: "lon-hf-leaf1" with a red **Critical**
  badge, port face plate with **port 32 red**, ports 3, 4, 30 amber. This page has no Topology panel. Monitor >
  **Assertions 1** (1.4 s): **Ethernet1_32 "Port pluggable ID does not match with the expected fabric/host link",
  Expected QSFP-H40G-CU1M, Observed QSFP-H40G-CU0-5M** (critical, latched). **Pluggable statistics:** Ethernet1_31
  QSFP-H40G-CU1M, Ethernet1_32 QSFP-H40G-CU0-5M (a 0.5 m cable where the design says 1 m). Information >
  **Management port: "Port status Down"**, the same IP as the Cloud Control drawer: this is why Cloud Control says
  Unreachable (A32, closed both true; never narrate leaf1 as down). On-site: leaf1's management-port task
  shows an error; an installer task "Insert pluggable at Ethernet1_32 on lon-hf-leaf1 ... Connect QSFP-H40G-CU1M".
  Configure items (Port configurations, Cabling, ...) not opened. Close the new tab after a take [verified
  2026-12-06].
  **Re-read 2026-12-07 (rc1, rehearsal) and recorded 2026-12-08:** the same page ("lon-hf-leaf1" Critical, port 32
  red, ports 3, 4, 30 amber) and the same Ethernet1_32 row (raised Nov 19, 2026 05:03:15 PM). The Assertions link
  reads "Assertions 1" and an exact text match fails: click it by position (2.4 s); the port table is below the
  fold. The Assertions list also holds three "Port link is unexpectedly up" rows (1_3, 1_4, 1_30): frame only the
  Ethernet1_32 row [verified 2026-12-07 and 2026-12-08]. **No 2026-12-08 frame shows the management port reading
  ("Port status Down", A32)**; the job cut the narration that relied on it. Re-read it before relying on it.
- **lon-hf Bill of materials** (4.7 s): BOM calculations last updated Jul 01, 2026; **Assembly list**: every switch
  "Deployed" with "Additional parts required"; lon-hf-leaf1 "Optics for assigned ports: Ethernet1_31
  QSFP-H40G-CU1M Deployed, **Ethernet1_32 QSFP-H40G-CU1M Needed**"; lon-hf-spine1 Ethernet1_1 and 1_2 QSFP-H40G-CU1M
  **Needed**, plus PSUs and fans Needed (the design calls for exhaust-airflow parts while On-site reports intake
  parts present: both true; rtp-hf and sng-hf carry the same spine airflow "Needed" lines, so it is lab-wide setup:
  never narrate airflow, A36 closed). The same optic the Assertions page expects is the one marked Needed
  [verified 2026-12-06, 22:50]. Estimate ID requests: "No data found".
- **On-site:** installer checklist, 20 tasks; task 7 "Insert pluggable at Ethernet1_1 on lon-hf-spine1 ... Expected
  pluggable not detected ... Connect QSFP-H40G-CU1M"; "Active users" shows initials (redact). Breaks and fixes: one
  task per fabric, "Fix connection at Ethernet1_30" on lon-hf, rtp-hf and sng-hf, matching the "Port link is
  unexpectedly up" rows [verified 2026-12-06].
- **Insights:** Event viewer last hour "No data found"; Utilization: Switches 4 of 64, cabling 4 of 6,000; State
  comparison empty; Historical "Add your first folder" (adding is a state change) [verified 2026-12-06].
- **Software management:** lon-hf and sng-hf 20260217, rtp-hf 20260724, every switch "Software is up to date"; the
  badge's hover reads "Running 20260217" (or 20260724), and Monitored switches says "No devices found to upgrade".
  "Up to date" means no software change pending, not the newest release (A15, both true, likely).
  **"Set Target Version" starts a software change and reboot: never click** [verified 2026-12-06].
- **Fabric Multi-Site tab** (lon-hf): All details, Border gateways, BGP peering, VNI extensions "No configuration
  found"; its Assertions "No data found" [verified 2026-12-06].
- **Subscriptions > Usage by product:** "12 Needed for compliance" (red); each PID Total 0, Used 6, Needed 6; Usage
  by fabric shows Premier and Essentials tiers. Lab has no subscriptions redeemed: say "shows what the fabric
  consumes", not "out of compliance" [verified 2026-12-06].
- **rtp-hf and sng-hf** (23:25 to 23:31): **lon-hf is the only fabric with an optics problem** (rtp-hf has no optics
  in its BOM; sng-hf has all eight QSFP-100G-CU1M Deployed). rtp-hf Insights > Event viewer "Last month": 74 results,
  cloud connect and disconnect pairs; **rtp-hf Insights > Historical** has a default folder with live port charts
  (about 60 to 70 Mb/s in on a leaf port): a ready telemetry visual inside the portal. State comparison is two empty
  cards with no pickers on every fabric. Multi-Site empty on all three [verified 2026-12-06].
- **Notifications** (Cloud Control bell): 12 Hyperfabric "BGP peer ... on switch ..." entries 22:51 to 22:58 that
  do not say up or down, while lon-hf Assertions Network shows no failures (A35, open; not reread after
  23:05: the 23:31 attempt hit the hang) [verified 2026-12-06].
- The Summary page puts the Topology panel above the Assertions list: scroll past it or skip Summary. All three
  Chrome hangs that touched lon-hf Assertions (21:15, 22:26, and a 22:39 command) began there; at 22:39 the step
  that never finished was a Playwright screenshot, so the hypothesis is the screenshot on a page with the Topology
  panel, not the page itself.

## Real, staged, or empty

| Item | Status | Last verified | Notes |
|---|---|---|---|
| Hyperfabric assertions | latched, so counted in current health (page explanation, 22:25); raised Nov 19 (one Dec 02) | 2026-12-06 | Insights shows no failed assertions in the last hour; the agent reported none (A5, closed as a real conflict) |
| Hyperfabric Multi-Site, Subscriptions | empty (Subscriptions: none redeemed, so "12 Needed for compliance") | 2026-12-06 | |

## Actions that change state

The tenant is shared: other demo users see every one of these. Agree in the interview which ones the job may
use, and log each in `logs/state_changes.md` with the real clock time.

- **Hyperfabric:** Set Target Version (software change and reboot); committing pending changes; On-site task
  checkboxes and "Sharable link" [verified 2026-12-06].
- **Hyperfabric (more):** the Assertions row "..." force latch / unlatch [verified 2026-12-06].

## Agent probe results

Probe each agent the story needs, in a new thread, before building on it (L9). Shell-level probes and the
probe template are in `../PLATFORM_MAP.md`.

**2026-12-06, Assistant, Default mode** (one question per new thread):

| Agent | Prompt (short) | Result | Completion line |
|---|---|---|---|
| Nexus Hyperfabric Agent | Which Nexus Hyperfabric fabrics have failed assertions? | data, disagrees with the Assertions page: "No Hyperfabric fabric has failed assertions" (0 failed port assertions), "sng-hf-leaf1 ... 1 BGP peer is not established", warnings on lon-hf and rtp-hf switches (A5) | 15 s |

**2026-12-07, Assistant** (one question per new thread):

| Agent | Prompt (short) | Result | Completion line |
|---|---|---|---|
| Hyperfabric | Does the lon-hf fabric ... have any failed assertions? | data, disagrees with the page: "no failed assertions", "Warnings are not failures.", "current state only" (A5) | 14 s (10:58) |

## Slow steps

| Step | Time | Last verified |
|---|---|---|
| Hyperfabric Fabrics; fabric Summary; Assertions | 4.1 to 14 s (first jump slowest); 2.4 to 7.6 s; 3.5 to 6 s (19.4 s at 22:25) | 2026-12-06 |
| Hyperfabric Home back to Cloud Control Home | 11.5 s | 2026-12-06 |
| Inventory drawer "View in Nexus Hyperfabric" to the switch page; switch Assertions | 6.2 s (new tab); 1.4 s | 2026-12-06 |

## Traps

- **Subscriptions on screen:** "12 Needed for compliance" reads as a licensing or compliance claim; the lab has
  no subscriptions redeemed [verified 2026-12-06].
- **Click quirks:** the left rail and the fabric tabs both say "Multi-Site" and "Inventory" [verified
  2026-12-06].

## Evidence that is easy to overstate

Planning notes for storyboards and claim checks. Do not copy these "X is not Y" lines into narration (L98).

- Hyperfabric Agent "no failed assertions" vs lon-hf's 6 latched critical port rows, unchanged in five readings to
  23:05, which the page says count toward health; Cloud Control also rates lon-hf's switches Major (A5, closed as a
  real conflict: never pair them).
- lon-hf-leaf1 Unreachable in Cloud Control vs Connected in Hyperfabric Inventory (A32, closed both true: the
  management port is Down, data ports up; never narrate leaf1 as down).
- Hyperfabric "12 Needed for compliance" is a lab with no subscriptions redeemed, not a customer story.
- "Software is up to date" on two fabrics with different versions: it means no change pending (A15, both true).

## Not yet explored

- Notifications beyond the first screen (A35), the switch page Configure items, State comparison data (no
  pickers), available target versions (docs check) [as of 2026-12-06].
