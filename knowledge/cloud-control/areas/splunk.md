# Cisco Cloud Control: Splunk area

- **Last verified:** 2026-12-07. Opened from the Cloud Control top bar (Splunk dropdown) or the product menu
  (Products > Splunk), one of three stacks. Sign-in is in `../PLATFORM_MAP.md`, cross-launch
  timing in `cross-launch.md`, the Assistant in `home-assistant.md`; `history.md` explains the name tags (rc1, rc2,
  rehearsal, take), A-numbers and S-numbers. The rules for every fact are in `knowledge/README.md`.
- **Product:** Splunk
- **Also called:** Splunk Cloud, ITSI, Splunk Enterprise Security
- **Family:** observability
- **Level:** Filmed 2026-11-16: launcher > Splunk > the Agentic Security Operations Center workspace

## Navigation

- Three stacks: base, Enterprise Security, ITSI (the dropdown lists them; addresses in the shell's Navigation).
  On builds without the Splunk top-bar button use grid > Products > Splunk [verified 2026-12-07].

## What lives where

- **2026-12-07:** with no Splunk on the top bar, grid > Products > **Splunk** opens a submenu of the three stacks.
  The base stack opened in the same tab in about 25 s on Secure Networking Essentials > Insights Workspace "Secure
  Networking Executive Insights" (ZTA auth failure rate 29.3% Critical, Degraded digital paths 45 Critical),
  **without the Cloud Control bar**; Splunk's header shows the shared login address (crop). Browser Back returns to
  Cloud Control [verified 2026-12-07].

- **ITSI** (`itsi.` stack; 26 s): Home "Welcome, <demo user>!", Top 10 Services (Infrastructure - SJ, ESXI, San Jose
  DC High
  30; Forde, Buenos Aires Medium 50). **Alerts and Episodes > Episode Review:** 1,425 episodes in the last 12 hours
  (after about 40 s), titles including "Port not forwarding traffic due to access policy", "Application performance
  degradation detected by ThousandEyes", "Device C9200-Access-1 ... offline", "Misconfigured DNS", all Unassigned
  [verified 2026-12-06]. That these come from Cloud Control's connected sources is a hypothesis (the source field
  was not opened). Owner, Status, Severity edits are state changes. Service links open new windows.
  - At 22:32 to 22:37: Home's Top 10 Episodes is populated, but some titles are **raw template text ("%title%",
    "%description%") or raw JSON**, and a second fictional company ("AcmeCorp") appears; Episode Review 1,426. An
    episode pane offers "Run analysis" (EventIQ Diagnose, AI; a state change). **Service Analyzer** (Default
    Analyzer, 28 s): 30 services, 42 KPIs; the Mexico services (Firewalls - MX, Infrastructure - MX, End Clients -
    MX) read 100 and Network - MX 82.5. The glass table "PseudoCo" shows Mexico City Campus 100. Service Analyzer
    and the glass table **render light**; the Glass Tables list shows a real employee address (owner column);
    Deep Dives is empty [verified 2026-12-06]. ITSI's green Mexico City is a different measure from ThousandEyes and
    Control Hub; never cut between them.
- **Enterprise Security** (`es.` stack): modal "Welcome to Splunk Enterprise Security 8.7", edition **Premier**
  (lists AI SOC Analyst, Automation Builder Agent, Detection Builder Agent, Agentic Workflow Builder (Alpha)).
  **Mission Control > Analyst Queue:** one finding group "24 hour risk threshold exceeded for system=<lab IP>", score
  1500, **AI Disposition "True Positive"**, Urgency High, New [verified 2026-12-06]. **Changed:** ES and Mission
  Control were absent on 2026-11-16 (SOAR not checked tonight). The **welcome modal returns every session** (seen
  again 22:38; its X has no accessible name); launch took 45 s at 22:38. Security posture page: one finding, Threat
  1, everything else 0 (thin) [verified 2026-12-06].
