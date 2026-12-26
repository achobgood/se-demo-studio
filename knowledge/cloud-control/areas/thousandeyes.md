# Cisco Cloud Control: ThousandEyes area

- **Last verified:** 2026-12-21 (a look-only pass, 16:51 to 17:59 EST; facts dated 2026-12-21 below; the rest keep
  their own dates, the latest 2026-12-08). Opened from the Cloud Control top bar (ThousandEyes) in the same tab, with
  the Cloud Control top bar kept. Navigation and cross-launch timing are in `../PLATFORM_MAP.md`, the
  Assistant in `home.md`; the main file's header explains the labels, the name tags (rc1, rc2, rehearsal, take), and the
  A-numbers and S-numbers. The rules for every fact are in `knowledge/README.md`.

## Navigation

- Open MEXICO-UPLINK-PUBLIC-Inet from the dashboard's Tests widget in the same tab, not from the Views Test
  picker (What lives where) [verified 2026-12-07].
- **Account pages:** Manage > Integrations (role ARNs show an account number), Cloud Insights > Inventory (account
  number) and Settings ("Update Limit" is a setting change): view only [verified 2026-12-06].

## What lives where

- Left menu: Dashboards; Event Detection; Alerts (badge 16); Network & App Synthetics (Views, Test Settings, Agent
  Settings); Endpoint Experience; Routing (incl. BGP Updates, Looking Glass BETA); Traffic Insights; Devices; Cloud
  Insights; Internet Insights; Manage (Alert Rules, Integrations, Tags) [verified 2026-12-06].
- **Dashboard "ThousandEyes Built-in":** Alert List (1 hour) Total 15, Active 14 (mostly SSL expiry); Agent Status 9
  Online (Mexico City 2, San Jose, Buenos Aires, Miami, London, Norway 3); Tests widget lists MEXICO-UPLINK-PUBLIC-
  Inet with 1 alert [verified 2026-12-06].
- **Views** (10 to 36 s from the menu) always reopen on the test "365TEST"; pick the test from the "Test:" picker
  (7 to 10 s). The picker lists one test named after a person's user ID and tags with Splunk org numbers: keep it
  closed on camera [verified 2026-12-06].
- **MEXICO-UPLINK-PUBLIC-Inet** (ICMP from MexicoCity-Campus-Edge1 and Edge2): **Loss 100% across 24 h**; Path
  Visualization merges both edges at **10.255.0.3 (red ring)**, then a broken line to the target; "Forwarding Loss >
  10% (1 node)"; test view about 10 to 16 s [verified 2026-12-06; also 2026-09-24]. Alert "Default Network Alert
  Rule 2.0", Minor, 2 agents, since Dec 5 20:50 UTC (likely staged to keep failing).
- **MEXICO-UPLINK-BIZ-Inet** (same two agents): **Loss 0%**, "Forwarding Loss > 10% (0 nodes)", path complete
  [verified 2026-12-06]. The healthy twin of the public uplink.
- **DC2-SJC-PRIVATE-APP1-JIRA** (HTTP): "DNS Errors from 3 agents" (NXDOMAIN, incl. both Mexico City edges),
  "Connect Errors from 2 agents" (timeouts) [verified 2026-12-06].
- **Run Instant Test > Without changes** (state change: one instant-test round): first "Partial data", then 1% loss
  at about 6 s, then **100% loss with the same broken path at about 27 s**; "Run Again", "Back to Views" [verified
  2026-12-06].
- **Event Detection:** 30 days, 2 High Impact Events; Local Network Issue "agents in ASN: CISCO SYSTEMS, INC. (AS
  109), San Jose" (Dec 5, 45 m, High); Local Network Issue "MexicoCity-Campus-Edge1" (Nov 18, Low) [verified
  2026-12-06].
- **Alerts:** "Active Alerts 16"; "Alert Optimizations: 4 alert rules can be optimized to reduce noise by up to
  80%."; Splunk Alert (Critical, HTTP Server test); MEXICO-UPLINK-PUBLIC-Inet (Minor); BGP prefix and AS109 origin
  hijack alerts (Info) [verified 2026-12-06].
- **Agent Settings:** 9 enterprise agents online, including MexicoCity-Campus-Edge1/2, Buenos Aires MX, Miami MX,
  Forde-C9300-1/2, Forde-C9350; banner "2 agents will stop collecting data in the future starting on January 4th,
  2027" [verified 2026-12-06].
