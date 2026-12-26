# Cisco Cloud Control: how each product opens from Cloud Control, and reading the screen while it loads

- **Last verified:** 2026-12-08. Each fact keeps its own date.
- **Level:** Reference
- What every job needs is in `../PLATFORM_MAP.md`; signing in again, the top bar, and menus are in `navigation.md`. Name tags (rc1, rc2, rehearsal, take), A-numbers, and
  S-numbers are explained in `history.md`.

## Cross-launch behavior

| Product | What happens | Last verified |
|---|---|---|
| Meraki | Top bar Meraki > PseudoCo opens Meraki **in the same tab, inside the Cloud Control shell** (top bar kept, plus "Search Networking"), 8 to 11 s, landing on the Buenos Aires network > Clients. PseudoCo + Bangalore opens the Catalyst Center summary in about 5 s plus 4 s to settle. Every page inside Meraki settles in 10 to 14 s. The launch address and tab title carry a sign-in token while loading. **Changed:** left the shell and took 20 to 30 s on 2026-09-24 | 2026-12-06 |
| Catalyst Center | No menu entry. Meraki > PseudoCo + Bangalore > Organization Summary > Sites table > "India" (external-link icon) opens a **new browser tab** on the lab's Catalyst Center, already signed in, Assurance > Dashboards > Health. Light theme, **outside the Cloud Control shell**, about 10 s. Rehearsal (2026-12-07 23:49): PseudoCo + Bangalore loads Meraki's "PseudoCo - Catalyst Center" Organization Summary in the same tab in 12 s; "India" is a button with the link role; the new tab took 6.7 s and lands on Health under a ThousandEyes upsell banner. Recorded this way on 2026-12-08 | 2026-12-08 |
| ThousandEyes | Same tab, `app.thousandeyes.com`, Cloud Control top bar kept (Assistant, Canvas), about 19 s to the dashboard. At 20:35 one launch showed "Dashboard configuration could not be retrieved", then the ThousandEyes Log In page, while Cloud Control stayed signed in; an existing tab reached the dashboard by about 20:50, and launches from fresh tabs at 22:18 and 22:51 reached the dashboard with no Log In page (under 30 s) (A4, closed: changed). The address carries a sign-in token after `#cl_token=`. Returning to Home reloads Cloud Control. Cookie banner closable. 2026-12-07: same tab, 8.0 s (rc1), about 10 s (rehearsal), no sign-in. **2026-12-08:** a ThousandEyes sign-in page (the launcher sign-in) appeared twice, at 14:22 in a dry run and at 14:58 in a take, while Cloud Control stayed signed in; it was signed in again off camera and the raw take was deleted. The builder's status at 15:02 says ThousandEyes "now opens through a hand-off page" (not described further) | 2026-12-08 |
| Intersight | Same tab, Cloud Control top bar kept, about 10 to 17 s. Reopens on the last-used page (once Dashboards > Advisories, not Servers). A one-time deprecation notice's "Got it" sits inside a user-guide iframe | 2026-12-06 |
| Nexus Hyperfabric | Same tab, `us.hyperfabric.cisco.com`, top bar kept, 7 to 14 s to Fabrics. From the Inventory drawer, "View in Nexus Hyperfabric" opens a **new tab** (5.3 s rc1, 6.5 s rehearsal): the button opens a blank window and then sets its address to a Hyperfabric login hand-off with a token, so it cannot be redirected into the same tab; film the Hyperfabric part as its own take in the new tab (done 2026-12-08) | 2026-12-08 |
| Nexus Dashboard | Inside the Cloud Control shell (side nav "Nexus Dashboard > Clusters, Fabrics"), 3.4 to 5 s, stable by 13 s. The detail panels' **Launch in Nexus Dashboard** button opens a raw dCloud lab address (`https://198.19.x.x/`) in a new tab, not a token cross-launch; captured, never loaded (what loads there is a hypothesis: a Nexus Dashboard sign-in or nothing) | 2026-12-06 |
| Security | Same tab, `security.cisco.com`, top bar kept (search, Assistant, Canvas, "+4"), about 15 s. Renders dark. The Chrome extension needed that site allowed separately on 2026-11-16 | 2026-12-06 |
| Splunk (ITSI, ES) | Same tab inside the top bar, dark, about 22 s; ITSI panels finish later (episode count 0 at 22 s, 1,425 at about 40 s). ES shows a "Welcome to Splunk Enterprise Security 8.7" modal every session (45 s launch at 22:38). The base stack opens Secure Networking Essentials, whose tiles read 0 until about 40 s; ITSI Service Analyzer renders light | 2026-12-06 |
| Collaboration Control Hub | `admin.webex.com` inside the top bar, about 22 s, no sign-in typed; a "Read-only Mode" modal ("No changes will be accepted.") needs Ok first. Renders dark | 2026-12-06 |
| Inventory asset drawer, "View in product" | On a Catalyst Center switch it opened a **new tab on a Meraki Dashboard sign-in page** about 13 s later (19:3x). The target is Meraki's crossLaunch address, because Catalyst Center reaches Cloud Control through a Meraki organization (likely). Targets per source are in `inventory-assets.md` (captured at 21:5x to 22:0x without opening them). Never on camera | 2026-12-06 |