- **Base stack** (`cisco-dcloud.` stack): Secure Networking Essentials > **Insights Workspace** ("Secure Networking
  Executive Insights"). At 22 s most tiles read 0; **at about 40 s** they fill: ZTA auth failure rate 29.5% Critical,
  **Degraded digital paths 44 Critical** (Agentic Ops), HMF blocked flows 1.4K; ThousandEyes tiles (BGP path changes
  18K, Test Health Summary 44, latency by agent 157 ms peak); a **Secure Network Command Map** with Mexico City,
  Buenos Aires, Forde, Miami, Stockholm, San Francisco [verified 2026-12-06, 22:25]. That the 44 degraded paths are
  the same ThousandEyes tests Cloud Control shows is a hypothesis. Apps menu lists Cisco networking, Intersight and
  Meraki add-ons. Other workspaces were seen on 2026-11-16 (Zero Trust Access, Network Resilience, Agentic Security
  Operations Center, Security Operations, Executive Briefing).
- **2026-11-16:** landed in Splunk Secure Networking Essentials, last-used workspace. The workspace switcher held
  Secure Networking, Zero Trust Access, Network Resilience, Agentic Security Operations Center, Security
  Operations, Executive Briefing. "Agentic Security Operations Center" is telemetry panels (DNS, Firewall Threat
  Defense, Zeek, DHCP), several at zero, with no incident or decision objects. Splunk renders dark whatever the
  Cloud Control theme [verified 2026-11-16].

## Real, staged, or empty

| Item | Status | Last verified | Notes |
|---|---|---|---|
| Splunk ES Mission Control | present | 2026-12-06 | Was absent 2026-11-16 |
| Splunk Enterprise Security, Mission Control, SOAR, earlier reading | absent | 2026-11-16 | Searched the Splunk apps panel for "secur", "soar", "enterprise", "mission". ES and Mission Control present on 2026-12-06; SOAR not checked |
| Splunk target in Workflows | absent | 2026-11-16 | |

## Actions that change state

The tenant is shared: other demo users see every one of these. Agree in the interview which ones the job may
use, and log each in `logs/state_changes.md` with the real clock time.

- **ITSI:** episode Owner, Status, Severity; an episode pane's "Run analysis" (EventIQ Diagnose, AI). The ES
  welcome modal is likely session-only [verified 2026-12-06].

## Slow steps

| Step | Time | Last verified |
|---|---|---|
| Splunk base Insights Workspace | about 40 s until the tiles fill (zeros at 22 s) | 2026-12-06 |
| Splunk ITSI or ES; ITSI episode count | about 22 s; about 40 s | 2026-12-06 |
| Splunk shell, then panels | about 6 s, then about 20 s | 2026-11-16 |

## Traps

- **First-visit modal:** "Welcome to Splunk Enterprise Security 8.7" (X; returns every session) [verified
  2026-12-06].
- **Light pages:** ITSI Service Analyzer and the ITSI glass table render light inside the shell [verified
  2026-12-06].
- **Template leaks:** ITSI episode titles "%title%" and raw JSON; avoid the Episode Review list on camera [verified
  2026-12-06].
- The Home action named "Splunk Alert" is a ThousandEyes HTTP Server alert with that rule name [verified 2026-12-06,
  2026-11-16].
- Redaction: the Splunk top bar shows the demo login's email address [verified 2026-11-16].

## Documented, not seen in this tenant

- Splunk Cloud Platform 10.5 or later on US Commercial AWS for the Splunk connection [docs 2026-11-16, S1 text].
- Splunk's built-in webhook alert action has no documented custom headers; a Splunk SOAR playbook (HTTP app "post
  data") can send them. No packaged Splunk-to-Cloud Control remediation integration was found; the documented
  integration is sign-on, cross-launch, Splunk data and skills in AI Canvas, and the AI Assistant [docs
  2026-11-16].

## Not yet explored

- Base workspaces other than Insights, ITSI episode tabs and Dashboards, ES Analytics, Security content and
  finding detail [as of 2026-12-06].
- Raw Splunk searches, and whether a Splunk webhook alert sends the headers a Cloud Control webhook requires [as
  of 2026-11-16].
