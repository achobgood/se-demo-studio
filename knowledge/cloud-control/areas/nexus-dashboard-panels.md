# Cisco Cloud Control: Nexus Dashboard, cluster, fabric, and switch panels

- **Last verified:** 2026-12-08. Each fact keeps its own date.
- **Level:** Filmed 2026-12-08: a fabric's anomaly list > one switch's panel
- What every job needs is in `../PLATFORM_MAP.md`; signing in again, the top bar, and menus are in `navigation.md`. Name tags (rc1, rc2, rehearsal, take), A-numbers, and
  S-numbers are explained in `history.md`.

## What lives where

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
