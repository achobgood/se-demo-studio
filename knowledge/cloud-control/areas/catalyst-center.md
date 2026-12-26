# Cisco Cloud Control: Catalyst Center area

- **Last verified:** 2026-12-08. Reached only by cross-launch: Meraki > PseudoCo + Bangalore >
  Organization Summary > Sites "India" opens it in a new browser tab, light theme, outside the Cloud Control shell. Signing in again is in `navigation.md`, cross-launch
  timing in `cross-launch.md`, the Assistant in `home-assistant.md`; `history.md` explains the name tags (rc1, rc2,
  rehearsal, take), A-numbers and S-numbers. The rules for every fact are in `knowledge/README.md`.
- **More on this product:** `catalyst-center-pages.md`
- **Product:** Catalyst Center
- **Also called:** DNA Center, DNAC
- **Family:** networking
- **Level:** Filmed 2026-12-08: Meraki > PseudoCo + Bangalore > Catalyst Center > the switch's open interface issue

## Navigation

- No product-menu entry [verified 2026-12-06]. Timings are in `cross-launch.md`. Open devices from
  Assurance > Health > Network tab, never Provision > Inventory (Traps).
- **Licensing copy on the landing page:** Assurance > Dashboards > Health opens under a ThousandEyes upsell banner
  with license wording ("11 DNA Advantage Licenses = 11 ThousandEyes Tests"): start a clip on a device page
  (Traps). Tools > License Manager (not opened) and System > Settings are licensing and tenant administration;
  Settings > External Services > Cisco Catalyst Cloud was read only (never De-register) [verified 2026-12-06].

## Real, staged, or empty

| Item | Status | Last verified | Notes |
|---|---|---|---|
| Catalyst Center P1 fabric border issue | real, open | 2026-12-06 | First Dec 6 12:41 PM, last 8:41 PM |

## Actions that change state

The tenant is shared: other demo users see every one of these. Agree in the interview which ones the job may
use, and log each in `logs/state_changes.md` with the real clock time.

- **Catalyst Center:** Suggested Action **Run** executes show commands on the lab device and creates a task
  [verified 2026-12-06]. "Set up ThousandEyes" on the upsell card, closing that card, Status on an issue.
- **Catalyst Center (more):** De-register and Activate on Cisco Catalyst Cloud; "Got it" on the Compliance modal
  (per-user flag) [verified 2026-12-06].

## Agent probe results

Probe each agent the story needs, in a new thread, before building on it (L9). Shell-level probes and the
probe template are in `agents.md`.

**2026-12-06, Assistant, Default mode** (one question per new thread):

| Agent | Prompt (short) | Result | Completion line |
|---|---|---|---|
| Network Platform Agent (Catalyst Center) | List all connected clients in my Catalyst Center sites. | empty: "returned 0 clients" (Catalyst Center Health showed 6 clients over 24 h at 21:12, A16) | 22 s |

**2026-12-07, Assistant** (one question per new thread):

| Agent | Prompt (short) | Result | Completion line |
|---|---|---|---|
| Catalyst Center tool | List all connected clients in my Catalyst Center sites. | empty: "0 connected clients across all sites" vs 4 in Meraki (A16) | 21 s (10:57) |

**Product-side (2026-12-06):** Suggested Action Run returned CLI output in 8 s (guided troubleshooting, not
generative AI) [verified 2026-12-06].

## Slow steps

| Step | Time | Last verified |
|---|---|---|
| Catalyst Center: "India" to the new tab; Network tab to a usable table | 6.7 s; about 20 s | 2026-12-07 |
| Catalyst Center Tools > Security Advisories | about 15 s (upper bound) | 2026-12-06 |
| Catalyst Center from Cloud Control (Meraki > PseudoCo + Bangalore > India); Network tab; device 360; Software Image Management | about 25 s; about 11 s; 15 to 23 s; 15.6 s (upper bounds, fixed waits included) | 2026-12-06 |
| Catalyst Center Settings; Cisco Catalyst Cloud page | 16 s; 8 s | 2026-12-06 |
| Catalyst Center Issues; issue instance; Suggested Action Run | 8.5 s; 7 to 9 s; about 8 s | 2026-12-06 |

## Traps

- **Provision > Inventory hangs the shared Chrome:** a device click at 21:16, then at 23:02 with no click, and a
  tab left there blocked an explorer at 23:03. Avoid the page entirely; reach devices through Assurance. The
  Chrome-wide detail is in `traps-and-evidence.md` [verified 2026-12-06].
- **First-visit modals:** Catalyst Center SD-Access pages (Fabric Sites, Virtual Networks) open "what's new" modals
  that cover the menu; Configuration Compliance shows coach marks [verified 2026-12-06].
- **Licensing on screen:** the ThousandEyes upsell card on Health ("11 DNA Advantage Licenses") reads as a
  licensing or entitlement claim if filmed by accident [verified 2026-12-06]; it was in the first frame of the
  2026-12-08 take, with "included with your license!" [verified 2026-12-08].
- **Always light:** Catalyst Center is light and outside the Cloud Control shell [verified 2026-12-06].

## Evidence that is easy to overstate

Planning notes for storyboards and claim checks. Do not copy these "X is not Y" lines into narration (L98).

- Usage Insights ROI comes from default inputs [verified 2026-12-06].
- Catalyst Center 14 devices vs Cloud Control 15 (the extra "node-0", A17) [verified 2026-12-06].
- Catalyst Center 6 clients (24 h; 5 at 22:49) vs the Assistant's 0 clients (5-minute window at 19:47) and Meraki's
  Bangalore summary 3 in the same minute (A16).
- Catalyst Center Compliance Overview: the "all compliant" line seen under the modal is gone after "Got it" (likely a
  placeholder); the cards count 6, 2, 2 and do not drill. Catalyst Center 38xx "7 critical, 94 high" is per image
  family; Cloud Control's 7 / 94 is per device.
- Catalyst Center BLR-Access1 health 10 (table) vs 8/10 (360) in the same minute (A30); its port flap is likely
  lab-scripted (A31).

## Documented, not seen in this tenant

- Connecting Catalyst Center: Admin Console > Products > "Browse All Products > On-premise products" > Set up, then
  in Catalyst Center "System > Settings > External Services" > "Activate" on the "Cisco Cloud Control and Meraki"
  tile; versions 2.3.7.11, 3.1.6, 3.2.3, 3.3.1 (Controlled Availability); SUPER-ADMIN-ROLE; usernames matching the
  Cloud Control email [S1, "Updated December 4, 2026"]. Catalyst Center joins "through Meraki and Catalyst Center
  Global Overview" [S7]. In the tenant: **no Admin Console Products page** [absent 2026-12-06]; the Admin Console
  Integrations list does not name Catalyst Center; it shows as the Meraki org "PseudoCo - Catalyst Center", and
  Catalyst Center's own Cisco Catalyst Cloud page lists "Cisco Cloud Control and Meraki - Activated" (not a
  separate External Services tile) [verified 2026-12-06].

## Not yet explored

- Catalyst Center System > Settings > Cisco Catalyst Cloud was not re-read after 2026-12-06 (rc1 skipped it).
- EoX per device (only a report Generate would list it), Inventory Insights, Events, AI Analytics, Activities
  (Audit Logs, Tasks), Tools other than Security Advisories and Field Notices [as of 2026-12-06].
