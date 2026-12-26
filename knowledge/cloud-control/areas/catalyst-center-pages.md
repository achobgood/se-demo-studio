# Cisco Cloud Control: Catalyst Center, page by page

- **Last verified:** 2026-12-08. Each fact keeps its own date.
- **Level:** Filmed 2026-12-08: the switch's Device 360 and its open interface issue
- What every job needs is in `../PLATFORM_MAP.md`; signing in again, the top bar, and menus are in `navigation.md`. Name tags (rc1, rc2, rehearsal, take), A-numbers, and
  S-numbers are explained in `history.md`.

## What lives where

- Left menu opens fly-outs on **hover** (hover the row, then click the visible item by exact text). User menu
  "SecOps". A large ThousandEyes upsell card ("11 DNA Advantage Licenses = 11 ThousandEyes Tests", "Set up
  ThousandEyes") covers the top of Health [verified 2026-12-06].
- **Assurance > Dashboards > Health** (Global/India, 24 hours): Network Devices **57% Healthy of 14** (Core 2/2,
  Distribution 0/2 red, Access 5/5, WLC 1/1, Access Point 0/4 red); Wired Clients 67% (3), **Wireless Clients 0%**
  (3, Active 1); Top 10 Issue Types: P1 "Fabric Border node internet is unavailable", P3 AP Reboot Crash (7 issues,
  4 devices), P3 AP Flap (3) [verified 2026-12-06].
- **Assurance > Issues and Events** (8.5 s): P1 1, P3 10, AI-Driven 0, Total Open 11; Most Impacted Location
  Bangalore. AP Reboot Crash last time moved from 8:47 PM to 8:59 PM within minutes (live) [verified 2026-12-06].
- **P1 issue:** group (7.3 s) > instance (9 s): Status Open; INSIGHTS "Internet service on Fabric Border
  'BLR-Border2...' ... is unavailable on Local Control Plane 'BLR-Distribution2...' since default route is lost.";
  Problem Details "2 session(s) down" (IOT down on BLR-Border1 and -Border2; Corp and Guest up) [verified
  2026-12-06].
- **Suggested Actions (5)**, "Preview All": 1 "Check the LISP Pub-Sub sessions on the Fabric Border", 2 "Verify the
  default-etrs is available on the CP", 3 "Verify LISP database on default Border", 4 "Verify if configuration is
  compliant on the device.", 5 contact Cisco TAC. **Run** on 1 returned "Success" in about 8 s with live output of
  three show commands from BLR-Border2 (LISP sessions 2 of 2 established) [verified 2026-12-06]. Run creates a
  command task on the device (read-only commands).
- **Provision > Inventory** (8.6 s): "Devices (14)" (BLR-Access1/2, Border1/2, C3850-Access1/2, Distribution1/2,
  IE4010, C9800-WLC, CW9178I-AP1 to AP4); work-item filters include Non Compliant, Outdated Software Image,
  Security Advisories. **Clicking a device name here hung the shared Chrome** (21:16), and at 23:02 the tab hung
  again a few seconds after this page loaded, **with no click** (a third hang at 23:03 was a tab left on the same
  inventory page). **Never use Provision > Inventory**; reach devices through Assurance [verified 2026-12-06].
- **Assurance > Health > Network tab** (about 11 s): Good 8, Fair 2, Poor 3, No data 1; the device table defaults to
  Poor; with **All**, 14 rows with Model and OS Version (BLR-C3850-Access1 and -Access2 WS-C3850-24P-E on **16.6.2**
  next to C9300s and the WLC on 26.01.1) [verified 2026-12-06, 22:58]. This is the safe path to a device 360.
- **Device 360, BLR-Access1** (click its name in that table; 15 to 23 s): C9300-48UN, 26.01.1, Reachable, uptime
  130 days; **Issues (1): P3 "Interface FiveGigabitEthernet1/0/1 (Interface description: Access Point) is flapping
  on network device ..."**, Dec 2 10:30 AM to Dec 6 10:00 PM. The same port as the Cloud Control Bangalore action.
  Event Viewer: 4,631 records, LINK:UPDOWN every 1 to 4 minutes, and "Configured from console by netadmin on vty1"
  every 4 minutes before the flaps (likely a lab script: A31; crop the Event Viewer). The table said health
  10 while the 360 said 8/10 in the same minute (A30): never narrate the score. Run Commands, Intelligent Packet
  Capture, Run New Path Trace are state changes; "View Device Details" likely leads to the Inventory page that hangs;
  a "Physical Neighbor Topology" section sits below Issues (off limits) [verified 2026-12-06].
  **Later readings:** the same P3 issue was open at 22:3x on 2026-12-07 (window to Dec 7 9:30 PM, score 10/10; rc1),
  at 00:22 on 2026-12-08 (score 8/10, window to Dec 7 11:30 PM; rehearsal), and on the 2026-12-08 take ("Issues
  (1)", P3, Dec 2 10:30 AM to Dec 8 2:30 PM, "is flapping on network device BLR-Access1...") [verified]. The window
  end and score move; narrate neither. "Physical Neighbor Topology" is both a nav label and the heading under
  Issues: frame the Issues card above it. "Run Commands" is a state change [verified 2026-12-07, rehearsal].
  **Path used on 2026-12-08:** Health > Network tab (about 20 s before the device table is usable; it defaults to
  Overall health Poor, 4 APs) > Overall health **All** > BLR-Access1 (2 s) > device 360. The table shows AP IP
  addresses: keep it short or crop [verified 2026-12-07, rehearsal; recorded 2026-12-08].
- **The Health dashboard's ThousandEyes banner is pricing copy on screen:** "Blindspots cost you. Gain visibility with
  ThousandEyes", "11 DNA Advantage Licenses = 11 ThousandEyes Tests", "included with your license!" (first frame of
  the 2026-12-08 Catalyst Center take). No source in the cloud-control-pitch job backs it: start any clip on the device page, not
  on Health [verified 2026-12-08, the cloud-control-pitch job's final claim check].
- **Device 360, BLR-C3850-Access1:** 10/10, Software 16.6.2, Issues (0), no end-of-support or advisory field; end of
  support appears only in Cloud Control's drawer and the Compliance "EOX 2 devices" card [verified 2026-12-06].
- **Provision > Software Image Management** (15.6 s): Overview "Device families without standard 4", Critical
  advisories 10, High 118, "No standard image tagged 10". **Images** tab: Catalyst 38xx family, 2 devices, **7
  critical, 94 high**, no image marked standard: the same advisories Cloud Control's BLR-C3850-Access1 drawer shows
  (per image family here, per device in Cloud Control: say "the same advisories", not "the same count"). Devices tab:
  every row "No standard image" with a "Mark Standard" link (a state change). The header shows a Cisco.com ID email
  (crop) [verified 2026-12-06, 22:59 to 23:01].
- **Tools > Security Advisories** (hover Tools in the left menu; about 15 s): header **7 Critical, 94 High**; Devices
  (3): **BLR-C3850-Access1 and BLR-C3850-Access2, 101 advisories each**, WS-C3850-24P-E, 16.6.2; the IE4010 0.
  Advisories tab: 101 advisories (IOS XE rows, one Critical 9.8 hardening advisory). This matches Cloud Control's
  BLR-C3850-Access1 drawer (7 / 94) device for device, so **"the same count" is fair on this page** (unlike Software
  Image Management, which counts per image family). No email on this page. Never click a device name or "Re-scan
  Network" (greyed for this login) [verified 2026-12-06, 23:20 to 23:22].
- **Compliance Overview cards checked against other pages** (23:24): "Critical security advisories 2 devices" =
  the two C3850s (verified match); "Network settings 6 devices" = the six C9300s in **Policy > Configuration
  Compliance** (one violation, "Is HTTPS Server Enabled", intended true, actual false; verified match); "EOX 2
  devices" has no per-device list without generating a report (hypothesis: the two C3850s). The EOX card has no
  link in the page markup, so it cannot drill [verified 2026-12-06].
- **Other pages (23:22 to 23:30):** Tools > Field Notices all 0; Reports: one generated report (Nov 30) and an "EoX
  Data" template (**Generate is a state change**); **Usage Insights** ROI "USD 794K saved", "1381 days" from
  default inputs (40 staff, 50000 USD): never show as a customer result; Provision > Plug and Play and LAN
  Automation empty ("Start LAN Automation" is a state change); SD-Access > Fabric Sites: Bangalore, 7 fabric devices;
  Virtual Networks: Corp and Guest 100%, **IOT 50%**; Service Catalog cards only. Fabric Sites and Virtual Networks
  open first-visit modals over the menu (closed with X, logged); clicking the fabric site name opens a topology
  view (off limits) [verified 2026-12-06].
- At 23:31 a hang in another explorer's dead Meraki tab blocked every helper call (they touch every tab): one dead
  tab anywhere stops all Playwright work [verified 2026-12-06].
- Menu names read (not opened): Provision (Plug and Play, LAN Automation, Inventory Insights, Software Image
  Management, SD-Access...), Assurance (AI Network Analytics, Settings), Tools (Command Runner, License Manager,
  Security Advisories, Field Notices, Topology), Policy (Compliance, Configuration Compliance), Platform,
  Activities (Audit Logs, Tasks), System (Settings), Reports [verified 2026-12-06].
- **System > Settings > External Services > Cisco Catalyst Cloud** (16 s + 8 s): "Use this page to register this
  Catalyst Center with Cisco Catalyst Cloud."; registered on 4 February 2026 (the Registered by and Account lines
  must be cropped); **Applications (5): "Cisco Cloud Control and Meraki" - Activated**, "Connect this Catalyst
  Center to Cisco's unified cloud network platform for AI-powered insights and centralized operations." Three other
  applications read "To be Connected". There is no External Services tile literally named "Cisco Cloud Control and
  Meraki"; it sits inside Cisco Catalyst Cloud. "De-register" is greyed for this observer login: never click it
  [verified 2026-12-06, 22:5x]. This is the tenant screen closest to "Catalyst Center is connected".
- **Assurance Health** at 22:49: 57% healthy of 14 (unchanged); Wired Clients 2, Wireless Clients 3, both 0% healthy;
  at 22:55 Wired 1, Wireless 1, while Meraki's Bangalore summary said 3 (22:48) then 4 (22:55). The counts move every
  few minutes and the two products swap which is higher (A16): never narrate a client count [verified
  2026-12-06].
- **Policy > Compliance Overview:** a first-visit "New compliance enhancements" modal covers it (its "Got it" and a
  second coach mark were clicked at 23:01 to 23:02: per-user flags, logged). Cards: Network settings 6 devices, **EOX
  2 devices**, Critical security advisories 2 devices, Software image 0, the rest 0. With the modal up the page text
  also said "All of your devices under the selected site are compliant." (22:51); after "Got it" that line was gone
  (23:01): likely a placeholder behind the modal. The cards **do not drill** for this login, so which two devices are
  EoX is not shown (hypothesis: the two WS-C3850s) [verified 2026-12-06].
