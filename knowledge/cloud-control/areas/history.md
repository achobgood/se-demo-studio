# Cisco Cloud Control: sources, name tags, what changed, documented but not seen, not yet explored

- **Last verified:** 2026-12-08. Each fact keeps its own date.
- **Level:** Reference
- What every job needs is in `../PLATFORM_MAP.md`; signing in again, the top bar, and menus are in `navigation.md`.

## How these notes were made

- **Last verified:** 2026-12-08 (recorded takes, 14:28 to 15:21 EST). Before that: 2026-12-07 evening re-checks
  (22:26 to 22:57) and look-only rehearsals (23:38 to 00:22 into Dec 8); AI surfaces 2026-12-07 (10:18 to 13:44);
  census 2026-12-06 (about 19:27 to 23:35 EST). Each fact carries its own date; older dates are older observations
  kept because nothing later contradicted them.
- **Environment:** dCloud instant demo "AgenticOps with Cisco Cloud Control", organization PseudoCo (fictional
  data), at `cloud.cisco.com`. Shared with other demo users; the lab regenerates data, injects faults on a schedule,
  and auto-resolves actions, so every count below is a snapshot.
- **Identity and role:** the shared dCloud demo login (`sec_ops_user_NN` pattern). Read-only for configuration in
  Cloud Control and in the cross-launched products (Intersight role "demo-role-read-only"; Collaboration Control Hub
  "Read-only admin"; Workflows editor fields disabled on 2026-11-16) [verified 2026-12-06 unless dated].
- **Layout:** the one large map was split into these pages on 2026-12-26 with no fact changed; readings were moved word
  for word.
- **Source jobs** (job folders in the jobs copy; `scripts/find-notes.sh cloud control` lists them):
  `cloud-control-se-demo` (2026-09-24), `cloud-control-platform-research` (2026-10-01, 2026-10-02, 2026-11-16),
  `splunk-ccc-remediation` (2026-11-16), and `cloud-control-pitch` (2026-12-06 to 2026-12-08: twenty-five census
  explorer reports, four AI sessions, two re-checks, rehearsals and ten recorded takes). The finished September demo
  is in this repo at `examples/cloud-control-se-demo/` (its `DEMO_MAP.md` holds more September
  detail).
- **Started from:** the knowledge copy dated 2026-11-19 (its facts last verified 2026-11-16). Facts in the knowledge
  copy that the cloud-control-pitch job's map did not carry are kept here with their own dates.
- **Name tags:** "rc1" is the cloud-control-pitch job's look-only re-check and "rc2" its AI and Actions re-check, both
  on the evening of 2026-12-07; "rehearsal" is its look-only rehearsals (2026-12-07 23:38 to 2026-12-08 00:22);
  "take" and "take sheet" are its recorded takes of 2026-12-08. A-numbers (A1 to A54) are entries in that job's
  anomaly log, and S-numbers are its list of official sources (fetched 2026-12-06, page dates in brackets).

Labels: **verified** = seen in the UI on that date; **docs** = official documentation only; **absent** = looked for
in the tenant and not found on that date; **hypothesis** = inferred, not checked. Re-check every fact live before a
storyboard depends on it (L90). Paths in backticks help you recognize where you are; get there by clicking the
product's own menus (L88).

## Changed since 2026-11-19

- Top bar contents; Home lost its "top 3 actions" cards; the Licensing top-bar button is gone.
- Product menu adds Data Fabric, Marketplace, Studio, Token Management under Platform Services.
- Meraki opens inside the Cloud Control shell (about 8 to 11 s), not outside it (20 to 30 s).
- Inventory insight cards replaced: no non-compliant, stale-telemetry, or missing-version cards.
- Intersight 80 servers (53 on 2026-10-01); Nexus Dashboard 7 clusters, 19 nodes, 18 fabrics, 86 switches (5, 13,
  13, 58 on 2026-10-01).
- ThousandEyes, Firewall, Intersight, and Hyperfabric agents answer in Default mode (all errored on 2026-09-24).
- Canvas plus menu now has Workflows (absent 2026-09-24); Reasoning swaps it for Skills.
- A saved Reasoning card shows "Investigation limitations" (not seen in 2026-09 builds). Plan review still not seen.
- Splunk is three stacks; Enterprise Security 8.7 with Mission Control exists (absent 2026-11-16).
- Collaboration Control Hub Troubleshooting opens (did not on 2026-10-01).
- Catalyst Center is reachable by cross-launch from a Meraki organization (not seen before).
- New hazards: the AI "access check" outage (21:37 to at least 22:20), Chrome-wide hangs (21:16 after a Catalyst
  Center Inventory click; 22:26 from one dead tab; 23:02 Catalyst Center Inventory with no click; 23:31 a Meraki
  tab), sign-in tokens in launch addresses, Meraki agent-managed alerts
  that start an analysis on click.
