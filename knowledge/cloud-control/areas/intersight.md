# Cisco Cloud Control: Intersight area

- **Last verified:** 2026-12-07. Opened from the product menu (Products > Intersight) in the same tab, or from a
  Cloud Control Inventory drawer's "View in Intersight" (new tab). Signing in again is in `navigation.md`, cross-launch
  timing in `cross-launch.md`, the Assistant in `home-assistant.md`; `history.md` explains the name tags (rc1, rc2,
  rehearsal, take), A-numbers and S-numbers. The rules for every fact are in `knowledge/README.md`.
- **Product:** Intersight
- **Family:** data center
- **Level:** Mapped

## Navigation

- The product menu reopens Intersight on the last page used; plan the first click, or use the Inventory deep
  link [verified 2026-12-06].
- **Tenant-administration pages:** System > Targets (Claim Target, Edit, Delete; "Claimed By" emails), Account
  Details (account ID and access links), and Settings (Keys and OAuth2 Tokens, deliberately not opened). Never on
  camera; see Traps [verified 2026-12-06].

## What lives where

- Sidebar: Dashboards; Operate (Servers, Chassis, Unified Edge, Fabric Interconnects, Nutanix Clusters, Storage,
  Virtualization, Integrated Systems); Configure (Profiles, Templates, Policies, Pools, Alarm Rules, Power Groups,
  Workloads, Custom HCL); Analyze (Explorer); Automate (Workflows, Tasks, Data Types, Environment Variables,
  Schedules); System (Targets, Locations, Tags, Software Repository, Account Details, Access Details, Settings)
  [verified 2026-12-06].
- **Servers:** "80 results"; Health Critical 1 / Healthy 79; HCL Incomplete 40, Not Evaluated 8; legend clicks
  filter the table; 17 s from the menu to a settled table [verified 2026-12-06]. **Changed:** 53 servers, all
  healthy, on 2026-10-01.
- **sng-ai1-srv5** (Health widget Critical, 1 result; detail 7.8 s): UCSC-C240-M7SX, License Tier Advantage,
  Standalone, firmware 6.0(1.250192), HCL Not Listed, Contract Active to May 20, 2028, Singapore.
  - General: **Alarms 2 Critical, "EquipmentFruMissing", Dec 6, 2026 7:01 PM, "FRU missing -
    sng-ai1-srv5/server-1/fanmodule-4/fan-2"** and the same for fan-1; Advisories 2 (CIMC argument injection CVEs,
    UEFI Shell Secure Boot bypass) [verified 2026-12-06]. Whether the lab re-raises this alarm daily is unknown.
  - **Inventory > Fan Modules:** 1, 2, 3, 5, 6 (each 2 fans, OK); **Fan Module 4 is absent**. Also GPUs (2), 16
    DIMMs, PSU 1 and 2 [verified 2026-12-06]. Open Fan Modules by its group row (aria-label "Fan Modules").
  - **UCS Server Profile:** sng-ai1-ucs-worker-5, Status OK, template sng-ai1-ucs-worker-template, **Template Sync
    Status OK**, 11 policies (firmware policy sng-c240-m7-firmware-policy), Errors/Warnings 0 [verified 2026-12-06].
  - **HCL:** Not Listed; Adapter Compliance Not Listed "Incompatible component firmware and driver for one or more
    components."; two NVIDIA L40S rows "Incompatible Component Model" [verified 2026-12-06].
  - **Metrics:** 0 results at every interval tried (Environmental Last 1 Hour and Last 24 Hours, Network Last 3
    Days); the interval field works when clicked by mouse position (blocked for an earlier explorer); Errors "Good
    news! No errors were found." [verified 2026-12-06, 22:57 to 22:59]. Metrics cannot back a demo moment.
  - **No end-of-support data:** Lifecycle "N/A", Last Date of Support "-" [verified 2026-12-06, 22:5x].
  - Alarms read again at 22:59 and 23:02: both still Active [verified 2026-12-06].
  - Actions menu: "Launch IMC" (enabled, opens the device UI; not clicked), "View Last Diagnostic Report" disabled.
