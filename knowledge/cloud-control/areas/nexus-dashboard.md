# Cisco Cloud Control: Nexus Dashboard area

- **Last verified:** 2026-12-08. Opened inside the Cloud Control shell from the top bar (Nexus Dashboard,
  or the "+2" overflow) or the product menu (Products > Nexus Dashboard). Navigation and cross-launch timing are in `../PLATFORM_MAP.md`, the
  Assistant in `home.md`; the main file's header explains the labels, the name tags (rc1, rc2, rehearsal, take), and the
  A-numbers and S-numbers. The rules for every fact are in `knowledge/README.md`.

## Navigation

- The side nav has Clusters and Fabrics only. **Launch in Nexus Dashboard** leaves for a raw lab address: never
  click it (shell cross-launch table). **Add Cluster** is tenant administration [verified 2026-12-06].

## What lives where

- **Clusters:** "7 total", 0 Critical, 0 Major; 19 nodes; Cloud connectivity 7 Reachable; rows RTP-ND2, SJC-ND2,
  **SNG-ND-AI (listed twice)**, RTP-ND-AI, LON-ND1, LON-ND2 (3 nodes), all Healthy and Reachable [verified
  2026-12-06, 19:4x and 21:11]. **Add Cluster** is a state change. **Changed:** 5 clusters and 13 nodes on
  2026-10-01. **2026-12-07, one reading 12:56 (AI session):** reached through grid > Products > Nexus Dashboard in 15 s
  (no top-bar button on that build): "6 total", 0 Critical, 0 Major; Nodes 16; Cloud connectivity 6 Reachable;
  SJC-ND2, LON-ND1, RTP-ND-AI, SNG-ND-AI, RTP-ND2, LON-ND2, all Healthy and Reachable; **SNG-ND-AI listed once**
  (A14 likely changed). Fabrics and switch totals not re-read [verified 2026-12-07]. **2026-12-07 22:3x (rc1):**
  product menu > Nexus Dashboard 3.1 s; Clusters 6 total, Nodes 16, Cloud connectivity 6 Reachable (SJC-ND2, LON-ND1,
  RTP-ND-AI, SNG-ND-AI, RTP-ND2, LON-ND2); the 2026-12-08 take showed the same view. "Add Cluster" is visible:
  never click [verified 2026-12-07 and 2026-12-08].
- **Fabrics** (about 3 s): "18 total", 10 Critical, 4 Major; Switches 86, 20 Critical, 6 Major; License tier 18
  Compliant; Telemetry 15 Enabled, 3 Disabled; rows include rtp-aci2, rtp-nxos1, sjc-aci2, sjc-nxos1, sng-ai1,
  sng-ai1-fe, rtp-ai1-fe, all "premier" [verified 2026-12-06]. **Changed:** 13 fabrics, 58 switches on 2026-10-01.
- **Duplicate registration:** SNG-ND-AI appears twice here and in Intersight Targets (one connected claim, one older
  unclaimed record); RTP-ND1 (unclaimed) is in Intersight only. So Fabrics lists sng-ai1 and sng-ai1-fe twice with
  different health (page 1 warnings only, page 2 sng-ai1 3 critical); without the copies there are 16 fabrics and
  76 switches, and 76 is exactly Inventory's Nexus Dashboard count (A14, both true, likely). Never
  narrate 18 or 86 as unique counts, and never film Fabrics page 1 and page 2 side by side [verified 2026-12-06].
  **Changed 2026-12-07 22:3x (rc1):** Fabrics **16 total** (9 Critical, 5 Major), Switches **72** (19 Critical, 8
  Major), Telemetry 3 Disabled / 13 Enabled; lon-aci2 is on page 2. With SNG-ND-AI listed once, the duplicate is
  gone; still narrate no fabric or switch total [verified 2026-12-07].
- **Cluster Detail Panel** (click a cluster name; opens on the right in the same tab, look only) [verified
  2026-12-06, 21:51 to 22:11]: Active advisories (N) with a Critical / Major / Warning strip and rows of fabric,
  affected switches, severity; Recent anomalies (N) as cards (anomaly code, severity, category, age); General
  information (Status, Nodes, Fabrics, Switches); Nodes; Fabrics with switch counts; footer **Launch in Nexus
  Dashboard**.