- Nexus Dashboard in Cloud Control has a **Cluster Detail Panel** (advisories, anomalies, nodes, fabrics), a
  fabric detail panel, and a switch detail panel (model, firmware, uptime); none was described before.
- Inventory "View in Nexus Hyperfabric" lands on the switch's own page in a new tab (6.2 s).
- Workflows: 72 workflows (77 on 2026-11-16), 1,245 runs, 1 webhook (none before); still no Run control.
- Identity side navigation renamed "Endpoints" to **Devices** and "ISE Monitoring" to **ISE**.
- Network App Impact and Agent Observability, which worked on 2026-10-01, now say they are unavailable; Studio
  says it cannot verify permissions; "More Cisco Products" is gone from the menu.
- Data Fabric (new): an overview and a Network-to-App Intelligence page over Meraki and ThousandEyes data.
- **2026-12-07:** the AI works again (the access-check outage cleared overnight). Working: Assistant Default and
  Reasoning, Canvas answers, plus-menu Prompts (139) and Agents (15), the @ picker, Data Fabric Search. Failing:
  Canvas Generate summary ("Bad Gateway"), action follow-ups (Deep Network Model DTA error), the plus-menu Workflows
  list, Studio, Agent Observability, Network App Impact. Two front-end builds served (top bar with or without Splunk,
  Collaboration Control Hub, Nexus Dashboard; the "top 3 actions" cards are back in one). Intersight's sng-ai1-srv5
  FRU alarms were acknowledged by another user (server Healthy). Nexus Dashboard Clusters 6, SNG-ND-AI once.
- **2026-12-07 evening and 2026-12-08:** the shared login's Meraki language was switched to Japanese by someone and
  set back to English (A51); the BLR-Access1 action's saved analysis was regenerated twice (A52); **Actions "Reset
  all" also auto-selects the first row** and started a first-open analysis that failed with no request blocking
  (rc2); no action with ThousandEyes evidence exists; the Inventory drawer's Topology preview re-expands on every
  open; LON-ND2's anomalies are no longer led by BGP (lon-aci2's still are); Nexus Dashboard Fabrics 16 and switches
  72 (the duplicate is gone); the ThousandEyes path view first shows an in-progress round; the Cloud Control sign-in
  expired overnight and ThousandEyes asked for a sign-in twice on 2026-12-08.

## Documented, not seen in this tenant

Docs are the cloud-control-pitch job's sources (S-numbers, fetched 2026-12-06, page dates in brackets) unless marked.
- Inventory "AI Insights" status type with "Ask assistant" on each insight; asset "Issues" tab; suggested searches
  such as "Show assets with critical PSIRTS"; saved searches [S3, "Updated December 4, 2026"]. All absent on
  2026-12-06 (two explorers).
- Reasoning "Plan review" [S5, "Updated November 19, 2026"]; not seen on 2026-09-24 or 2026-12-06.
- Inventory sync every 5 minutes for Nexus Dashboard, Hyperfabric, ISE; every 60 minutes for Meraki, Catalyst
  Center, ThousandEyes and others; assets removed after 3 days of inactivity [S3].
- Help > TAC Support > Open Support Case, optionally with visited pages [S2]: in the tenant it opens a sign-in
  popup, so the form was not seen. Audit Log exists (not showable); the AI training preference is admin-managed and
  greyed, its state unclear [S5, S9; verified 2026-12-06].
- Licensing "Purchases and transactions" and expiration views [S6]: the tab is disabled on the one record opened,
  and no expiration column or filter exists [verified 2026-12-06].

## Not yet explored

As of 2026-12-06, about 23:40, after the sixth explorer wave of the cloud-control-pitch job's census. That job closed
the product rows as covered at 23:09 and Identity after its last wave; only the AI rows stayed open. These are the
sub-pages not reached (each product's own list is in its `areas/` file):
- **AI steps:** covered on 2026-12-07 by four AI sessions and rc2 (see `agents.md`); the two-agent
  question and Inventory AI search were run that evening and recorded on 2026-12-08. Still not reached: the
  Reasoning-mode plus menu (Skills), the Nexus Dashboard Agent, Reasoning on a canvas, Canvas Share, a
  Meraki-scoped action follow-up, a retry of a failed first-open action analysis, Data Fabric chips other than the
  one approved, Splunk ES and ITSI from the product-menu submenu.
- Identity Users (people and emails), Posture and Compliance views, application and agent detail pages; Admin
  Console Tenants, Domains, Identity Providers (tenant administration, skipped); Workflows Exchange recheck.
- Any write path that needs a role this demo login does not have (webhook, rule, run) [2026-11-16, 2026-12-06].
- Still open from the 2026-11-16 list: Models, IQ, whether Reasoning mode fixes the SD-WAN agent error, and whether
  ISE containment actions are available in Cloud Control Workflows (a Cisco ISE target exists; ISE actions are
  documented only in another product's catalog).
