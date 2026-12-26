# Cisco Cloud Control: ThousandEyes, readings page by page before 2026-12-21

- **Last verified:** 2026-12-08. Each fact keeps its own date.
- **Level:** Filmed 2026-12-08: the Mexico City uplink test > loss chart > path view; the Tests widget is the way in without the picker
- What every job needs is in `../PLATFORM_MAP.md`; signing in again, the top bar, and menus are in `navigation.md`. Name tags (rc1, rc2, rehearsal, take), A-numbers, and
  S-numbers are explained in `history.md`.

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