- **Internet Insights > Overview:** 14 outages in 24 h, including a Cisco Webex application outage [verified
  2026-12-06].
- **Path node 10.255.0.3** (click the red-ringed node on MEXICO-UPLINK-PUBLIC-Inet, 2.5 s): "Node in Agent's Network
  (with forwarding loss, selected)", "6 traces terminate here", "Locations (Reported by Agents) Mexico City,
  Mexico", **"Forwarding Loss 100% (126 of 126 packets)"**, "Show only agents using this node". Selecting adds
  Undo / Reset to Default / Clear Selection (view only). At 22:32 the test was still 100% loss for 24 h with a red
  14-day strip from about Dec 5; the "Error (1)" seen at 20:4x was gone. Map tab: both Mexico City edges submitting;
  Table tab: both edges 100% packet loss; Dependent Applications: none [verified 2026-12-06].
- **The path view can show a round in progress.** On 2026-12-07 (rc1, 22:3x) the first reading of
  MEXICO-UPLINK-PUBLIC-Inet was "Partial data", "Forwarding Loss > 10% (0 nodes)", "No traces to display"; about 60 s
  later (about 105 s in the 23:46 rehearsal) both edges merged at 10.255.0.3, "(1 node)". Park a take after the
  round completes [verified 2026-12-07]. Node popup readings: "6 traces terminate here", "ICMP Host unreachable from
  1 agent", "Mexico City, Mexico", "Forwarding Loss 100% (126 of 126 packets)" (rc1), "(121 of 121 packets)"
  (rehearsal), 126 of 126 again on the 2026-12-08 take, with the Loss chart red across 24 h: the packet count
  varies, never narrate it [verified 2026-12-07 and 2026-12-08]. "Undo (2)" appears after Clear Selection: never
  click it.
- **Reaching the test without the picker (rehearsal, used 2026-12-08):** the dashboard's Tests widget lists
  MEXICO-UPLINK-PUBLIC-Inet as a link that opens Views in a new tab; opening it in the same tab lands on that test
  (13 s) and keeps the Test picker, with its user-named test and Splunk org tags, off screen. Some widget test
  targets contain "login.jsp" in their text; they are not sign-in pages [verified 2026-12-07]. The header shows the
  demo login's display name (its number changed between sessions): crop or keep it out of frame.
- **Dashboard picker:** 13 dashboards. **"ThousandEyes Built-in: Network Layer"** (11 s): Average Loss 8.57%,
  latency 121.3 ms, jitter 1.68 ms; a world map clustering the two Mexico City edges and Guadalajara; **"Average Loss
  -
  Top 10 Tests" with MEXICO-UPLINK-PUBLIC-Inet first at 100%** (with Ferrari ferrari.it and a Tokyo uplink also at
  100%, ISE 50.09%) [verified 2026-12-06]. The Built-in dashboard has only three widgets.
- **Alerts History** (last 24 h): 33 alerts, mostly "Default HTTP Alert Rule 2.0" on "Webex - HTTP Server -
  PseudoCo" from **Forde-C9300-1 and -C9300-2** (Norway, not Mexico City); detail note "This rule triggered and
  cleared 34 times per day on average in short cycles. Switch to Adaptive Alerting to reduce alert noise by up to
  80%." "Reject" and "View Optimization" change alert rules. The detail panel's mask blocks the left menu until
  closed (Escape) [verified 2026-12-06]. The Alerts badge flickers 16 to 17 to 16; never narrate an exact count.
- **Endpoint Experience:** Overview (scheduled HTTP tests at 0% availability; "No real user tests configured");
  Views > Dynamic Tests "WebexPseudoCo - Dynamic": newest round Dec 5 12:38 UTC (stale), path from a Cisco phone
  through 198.18.4.1 (MexicoCity-Campus-Edge1's hop) (the phone being in Mexico City is a hypothesis; its agent
  location reads Morrisville, North Carolina); Test Settings 19 tests; Agent Settings 44 endpoint agents, mostly
  located in Morrisville, North Carolina. Endpoint names are built from people's names (blur) [verified 2026-12-06].