- **Reached from Cloud Control Inventory:** the sng-ai1-srv5 drawer's **"View in Intersight"** opens a **new browser
  tab** in 2.2 s, directly on the server's General page inside the Cloud Control shell, no sign-in (settled within
  about 20 s). Cloud Control shows the server as Health "Non-compliant", 2 high advisories, and an Asset Hierarchy
  of one row (no fan modules), so the fan fault is visible only after the jump. Same server: Cloud Control
  "Non-compliant" vs Intersight "Critical" (A29, open; likely different health sources) [verified
  2026-12-06, 23:00 to 23:02].
- **The product menu reopens Intersight on the last page used**; at 22:38 that was System > Targets, whose "Claimed
  By" column shows email addresses. Plan the first click, or use the Inventory deep link [verified 2026-12-06].
- **Bell > Alarms drawer** (inside Intersight): 7 active, Critical 6, Warning 1: the two FRU alarms; NetApp capacity
  warning; Nutanix "Admin user password has expired" (ntx-rtp-pc, Nov 20); NetApp cluster certificate expired (Oct
  2); **"Target LON-ND2 is disconnected from Intersight."** (Oct 1); a power supply alarm on rtp-ai1-pod4 switch-B
  (Sep 21) [verified 2026-12-06]. Acknowledge and suppress are state changes.
- **2026-12-07 (AI session, 12:41 to 12:42):** the menu landed on Operate > Servers in about 20 s: 80 results, **Health
  Healthy 80** (was Critical 1). Bell > Alarms tabs Active, Acknowledged, Suppressed, Cleared: **Active 4** (Critical
  3, Warning 1: NetApp capacity warning, Nutanix "Admin user password has expired", NetApp "The cluster certificate
  has expired.", "Power supply rtp-ai1-pod4/switch-B/psu-1 is shutdown"); the LON-ND2 alarm is no longer Active (not
  traced); Cleared 124; Suppressed 0; **Acknowledged 12**, including both sng-ai1-srv5 "FRU missing" fan-module alarms,
  acknowledged Dec 7, 2026 10:09 by another user (A47). The Acknowledged tab's "Acknowledge By" column
  shows another person's email: never film it. Other users of the shared tenant acknowledge alarms, so any
  Intersight beat is re-read before a take [verified 2026-12-07]. The Fan Modules inventory was not re-read.
- **Other sections:** Chassis 1 (rtp-ai1-pod4-1, Healthy); Fabric Interconnects 2 (FI-A Healthy, **FI-B Critical**,
  UCS-FI-6536); Unified Edge 7 Healthy; Nutanix 3 clusters (ntx-rtp-pc Critical); Storage 1 NetApp AFF-A900;
  Profiles: UCS Server Profiles 71 (OK 62, Not Assigned 9); Policies 242; Explorer 0 explorations; Workflows: My 0,
  Sample and All 66 system workflows (OS install, HyperFlex, bare metal; none safe to run on shared hardware)
  [verified 2026-12-06]. Opened at 22:48 to 22:56: Virtualization (6 Nutanix VMs, AHV), Integrated Systems (empty),
  Templates (UCS Server Profile Templates 25, Sync OK 21), Pools 7, Alarm Rules 0, Power Groups 0, Workloads 1
  definition (a Map View tab not opened: check it against the no-Topology rule), Custom HCL empty, Tasks 446, Data
  Types 502, Environment Variables 0, Schedules 31 (Failed 4, Suspended 4), Locations 7 (street addresses: redact),
  Tags 1, Software Repository empty, Account Details (account ID and access links: never film). Settings > Keys and
  OAuth2 Tokens were deliberately not opened [verified 2026-12-06].
- **Dashboards:** tabs Power & Energy, FI Metrics, Servers Metrics, Storage, Fabric Interconnects, Servers, Nutanix,
  Unified Edge, Advisories. Advisories: 8 unread (End of Life 4, Security 4), 48 servers affected. Tab labels did
  not match text locators [verified 2026-12-06].
- **System > Targets:** 70 targets; Critical 1 (**LON-ND2**), Connected 68, Unclaimed 2 (SNG-ND-AI and RTP-ND1);
  **8 Cisco Nexus Dashboard targets**; "Claimed By" column shows email addresses (redact) [verified 2026-12-06].
  LON-ND2: a 3-node Nexus Dashboard, **Health Critical but Status Connected**, claimed Oct 1 5:51 AM, its one alarm
  raised 5:52 AM and never cleared (A9, one reading; most likely a stale claim-time alarm: hypothesis).
  Claim Target, Edit, Delete are tenant administration.
