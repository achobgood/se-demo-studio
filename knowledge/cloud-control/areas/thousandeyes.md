# Cisco Cloud Control: ThousandEyes area

- **Last verified:** 2026-12-21 (a look-only pass, 16:51 to 17:59 EST; facts dated 2026-12-21 below; the rest keep
  their own dates, the latest 2026-12-08). Opened from the Cloud Control top bar (ThousandEyes) in the same tab, with
  the Cloud Control top bar kept. Signing in again is in `navigation.md`, cross-launch
  timing in `cross-launch.md`, the Assistant in `home-assistant.md`; `history.md` explains the name tags (rc1, rc2,
  rehearsal, take), A-numbers and S-numbers. The rules for every fact are in `knowledge/README.md`.
- **More on this product:** `thousandeyes-pages.md`
- **Product:** ThousandEyes
- **Also called:** Thousand Eyes
- **Family:** observability
- **Level:** Filmed 2026-12-08: the Mexico City uplink test > loss chart > path view to the last hop that answers

## Navigation

- Open MEXICO-UPLINK-PUBLIC-Inet from the dashboard's Tests widget in the same tab, not from the Views Test
  picker (`thousandeyes-pages.md`) [verified 2026-12-07].
- **Account pages:** Manage > Integrations (role ARNs show an account number), Cloud Insights > Inventory (account
  number) and Settings ("Update Limit" is a setting change): view only [verified 2026-12-06].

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
probe template are in `agents.md`.

**2026-12-06, Assistant, Default mode** (one question per new thread):

| Agent | Prompt (short) | Result | Completion line |
|---|---|---|---|
| ThousandEyes Agent | Which ThousandEyes tests are currently alerting? | data: 14 tests, 16 alerts | 30 s |

**Product-side AI (2026-12-06):** **Summarize Event** failed once ("I couldn't retrieve the event summary"), then
answered 10 minutes later in 14 s (San Jose AS 109 event: "Agent To Agent Connection Failed errors, accounting
for 72% of the problems"). Explain selection is denied for this account (`thousandeyes-pages.md`, A10) [verified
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
  Control stayed signed in; it was signed in again off camera (`cross-launch.md`) [verified 2026-12-08].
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