| Cluster | Active advisories | Recent anomalies | General information |
|---|---|---|---|
| RTP-ND2 | 7 (1 Critical on rtp-nxos1, 3 Major, 3 Warning) | 60 (flow drops, endpoint and service traffic scores, interface utilization Critical, rogue endpoint IP, MAC moves, microbursts) | 3 nodes, 4 fabrics, 16 switches |
| SJC-ND2 | 1 Critical (sjc-nxos1) | 70 (same families) | 3 nodes, 3 fabrics, 14 switches |
| SNG-ND-AI (both rows identical) | 2 Critical (sng-ai1, sng-ai1-fe) | 44, led by **GPU_UTILIZATION_THRESHOLD_EXCEEDED Critical x24** and NETWORK_CONGESTION_INDICATION Critical x4 | 3 nodes, 4 fabrics, 20 switches (each fabric listed twice) |
| RTP-ND-AI | 9 (3 Critical, 6 Major) | 0 (two readings) | 3 nodes, 3 fabrics, 18 switches |
| LON-ND1 | 6 (2 Major, 4 Warning on lon-aci1 APICs) | 0 (two readings) | 1 node, 1 fabric, 4 switches |
| **LON-ND2** | **1 Critical: lon-nxos1 (Leaf1, Leaf2, Spine1, Spine2)** | **52, led by BGP_PEER_CONNECTION_DOWN Critical x4 (8 and 3 days ago)**, then traffic scores, flow drops, interface utilization Critical x4 | 3 nodes, 3 fabrics, 14 switches |

  - **The panel fills in pieces:** at 22:10 LON-ND2 read "No active advisories / Recent anomalies (0)" one second
    after the click, and 16 s later still "Fabrics 0, Switches 0" above a list of 3 fabrics. Wait at least 10 s and
    check General information before filming or narrating a zero.
  - Advisory and anomaly rows were not clicked (unknown whether they open detail).
- **Second reading, 23:19 to 23:31:** LON-ND2 panel first data at 3.1 s, steady by 19.7 s; **Recent
  anomalies (84)** (52 at 21:52), still led by the four BGP_PEER_CONNECTION_DOWN Critical cards; General information
  Nodes 3, Fabrics 3 (lon-aci2 6, lon-core 4, lon-nxos1 4), Switches 14. Fabrics cards: 8 Critical, 5 Major fabrics;
  17 Critical, 8 Major switches (10 / 4 and 20 / 6 at 21:53). **Numbers move within the hour: read every one live
  before the take** (A41, closed as a framing rule).
- **LON-ND2 is no longer led by BGP.** 2026-12-07 22:3x (rc1): Active advisories (1), Critical, lon-nxos1; Recent
  anomalies (72) led by INTERFACE_UTILIZATION_HIGH_THRESHOLD Critical; the four BGP_PEER_CONNECTION_DOWN cards had
  fallen to about 33rd (the same at +10 s and +20 s). Rehearsal 23:4x: anomalies (103), same lead. 2026-12-08 take:
  "Active advisories (1)", "Recent anomalies (354)". Name BGP only at lon-aci2, where it still leads [verified].
- **Two-pass load and a counts bug (A53):** the LON-ND2 panel first renders "Active advisories (0)", "Recent
  anomalies (0)", "No fabrics found for this cluster", and fills about 10 s later. With Recent anomalies collapsed,
  General information reads "Fabrics 0, Switches 0" and the header "Fabrics (0)" while the list under it names
  lon-nxos1 (4), lon-core (2), lon-aci2 (6). Read the panel twice, 10 s apart; never film the counts block, the
  "Fabrics (0)" header, or the panel before it fills [verified 2026-12-07 23:44, rehearsal]. No recorded frame on
  2026-12-08 shows that lon-aci2 belongs to LON-ND2, so the video names lon-aci2 as "the fabric", not "one of its
  fabrics" (the cloud-control-pitch job's final claim check).
- **Dead ends:** advisory rows, anomaly cards, node rows and the fabric rows inside a panel do nothing when clicked
  (DOM check: no link, no pointer). The only controls are the close X, the section headers, and Launch. Advisory
  names (which advisory) are shown nowhere in this view [verified 2026-12-06, 23:20].
