# Cisco Cloud Control: Collaboration Control Hub area

- **Last verified:** 2026-12-07. Opened from the Cloud Control top bar or the product menu
  (Products > Collaboration Control Hub) at `admin.webex.com`, same tab. Signing in again is in `navigation.md`, cross-launch
  timing in `cross-launch.md`, the Assistant in `home-assistant.md`; `history.md` explains the name tags (rc1, rc2,
  rehearsal, take), A-numbers and S-numbers. The rules for every fact are in `knowledge/README.md`.
- **Product:** Control Hub
- **Also called:** Webex in Cloud Control, Collaboration Control Hub, Webex Control Hub
- **Family:** collaboration
- **Level:** Mapped

## Navigation

- **Tenant-administration pages:** Management > Users (shared logins and a real-looking employee name), Devices
  and Workspaces (Add device, Add workspace), and Reports: view only, and Users never on camera (Traps)
  [verified 2026-12-06].

## What lives where

- **2026-12-07:** with no top-bar button, grid > Products > **Collaboration Control Hub** opens
  `admin.webex.com/overview` in the same tab in about 22 s, Cloud Control bar kept ("+2", Assistant, Canvas); org "PseudoCo". The
  "Read-only Mode" modal blocks the bar until closed with its X; top-bar Home from there is a full page load (15 s)
  [verified 2026-12-07].

- Overview: roles "Read-only admin", "Webex site admin" [verified 2026-12-06].
- **Monitoring > Troubleshooting opens** (tabs Meetings & Calls, Live Meetings, Status, UCM Cloud, Logs, Watermark
  Analysis; "Start a search to see results"; needs a meeting number, email, SIP address, or dialed number) [verified
  2026-12-06]. **Changed:** did not open on 2026-10-01.
- **Monitoring > Analytics** (last 30 days, UTC): 886 meetings, "Participants with good VoIP quality 100%"
  (meetings), **"Good quality media sessions (Webex Calling) 24.4%"** [verified 2026-12-06].
- **Analytics > Calling > Media Quality:** good-quality calls 33.1% (449); average audio jitter 123.9 ms, packet
  loss 45.3%, latency 157.8 ms; **Media sessions by location: Mexico City by far the most, nearly all Poor**; a
  "Users with worst calling experience" table of six fictional users with emails (blur) [verified 2026-12-06].
  Charts are canvas; numbers come from page text.
- **Its own "Cisco AI Assistant"** (top-bar Assistant while on `admin.webex.com`; greets the demo user): asked
  which location had the most poor Webex Calling sessions, it declined ("they don't support org-wide location
  rankings"); asked for Mexico City, it said it can search only "by user email, phone number (E.164), call-id, or
  correlation-id" [verified 2026-12-06]. Not the Cloud Control Assistant (hypothesis from its name and chips).
- **Detailed Call History** (sub-tab): "Calls in busiest location 716, Mexico City" of 1.4K calls; 6 active users,
  12 active endpoints; the newest row is **2026-12-04 21:15 UTC**, nothing on 12/05 or 12/06 (A27, open)
  [verified 2026-12-06, 22:37].
- More Media Quality charts: connection type Ethernet only; ISPs "Amazon.com, Inc." and "CISCO SYSTEMS, INC.";
  endpoint type Desk Phone, device 9871; audio packet loss p90 at 100% every day for 30 days (looks staged)
  [verified 2026-12-06].
- **Troubleshooting search** (by a worst user's email): 77 calls in 7 days, all Media quality Poor, all Location
  Mexico City. **Call detail:** "1 insight found" / **"Network: High Packet loss at ... end."**; both legs solid red
  for 44 minutes; tooltip "Packet loss: 100%" with latency 0 ms and jitter 0 ms; the hop detail shows Location Mexico
  City (MX) but public IPs **geolocated to Morrisville, NC** with ISP "CISCO SYSTEMS, INC." (likely the dCloud lab
  exit) and a "Check Meraki dashboard" link; the End-to-cloud network path panel is empty [verified 2026-12-06,
  22:39]. Never show the hop rows, narrate "high packet loss", not "100%" (A26).
- **Cloud Control join:** Inventory Source = Webex lists 15 collaboration devices (Source column "Collaboration
  Control Hub"), four at Mexico City (three 9871 desk phones and a Desk Mini), all Health "None". One phone's MAC in
  its Inventory drawer matches the callee's MAC on the call detail. The drawer has no "View in Collaboration
  Control Hub"; the jump is the top bar (about 20 s) [verified 2026-12-06, 22:33].
- Management: Devices 15 (Online 10, Issues 4, Activating 1; the Mexico City phones Online), Locations 9,
  Workspaces 6. Inventory shows the four "Issues" devices as Reachable and the Activating one as Unreachable
  (A28, open). **Users** lists the shared logins and a real-looking employee name: never show it
  [verified 2026-12-06]. Status and Logs tabs are pointers and empty searches.
- Not opened: Live Meetings, UCM Cloud, Watermark Analysis, other Analytics tabs, device and location detail,
  Reports generation (a state change).
- **2026-10-01:** Monitoring listed Analytics, Troubleshooting, and Reports; a click on Troubleshooting did not
  leave Overview [verified 2026-10-01]. The September job found every Webex meeting in the org rated good; the
  usable poor-quality example was a Webex Calling call.

## Real, staged, or empty

| Item | Status | Last verified | Notes |
|---|---|---|---|
| Collaboration Control Hub call quality (Mexico City Poor) | staged-looking data, stops at 12/04 | 2026-12-06 | Loss 100% with 0 ms latency and jitter; hop geolocation Morrisville, NC (A26, A27) |

## Actions that change state

The tenant is shared: other demo users see every one of these. Agree in the interview which ones the job may
use, and log each in `logs/state_changes.md` with the real clock time.

- **Collaboration Control Hub:** its own AI Assistant creates a conversation per question [verified 2026-12-06].
- **Collaboration Control Hub (more):** Add device, Add workspace, report generation, every Download [verified
  2026-12-06].
- The "Read-only Mode" first-visit modal is likely session-only [verified 2026-12-06].

## Slow steps

| Step | Time | Last verified |
|---|---|---|
| Control Hub Troubleshooting search; call detail | 4 to 7 s; under 10 s (estimate) | 2026-12-06 |
| Collaboration Control Hub launch; Calling analytics | about 22 s; about 18 s | 2026-12-06 |

## Traps

- **Pages full of real people:** Users [verified 2026-12-06].
- **First-visit modal:** "Read-only Mode" (Ok, or its X) blocks the bar until closed [verified 2026-12-06,
  2026-12-07].
- Webex Control Hub gives Cloud Control inventory only, no alerts and no topology [docs S2, "Updated November 18,
  2026"]. No Webex alert can start a Cloud Control story. In the tenant every Webex asset has Health "None"
  [verified 2026-12-06].
- Free-text search was unreliable on camera, and in one call detail the Geolocation row contradicted Location
  [verified 2026-09]. Do not build a beat on either without a rehearsal.

## Evidence that is easy to overstate

Planning notes for storyboards and claim checks. Do not copy these "X is not Y" lines into narration (L98).

- Control Hub call data: Mexico City Poor with "Packet loss: 100%" at 0 ms latency (staged-looking), hop location
  Morrisville, NC, newest call 12/04 (A26, A27). Control Hub "Issues" devices show Reachable in Inventory (A28).
- Do not say Cloud Control alerts on, or pulls in, Webex call quality: Control Hub shares inventory only (S2). Say
  the same site shows up in both.

## Not yet explored

- Collaboration Control Hub Live Meetings, UCM Cloud, device and location detail.