- **Servers on 2026-10-01:** 53 servers, all labeled healthy, while HCL, profile, and support facets still held
  incomplete or not-evaluated states. An informational tour had to be dismissed first [verified 2026-10-01].

## Real, staged, or empty

| Item | Status | Last verified | Notes |
|---|---|---|---|
| Intersight sng-ai1-srv5 fan module 4 missing | real alarm and inventory gap | 2026-12-06 | Alarm raised Dec 6 7:01 PM |
| Intersight "Target LON-ND2 is disconnected" | stale alarm from Oct 1 claim time | 2026-12-06 | Target Connected; Cloud Control Healthy and Reachable (A9 closed) |
| Intersight Explorer explorations, server Metrics last hour | empty | 2026-12-06 | |

## Actions that change state

The tenant is shared: other demo users see every one of these. Agree in the interview which ones the job may
use, and log each in `logs/state_changes.md` with the real clock time.

- **Intersight:** "Got it" on the deprecation notice (per-user flag); alarm acknowledge and suppress; Add Widget;
  workflow Execute; Claim Target, Edit, Delete (administration) [verified 2026-12-06].

## Agent probe results

Probe each agent the story needs, in a new thread, before building on it (L9). Shell-level probes and the
probe template are in `agents.md`.

**2026-12-06, Assistant, Default mode** (one question per new thread):

| Agent | Prompt (short) | Result | Completion line |
|---|---|---|---|
| Intersight Agent | Which Intersight servers have critical alarms, and what are those alarms? | data matching the UI: sng-ai1-srv5, both FRU alarms, probable cause, recommended actions, scope note "limited to server-level alarms" | 21 s |

**2026-12-07, Assistant** (one question per new thread):

| Agent | Prompt (short) | Result | Completion line |
|---|---|---|---|
| Intersight | Which Intersight servers have critical alarms? | data, none: "No Intersight servers have critical alarms right now"; checks only unacknowledged, unsuppressed alarms (A47) | 17 s (10:18), 18 s (12:39) |

## Slow steps

| Step | Time | Last verified |
|---|---|---|
| Intersight from the menu to a settled server table; server detail | 10 to 17 s; 7.8 s | 2026-12-06 |
| Intersight from the Inventory drawer "View in Intersight" | 2.2 s to a new tab on the server page | 2026-12-06 |
| Intersight Targets from the menu | 26 s (reopened on the last page used) | 2026-12-06 |

## Traps

- **Pages full of real people:** Targets "Claimed By" (a real Cisco person's address on most rows) [verified
  2026-12-06]; the Alarms Acknowledged tab's "Acknowledge By" column [verified 2026-12-07].
- **First-visit modal:** the deprecation notice's "Got it" sits inside a user-guide iframe (a per-user flag)
  [verified 2026-12-06]. On 2026-10-01 its "Got it" did not match a text selector and was clicked at its
  screenshot location [verified 2026-10-01].
- Page text included inactive dialogs (session expiry, licensing) while the screen showed a tour over the server
  table. Use screenshots for visual claims and page text for exact labels [verified 2026-10-01].
- **Click quirks:** list items covered by wrapper elements (Fan Modules row, Metrics time picker, "Reset All"
  needs its test id); Dashboards tab labels do not match text locators [verified 2026-12-06].

## Evidence that is easy to overstate

Planning notes for storyboards and claim checks. Do not copy these "X is not Y" lines into narration (L98).

- Intersight "Target LON-ND2 is disconnected" vs Connected and Healthy everywhere (A9, closed: stale alarm).
- sng-ai1-srv5: Cloud Control Health "Non-compliant" vs Intersight "Critical" (A29); Cloud Control's drawer does not
  show the missing fan module.
- A healthy server is not the same as accepted HCL, supported lifecycle, or a consistent profile (planning note;
  not narration, L98).

## Not yet explored

- Settings children; the Workloads Map View tab (check it against any no-Topology rule); the Fan Modules
  inventory after the 2026-12-07 acknowledgement [as of 2026-12-07].