- **Fabric detail panel** (click a fabric name on Fabrics; 10.4 to 15.2 s to settle): Health summary (C / M / W),
  Active anomalies (N), General information, Switches (names only, not clickable), Telemetry, License tier, Launch.
  All 18 read 23:23 to 23:29. **lon-aci2: 2 Critical, 45 anomalies with the four BGP_PEER_CONNECTION_DOWN Critical
  cards on top**: the fabric that owns LON-ND2's BGP anomalies. lon-nxos1: 0 Critical, 2 Major, 39 anomalies (1
  Critical with 23 at 21:53), while the LON-ND2 panel still lists lon-nxos1 as a **Critical advisory**: an advisory
  and switch health are different measures (A42, open; never present them as the same thing). sng-ai1 (page 2 copy)
  2 Critical, 36 anomalies with GPU_UTILIZATION_THRESHOLD_EXCEEDED Critical x20; the page 1 copy shows the same 36
  anomalies at 0 / 0 / 6 (A14) [verified 2026-12-06].
- **Expand all** on Fabrics (view only) lists every switch row with its status (lon-aci2: Leaf1 and Leaf2 Critical;
  lon-nxos1: Leaf1 and Leaf2 Major). Core fabrics list unnamed switches and have telemetry disabled (the 3
  "Disabled", likely). ACI switch names repeat across fabrics ("Leaf1"): check the panel's Fabric name after a click
  [verified 2026-12-06, 23:21 to 23:22].
- **Switch detail panel** (new: click a switch row after Expand all; 6.4 to 9.9 s): severity chip, Health summary,
  Recent anomalies, General information (Fabric, Role, IP address, Uptime, Model, Serial number, Firmware). Read for
  LON-NXOS1-Leaf1 (Major, 7 anomalies, 81 days, N9K-C93180YC-FX3, 10.6(4)), RTP-NXOS1-Leaf1 (Critical, 10.6(2)),
  SNG-AI1-Leaf1 (26 anomalies incl. GPU utilization Critical x10, N9K-C9332D-GX2B, 10.6(2)), lon-aci1 Leaf1
  (Critical, no active anomalies, 16.1(4h)). Firmware drift (10.6(4) vs 10.6(2)) shows only per switch. lon-aci2's
  switch panels were not read (a hang at 23:32). Blur IP and serial [verified 2026-12-06, 23:22 to 23:31].
  **lon-aci2 Leaf1, read 2026-12-07 and recorded 2026-12-08:** Expand all is covered by an open fabric slideout
  (close it first, "Close fabric details"); lon-aci2's Leaf1 is the last "Leaf1" in the list. Panel: Critical,
  Recent anomalies (34 rc1, 49 rehearsal, 176 on the take), General information: Fabric name lon-aci2, Role Leaf,
  Uptime 49 days, Model N9K-C93180YC-FX3, Firmware version 16.2(3g); collapse Recent anomalies to bring General
  information up. No hang. The lon-aci2 fabric panel: Health summary 2 Critical, Active anomalies 40 (rc1), 55
  (rehearsal), 195 (take), the four BGP_PEER_CONNECTION_DOWN cards on top every time [verified 2026-12-07 and
  2026-12-08]. Never click "Launch in Nexus Dashboard".
- The side nav has only Clusters and Fabrics: no separate anomalies, advisories, or conformance page in this view
  [verified 2026-12-06].
- **LON-ND2 is connected:** Healthy and Reachable here (21:51, 22:10) and Connected in Intersight (22:13); the
  Intersight "Target LON-ND2 is disconnected" alarm is from Oct 1 claim time (A9, closed both true).
- **Launch in Nexus Dashboard** has three depths, all raw lab addresses (not the token cross-launch other products
  use): cluster root, fabric (`/manage?fabricName=`), switch (`/inventory?fabricAndSwitch=`). Never loaded; never
  click on camera (Cross-launch behavior) [verified 2026-12-06, address shapes, `window.open` stubbed]. The Nexus
  Dashboard Agent could not be asked tonight (21:55 and 22:03 both hit the A21 access-check error before any agent
  ran).
- **2026-10-01:** Clusters showed 5 clusters and 13 nodes (RTP, SJC, SNG, LON); Fabrics loaded 13 fabrics and 58
  switches after starting at zero totals and skeleton rows [verified 2026-10-01].