Earlier cross-launch readings, kept with their dates:

| Product | What happened then | Last verified |
|---|---|---|
| Splunk | Opened the lab's Splunk Cloud site inside the Cloud Control frame, same tab. A brief white page during the launch (cut it). Shell about 6 s, panels about 20 s | 2026-11-16 |
| ThousandEyes | Moved to `app.thousandeyes.com` and kept the Cloud Control top bar (with a Canvas button). 8 to 18 s to the dashboard. A cookie banner can appear | 2026-09-24 |
| Intersight | Opened the regional Intersight site in the same tab and kept Cloud Control navigation | 2026-10-01 |
| Meraki | Left the Cloud Control shell in the same tab, 20 to 30 s. Landed on the Buenos Aires network, not the incident site | 2026-09-24 |
| Collaboration Control Hub | Showed `admin.webex.com/login` briefly, then reached Overview through the existing session with no sign-in typed. Do not call the login URL a blocker until it settles. In September it rendered under the Cloud Control top bar with a "Read-only Mode" notice | 2026-10-01 |
| Inventory asset drawer | "View in Meraki" opened a new browser tab | 2026-09-24 |

## Loading and reading the screen

- An initial zero, empty table, or placeholder can mean loading rather than absence (Nexus Dashboard Fabrics,
  Identity, Agent Observability on 2026-10-01; Splunk ITSI episodes "0 episodes ... 50% complete" then 1,425 on
  2026-12-06) [verified].
- Page text is not what the viewer sees: the collapsed Threads panel's titles (other users' prompts, a Meraki org
  number), Intersight's hidden dialogs (session expiry, "Generate Security Token", licensing), and the canvas
  banner "There is an issue connecting to this canvas..." all sit in hidden markup [verified 2026-12-06]. Use
  screenshots for visual claims and page text only for exact labels.
- The first snapshot after a click can still show the previous page; confirm the heading first [verified
  2026-10-01].
- Several menus open on hover, not click: Meraki sidebar fly-outs, Catalyst Center's left menu (a hidden Policy
  item intercepts clicks), the Canvas right-hand dock labels [verified 2026-12-06].
- Clock times disagree by surface: Assistant cards label UTC columns but show local times (5-hour offset), Splunk
  ITSI and Collaboration Control Hub analytics are UTC [verified 2026-12-06]. Narrate dates, not clock times.
- **Theme:** with the account Theme on System, Inventory and the Assistant flipped between light and dark under a
  pinned dark emulation. The account Theme was set to Dark at 20:25 (reset to System at the end of
  the job), after which every Cloud Control and cross-launched page rendered dark except Catalyst Center, which is
  always light [verified 2026-12-06]. Splunk renders dark regardless [verified 2026-11-16].
