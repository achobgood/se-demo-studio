# Cisco Cloud Control: Nexus Hyperfabric, pages beyond Fabrics and Assertions

- **Last verified:** 2026-12-08. Each fact keeps its own date.
- **Level:** Mapped
- What every job needs is in `../PLATFORM_MAP.md`; signing in again, the top bar, and menus are in `navigation.md`. Name tags (rc1, rc2, rehearsal, take), A-numbers, and
  S-numbers are explained in `history.md`.

## What lives where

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
