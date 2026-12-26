# Cisco Cloud Control: Nexus Dashboard area

- **Last verified:** 2026-12-08. Opened inside the Cloud Control shell from the top bar (Nexus Dashboard,
  or the "+2" overflow) or the product menu (Products > Nexus Dashboard). Signing in again is in `navigation.md`, cross-launch
  timing in `cross-launch.md`, the Assistant in `home-assistant.md`; `history.md` explains the name tags (rc1, rc2,
  rehearsal, take), A-numbers and S-numbers. The rules for every fact are in `knowledge/README.md`.
- **More on this product:** `nexus-dashboard-panels.md`
- **Product:** Nexus Dashboard
- **Also called:** ND
- **Family:** data center
- **Level:** Filmed 2026-12-08: side nav Clusters > one cluster's panel; then Fabrics > one fabric > close its panel > Expand all > one switch

## Navigation

- The side nav has Clusters and Fabrics only. **Launch in Nexus Dashboard** leaves for a raw lab address: never
  click it (`cross-launch.md`). **Add Cluster** is tenant administration [verified 2026-12-06].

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
- The side nav has only Clusters and Fabrics: no separate anomalies, advisories, or conformance page in this view
  [verified 2026-12-06].
- **LON-ND2 is connected:** Healthy and Reachable here (21:51, 22:10) and Connected in Intersight (22:13); the
  Intersight "Target LON-ND2 is disconnected" alarm is from Oct 1 claim time (A9, closed both true).
- **Launch in Nexus Dashboard** has three depths, all raw lab addresses (not the token cross-launch other products
  use): cluster root, fabric (`/manage?fabricName=`), switch (`/inventory?fabricAndSwitch=`). Never loaded; never
  click on camera (`cross-launch.md`) [verified 2026-12-06, address shapes, `window.open` stubbed]. The Nexus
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
probe template are in `agents.md`.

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
- **Panels that fill in late:** Nexus Dashboard Cluster Detail Panel shows zeros for seconds (see `nexus-dashboard-panels.md`)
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

- Nexus Dashboard: most switch panels (lon-aci2's Leaf1 was read on 2026-12-07, in `nexus-dashboard-panels.md`) (a hang at 23:32), advisory names (not shown
  in this view), its own UI (raw lab addresses).