- **Routing:** Views (opens on a Cisco prefix), BGP Updates (auto-updating announcements), Looking Glass (BETA, "No
  routes found"). **Devices > Views:** a blank dark page with a light "No monitored devices available" box (avoid).
  **Cloud Insights > Views:** throughput charts fed by AWS integrations (likely). **Manage > Integrations:** 6 items
  (two AppDynamics failed, AWS connected; role ARNs show an account number) [verified 2026-12-06].
- **Explain selection:** denied 6 times on 3 tests from 20:46 to 22:34 ("access to test ... was denied in the
  current account context") (A10, closed: not usable).
- **Internet Insights Built-in dashboard** (Dashboard picker, about 10 s, dark): Network Outages 7-day "Outages
  Affecting My Tests 7" of "All Network Outages 339"; Application Outages "Affecting My Tests 1" of 71, the affecting
  application being **Cisco Webex** (1 test) [verified 2026-12-06, 22:59 to 23:02]. A supporting still only.
- The other dashboards (read 22:59 to 23:02): Agent Alerts ("Uptime 0% Inactive": keep off camera), HTTP Server
  (availability 75.23%), Page Load, two MS 365 dashboards (one lists the Mexico City edge agents for the Jira test),
  three End User dashboards (endpoint names are people's names), and two empty ones ("New Dashboard", "TEST": keep
  off camera) [verified 2026-12-06].
- **Light pages inside ThousandEyes:** Internet Insights > Views and Manage > Alert Suppression Window render light,
  top bar included. **Alert Suppression Window opens its create form by itself**, with a mask over the left menu;
  close it with its X, never "Create New Window" [verified 2026-12-06]. Internet Insights > Views text clicks
  mis-land: use the flyout link.
- **Empty or off-story:** Traffic Insights > Views "No Data Available"; Routing > Private BGP Monitors "0 monitors";
  Routing > AS Details and Test Settings are Cisco's own AS109 (143 auto-generated tests; "Start Monitoring" adds
  monitoring: never click); Cloud Insights > Inventory (AWS, 468 resources; account number shown) and Settings
  ("Update Limit" is a setting change); Manage > Alert Rules (14 rules, "4 alert rules can be optimized"), Tags (12)
  [verified 2026-12-06].
- One "MexicoCity" agent was located in Morrisville, North Carolina in an Assistant answer [verified 2026-10-02].
- Not opened: Endpoint Experience Views tabs Scheduled Tests, Real User Tests, Network Access, Wireless; other Test
  Settings and Agent Settings tabs; Internet Insights Views side tabs; Alert Rules page 2.
- On 2026-09-24 the MEXICO-UPLINK-PUBLIC-Inet test view took about 16 s and Path Visualization ended at one hop;
  loss figures disagreed across runs, so check live [verified 2026-09-24].

### Readings of 2026-12-21 (times UTC; two readings about an hour apart unless noted)

- **Mexico City pair, unchanged:** MEXICO-UPLINK-PUBLIC-Inet 100% loss from both edges (22:02 and 22:52 rounds), last
  answering node 10.255.0.3; MEXICO-UPLINK-BIZ-Inet 0% from the same two routers (21:58 and 22:50) [verified
  2026-12-21]. Its alert now starts Dec 19 09:12 (Dec 5 20:50 on 2026-12-06): never narrate how long it has failed.
- **DC2-SJC-PRIVATE-APP1-JIRA fails in two ways:** 0% available from 5 of 5 agents. Cancun and both Mexico City edges
  stop at DNS ("NXDOMAIN: Domain name does not exist"); San Jose and London stop at Connect ("Connection timed out"),
  though their network path reaches the server's address. HTTP Server > Map lists this under "Status by Phase" in one
  frame. Alert active since Dec 5 21:00 [verified 2026-12-21]. Why it fails is not established.
- **San Jose branch uplinks, measured from the London agent (EA-LON-BR2-E1):** BR1E2SJC-UPLINK1 100% loss all day (14-day
  strip: since about Dec 9) and in no alert seen; BR1E1SJC-UPLINK2 swings between about 0% and 100% (85%, then 93%);
  BR1E1SJC-UPLINK1 and BR1E2SJC-UPLINK2 0% (one reading) [verified 2026-12-21].
- **Dashboard "ThousandEyes Built-in: Network Layer":** Average Loss 8.76%, latency 127.1 ms, jitter 1.66 ms; "Average Loss
  - Top 10 Tests": MEXICO-UPLINK-PUBLIC-Inet, Ferrari and BR1E2SJC-UPLINK1 100%, BR1E1SJC-UPLINK2 53.21%, ISE 50.03%, Webex
  10.12% [verified 2026-12-21]. The best single triage screen. The picker listed 14 dashboards (13 on 2026-12-06).
- **ISE test:** about 50% loss because one of its two agents (Abu Dhabi) loses the path and London completes it (one
  reading) [verified 2026-12-21].
- **Event Detection (30 days):** 13 grouped events, 0 ongoing, 2 High Impact, 4 recurrences; newest a Network Outage at
  Dec 21 17:30, 5 m, London targets [verified 2026-12-21].
- **Alerts:** 18 active on the Alerts page and badge (19 for a few minutes), 16 active of 17 on the dashboard's Alert List:
  do not show both. History 44 in 24 h, mostly "Webex - HTTP Server - PseudoCo" [verified 2026-12-21].
- **Endpoint Experience > Overview:** Jira, SiWAPP, Portal and SAP at 0% availability; Domain Controller 19.7% average
  loss [verified 2026-12-21]. Endpoint Experience > Views opens on a Topology tab by default.
- **Internet Insights > Overview:** 45 outages in 24 h (14 on 2026-12-06), 1 test affected [verified 2026-12-21].
- **Unchanged:** 9 enterprise agents online, the January 4th, 2027 banner; Traffic Insights and Devices Views empty; Internet
  Insights > Views renders light. Cloud Insights > Inventory 466 AWS resources (468 on 2026-12-06) [verified 2026-12-21].
- **Custom App > Service Map:** "Trace not found" on two rounds; not usable [verified 2026-12-21].

**Candidate flows** (each step seen on 2026-12-21; neither rehearsed as one run):

1. *One uplink down, not the router:* Inventory table > Filters > Source > ThousandEyes (both Mexico City edges: Warning,
   Reachable) > top bar ThousandEyes > dashboard "Network Layer" (Mexico first at 100%) > MEXICO-UPLINK-PUBLIC-Inet (100%,
   path stops after 10.255.0.3) > MEXICO-UPLINK-BIZ-Inet (same routers, 0%).
2. *Network or app?* DC2-SJC-PRIVATE-APP1-JIRA > HTTP Server > Previous interval > Map (all 5 agents fail, at DNS or
   Connect) > Agent to Server > Path Visualization (San Jose and London reach the address) > Endpoint Experience >
   Overview (Jira 0% for users too).

## Real, staged, or empty

| Item | Status | Last verified | Notes |
|---|---|---|---|
| Mexico City public uplink fault (ThousandEyes MEXICO-UPLINK-PUBLIC-Inet 100% loss) | real lab fault, likely staged to persist | 2026-12-21 | Alert since Dec 5 20:50 UTC; instant test reproduces it; the BIZ twin is clean. Still 100% across 24 h on 2026-12-07 (rc1), on the 2026-12-08 take, and on 2026-12-21; the alert's start moved to Dec 19 09:12 |
| ThousandEyes Devices | empty | 2026-12-21 | "No monitored devices available" |

## Actions that change state

The tenant is shared: other demo users see every one of these. Agree in the interview which ones the job may
use, and log each in `logs/state_changes.md` with the real clock time.

- **ThousandEyes:** Run Instant Test creates a test round; Snapshot creates a share link; Summarize Event and Explain
  selection create or extend a ThousandEyes AI Assistant conversation [verified 2026-12-06, 2026-09-24].
- **Opening an event** in Event Detection sends a summarization request by itself, without a click on Summarize Event;
  whether it creates or saves anything is unknown. Stay on the event list unless the job may change state [verified
  2026-12-21].
- **ThousandEyes (more):** an alert's "Reject" and "View Optimization" change alert rules [verified 2026-12-06]. The bell
  icon on each alert row likely mutes it (seen 2026-12-21, not clicked).

## Agent probe results

Probe each agent the story needs, in a new thread, before building on it (L9). Shell-level probes and the
probe template are in `../PLATFORM_MAP.md`.

**2026-12-06, Assistant, Default mode** (one question per new thread):

| Agent | Prompt (short) | Result | Completion line |
|---|---|---|---|
| ThousandEyes Agent | Which ThousandEyes tests are currently alerting? | data: 14 tests, 16 alerts | 30 s |

**Product-side AI (2026-12-06):** **Summarize Event** failed once ("I couldn't retrieve the event summary"), then
answered 10 minutes later in 14 s (San Jose AS 109 event: "Agent To Agent Connection Failed errors, accounting
for 72% of the problems"). Explain selection is denied for this account (What lives where, A10) [verified
2026-12-06].

## Slow steps

| Step | Time | Last verified |
|---|---|---|
| ThousandEyes test round to a complete path (when the first reading is "Partial data") | about 60 s (rc1) to 105 s (rehearsal) | 2026-12-07 |
| ThousandEyes cross-launch; Views from the menu; test switch | about 19 s; 10 to 36 s; 7 to 10 s | 2026-12-06 |
| ThousandEyes cross-launch, second visit in a session | 12.4 s to a ready dashboard | 2026-12-21 |
| ThousandEyes instant test to 100% loss and path | about 27 s | 2026-12-06 |
| ThousandEyes Summarize Event | about 14 s (failed once first) | 2026-12-06 |
| ThousandEyes node popup; Network Layer dashboard; Alerts History | 2.5 s; 11 s; about 19 s | 2026-12-06 |

## Traps

- **Sign-in token in the address:** the launch address carries a sign-in token after `#cl_token=`. Never show the
  address bar, and print addresses only through `C.safeUrl`, with the fragment stripped (L115) [verified
  2026-12-06].
- **ThousandEyes hand-off can expire** inside a still-valid Cloud Control session (Log In page at 20:35; "No Tenant"
  and "Access token required to view products" in the hidden top bar first). Launch once right before a take; if
  the bar shows "No Tenant", go back and launch again [verified 2026-12-06]. Launches at 22:18 and 22:51 from fresh
  tabs both worked (A4, closed: changed).
  The expired hand-off showed the Log In page from a new tab and from the original one; check the launch right
  before ThousandEyes takes and have the person sign in again if it fails [verified 2026-12-06].
- **The hand-off can ask for a sign-in:** on 2026-12-08 a ThousandEyes sign-in page appeared twice while Cloud
  Control stayed signed in; it was signed in again off camera (shell cross-launch table) [verified 2026-12-08].
- **A round in progress:** the path view can first show "Partial data" and "No traces to display": wait, read
  twice, then film [verified 2026-12-07]. On 2026-12-21 web tests did the same (4 of 5 Jira agents blank): click
  "Previous interval" for the last complete round [verified 2026-12-21].
- **Explain selection** in ThousandEyes is denied for this account; do not plan on it (A10).
- **A new tab can land on a sign-in page** while the person's own tab is signed in (once, 2026-12-21): use the tab that
  is already signed in [verified 2026-12-21].
- Redaction (more): one test name holds an email address; End User dashboards and Endpoint views show device names built
  from people's names; Agent Settings hostnames hold device MAC addresses; Endpoint Overview shows a Secure Access proxy
  hostname with a tenant number; Service Map shows a trace ID [verified 2026-12-21].
- Redaction: the ThousandEyes header shows the demo user's name, and a path tooltip showed a public router
  hostname [verified 2026-09-24].

## Evidence that is easy to overstate

Planning notes for storyboards and claim checks. Do not copy these "X is not Y" lines into narration (L98).

- The Webex phone path through MexicoCity-Campus-Edge1's hop (ThousandEyes dynamic test) is inferred and a day
  stale; ThousandEyes endpoint agent locations mostly read Morrisville, North Carolina. Do not narrate either.
- 10.255.0.3 also appears in working paths: call it the last hop that answers, never the broken device [verified
  2026-12-21].
- The San Jose uplink tests run from London, so loss there does not show which end is at fault. Matching test names such as
  BR1E2SJC to Inventory routers is likely, not stated on any screen.
- "Splunk Alert" (Critical, active since Dec 14) sits on a test that answered 200 from both agents (one reading,
  2026-12-21): do not call that app down.

## Not yet explored

- ThousandEyes remaining Endpoint Experience tabs, Internet Insights Views side tabs, Alert Rules page 2.
- 20 of the 37 tests in the picker, alert detail panels, 10 dashboards not reopened on 2026-12-21, BGP and Dependent
  Applications tabs of most tests.
