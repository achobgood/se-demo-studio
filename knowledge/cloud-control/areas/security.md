# Cisco Cloud Control: Security area

- **Last verified:** 2026-12-06. Opened from the product menu (Products > Security) at `security.cisco.com`, same
  tab, inside the Cloud Control top bar. Signing in again is in `navigation.md`, cross-launch
  timing in `cross-launch.md`, the Assistant in `home-assistant.md`; `history.md` explains the name tags (rc1, rc2,
  rehearsal, take), A-numbers and S-numbers. The rules for every fact are in `knowledge/README.md`.
- **Product:** Security Cloud
- **Also called:** Security Cloud Control, SCC, Secure Firewall, Firewall, FMC, FTD, Multicloud Defense
- **Family:** security
- **Level:** Mapped

## Navigation

- The launch passes through an authorize redirect (15 to 32 s) with no sign-in page; the Chrome extension needed
  that site allowed separately on 2026-11-16 [verified 2026-12-06].
- **Licensing on the landing page:** the Home dashboard's Smart Licensing card reads "1 virtual account Out of
  Compliance" (Traps); the Smart Licensing Dashboard under Insights & Reports was not opened. Multicloud Defense
  Add Account is tenant administration [verified 2026-12-06].

## What lives where

- **Home dashboard** (about 15 s; 21:35 and 21:47): "Top Insights & Alerts 43 Active Insights" (Connections Rate
  (CPS) Anomaly cards on site FTDs, 93 to 95 days old); Multicloud Defense (11 Applications not protected, 32
  VPCs/VNets not protected); "39 Total Devices"; Smart Licensing 1 virtual account Out of Compliance;
  Configuration States 14 Not Synced, 1 Conflict Detected, 3 Synced; Rules card 5,864 total, 952 unhealthy (16%),
  Shadowed 305, Redundant 158; Feature Adoption 12 features, 5 not adopted [verified 2026-12-06]. At 22:48 and
  22:55 (Firewall > Dashboard): **44 Active Insights**, the same Rules numbers, 39 Total Devices, and a Policy Change
  Impact Analyzer card "Analysis needed 12 devices" [verified 2026-12-06]. The launch passes through an authorize
  redirect (15 to 32 s) with no sign-in page.
- **AgenticOps Insights Summary** ("All Insights", 21:36): "50 Insights in last 24 hours; Active: 40; Resolved: 10";
  ring by category Operations 13, Traffic & Capacity 17, Configuration 20; groups include Software upgrade
  recommendation 13 and Access control policy anomaly 7 [verified 2026-12-06]. At 22:51 and 22:58: 51 in 24 hours,
  **Active 41**, Resolved 10, Critical 1. The dashboard's active count stays exactly 3 higher (44 vs 41; likely all
  active vs last 24 hours): A19, closed both true. These are rule-based insight lists, not chat.
- **Capacity and Trend Analyzer** (Insights & Reports; about 25 s to render): dial "Total 14 Devices", **10 Healthy, 4
  Needs attention**, a time ring from Past 48 hrs to Next 90 days; top impacted Atlanta-FTD1, Paris-FTD1,
  Bangalore-FTD3; "Traffic anomaly 4 Devices"; **"No potential issues are forecast for the near future."**; device
  cards with CPU, memory, throughput [verified 2026-12-06, 22:50]. Page text loads late; read from a screenshot.
- **Multicloud Defense** dashboard (25 s): 2 cloud accounts (AWS, Azure), 59 instances, exfiltration attempts (6
  instances), malicious IP denies; its system log repeats a Critical "not yet ACTIVE" gateway line every minute
  (keep off camera). Add Account is tenant administration [verified 2026-12-06].
- **Software Upgrade Planner** (expand Software upgrade recommendation > MexicoCity-Campus-HA): "Requires upgrade",
  Secure Firewall 3140 on 10.0.0; suggested 10.0.3 (7 security fixes, 5 bug fixes, about 40 min downtime) or 10.1.1;
  CVE table (7 High); "Last updated: 5 hours ago"; no upgrade button [verified 2026-12-06].
- **Security Devices:** "22 of 22" in both the Firewall list and the platform list (22:52, 22:58); Munich-ASA
  "Conflict Detected"; 5 Pending, 3 Synced, the rest Not Synced [verified 2026-12-06]. The dashboard's 39 devices
  comes from neither list, and its Configuration States sum to 18 (A20, open).
- **Policy Analyzer and Optimizer** (21:37, 22:49, 22:56): 5,837 rules, 946 unhealthy (16.2%), 1,308 anomalies
  (Shadowed 300, Expired 54, Mergeable 671, Redundant 155); 14 access control policies; no "last analyzed" time;
  **"Sync policies"** is a state change [verified 2026-12-06]. Disagrees with the dashboard Rules card (5,864 / 952),
  and each has held its own numbers since 21:35: A18, closed as a real, stable conflict. Never show both.
- **Agent Workforce (BETA) > Agents:** Elephant flow agent, Firewall Insight Agent, Policy Copilot, VPN agent.
  Conversations: "Displaying 30 of 13302 results" across all shared users; **every row has "Delete thread"**, even
  other users' rows; the Created by column shows real employee addresses [verified 2026-12-06]. Never open it on
  camera.
- Insights & Reports menu also lists Capacity and Trend Analyzer, Policy Change Impact Analyzer (BETA), Best
  Practices, Feature Adoption, Application Insights, Compliance Posture (BETA), Smart Licensing Dashboard (not
  opened) [verified 2026-12-06]. Security sidebar products: AI Defense, SD-WAN, Firewall, Hypershield, Multicloud
  Defense, Secure Access, Secure Workload, Talos Threat Intel Center; only Firewall and Multicloud Defense opened.

## Actions that change state

The tenant is shared: other demo users see every one of these. Agree in the interview which ones the job may
use, and log each in `logs/state_changes.md` with the real clock time.

- **Security:** Sync policies; Delete thread on agent conversations [verified 2026-12-06].

## Agent probe results

Probe each agent the story needs, in a new thread, before building on it (L9). Shell-level probes and the
probe template are in `agents.md`.

**2026-12-06, Assistant, Default mode** (one question per new thread):

| Agent | Prompt (short) | Result | Completion line |
|---|---|---|---|
| Firewall Agent | Which FTD devices are unlicensed or out of compliance? | data: "All 19 FTD devices are out of compliance, and none are unlicensed." (18 on a Dec 4 shared thread) | 47 s |

## Slow steps

| Step | Time | Last verified |
|---|---|---|
| Security dashboard; Capacity and Trend Analyzer | 15 to 32 s; about 25 s | 2026-12-06 |

## Traps

- **Licensing on screen:** the dashboard's Smart Licensing card ("Out of Compliance") reads as a licensing or
  entitlement claim if filmed by accident [verified 2026-12-06].
- **Delete controls on other users' content:** Security agent Conversations "Delete thread" on every row
  [verified 2026-12-06].

## Evidence that is easy to overstate

Planning notes for storyboards and claim checks. Do not copy these "X is not Y" lines into narration (L98).

- Security 39 devices vs 22 listed (A20, open); 44 active insights vs Active 41 in 24 h (A19, closed: different
  windows, likely); rules 5,864 vs 5,837 (A18, closed: a real, stable conflict; never show both) [verified
  2026-12-06].

## Not yet explored

- Firewall pages beyond the planner, analyzer, and capacity analyzer (Policy Change Impact Analyzer, Best
  Practices, Compliance Posture, Events & Logs, device detail); AI Defense, SD-WAN, Hypershield, Secure Access,
  Secure Workload [as of 2026-12-06].