## Real, staged, or empty

| Item | Status | Last verified | Notes |
|---|---|---|---|
| Nexus Dashboard advisories and anomalies (Cluster Detail Panel) | real, live | 2026-12-08 | LON-ND2 BGP peer down 8 and 3 days ago (2026-12-06), since overtaken by interface utilization in LON-ND2's list (rc1, rehearsal) but still on top in lon-aci2 (rc1 and the 2026-12-08 take); SNG-ND-AI GPU utilization |

## Actions that change state

The tenant is shared: other demo users see every one of these. Agree in the interview which ones the job may
use, and log each in `logs/state_changes.md` with the real clock time.

- **Nexus Dashboard:** Add Cluster; Launch in Nexus Dashboard opens a raw lab address in a new tab [verified
  2026-12-06].

## Agent probe results

Probe each agent the story needs, in a new thread, before building on it (L9). Shell-level probes and the
probe template are in `../PLATFORM_MAP.md`.

**2026-12-06, Assistant, Default mode** (one question per new thread):

| Agent | Prompt (short) | Result | Completion line |
|---|---|---|---|
| Nexus Dashboard Agent | Are any switches in my Nexus Dashboard fabrics unhealthy? | error twice: "failed on all six Nexus Dashboard clusters ... internal error" | 13 to 22 s |
| Nexus Dashboard Agent (top-bar side panel) | Which fabrics in the LON-ND2 Nexus Dashboard cluster have critical anomalies right now? | 21:55 and 22:03: access-check error before any agent ran (A21), not the agent's own error | about 2 s |

## Slow steps

| Step | Time | Last verified |
|---|---|---|
| Nexus Dashboard LON-ND2 panel from empty to filled | about 10 s | 2026-12-07 |
| Nexus Dashboard Fabrics; fabric panel; switch panel; LON-ND2 panel steady | 3 s; 10.4 to 15.2 s; 6.4 to 9.9 s; 19.7 s | 2026-12-06 |
| Nexus Dashboard Clusters; Fabrics | 3.4 to 5 s (stable by 13 s); 1 to 3 s | 2026-12-06 |
| Nexus Dashboard Cluster Detail Panel; fabric panel | wait at least 10 s (fills in pieces); 12 s | 2026-12-06 |

## Traps

- **Clickable-looking dead ends:** Nexus Dashboard advisory rows, anomaly cards, and a fabric panel's switch list do
  nothing on click. On camera, click fabric names and switch rows only [verified 2026-12-06].
- **Panels that fill in late:** Nexus Dashboard Cluster Detail Panel shows zeros for seconds (see Products)
  [verified 2026-12-06].
- **The LON-ND2 panel starts empty** and then shows "Fabrics 0, Switches 0" over a populated list (A53): wait,
  read twice, then film [verified 2026-12-07].

## Evidence that is easy to overstate

Planning notes for storyboards and claim checks. Do not copy these "X is not Y" lines into narration (L98).

- Numbers move within the hour (A41: read live); lon-nxos1 is a "Critical" advisory while its switches are
  Major and Healthy (A42) [verified 2026-12-06].
- 18 fabrics and 86 switches vs 16 and 76 without the duplicate SNG-ND-AI (A14) [verified 2026-12-06].
- The Nexus Dashboard Agent's "six clusters" matches the six distinct names in a 7-row Clusters list (SNG-ND-AI
  twice) [verified 2026-12-06]; Intersight lists 8 Nexus Dashboard targets (A14).
- lon-aci2 is one of LON-ND2's fabrics only in the panel's Fabrics list (2026-12-06 reading), which the Fabrics side
  nav does not show; say "the fabric lon-aci2" unless that list is in frame [verified 2026-12-06 and 2026-12-08].
- A healthy controller cluster is not the same as a healthy managed fabric (planning note; not narration, L98).

## Documented, not seen in this tenant

- Connecting Nexus Dashboard 4.x "through Intersight"; Add Cluster from Nexus Dashboard in Cloud Control [S1]. In
  the tenant, Intersight Targets lists 8 Nexus Dashboard targets [verified 2026-12-06].

## Not yet explored

- Nexus Dashboard: lon-aci2's switch panels and most other switch panels (a hang at 23:32), advisory names (not shown
  in this view), its own UI (raw lab addresses).
