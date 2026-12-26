# Cisco Cloud Control: Workflows, webhooks, and the Exchange

- **Last verified:** 2026-12-08. Each fact keeps its own date.
- **Level:** Filmed 2026-11-16: Rules, webhook type > Exchange search > Meraki Restrict Client BW, webhook driven
- **Also called:** Cisco Workflows, Automation
- What every job needs is in `../PLATFORM_MAP.md`; signing in again, the top bar, and menus are in `navigation.md`. Name tags (rc1, rc2, rehearsal, take), A-numbers, and
  S-numbers are explained in `history.md`.

## What lives where

- Sidebar: Exchange, Workspace, Run Monitoring, User Tasks, Targets, Variables, Rules [verified 2026-12-06].
- **Workspace: 72 workflows** [verified 2026-12-06]. **Changed:** 77 on 2026-11-16. Statuses include Validated,
  Invalid, Created, "Duplicate completed", "Export completed", "Import completed" (likely the last bulk operation,
  not run results; hypothesis). Pitch-relevant titles (names only): "Check Switch Code Versions Across Network",
  "Check Software Version for All Devices in Inventory", "Catalyst-Switch-Upgrade", "Device Discovery to Inventory",
  "Catalyst Discovery and Meraki Onboarding", "VTY Configuration Hardening", "Post Incident Report", "Run Ping from
  Meraki Device", "Remediate Webex Performance Degradation", "Quarantine a Rogue Client", and the lab's fault
  workflows "AP-Reboot", "Power on 9200 Switch", "Shutdown 9200 Switch", "Reduce-APs-Signal".
- **No Run control for this login:** the editor shows only "Used by", "View runs" and a gear; the side panel's More
  Actions offers "View in new tab", "Used by", "View runs" [verified 2026-12-06]. Running a workflow is not possible
  in this tenant for this user.
- Editor ("View workflow", 12.8 s), "Check Switch Code Versions Across Network": Start, Get Organizations (Meraki),
  Find Organization ID, Get Firmware Upgrades (Meraki), Format Report (Python), Set Output Report, error branches,
  End; all reads, no target. The activity palette lists Catalyst Center, Catalyst SD-WAN, FMC, Intersight, ISE,
  Meraki, Nexus Dashboard, ThousandEyes, Nexus Hyperfabric, ServiceNow, Splunk, Webex Control Hub, Terraform,
  Ansible, Infoblox, NetBox and more. Two Meraki tiles render their titles as black bars [verified 2026-12-06].
- **Run Monitoring:** "Reset all" shows **1,245 runs in 1 month** (1,241 on 2026-11-16). At 22:04 the newest were
  AP-Reboot **Running** (started 10:00 PM, rule "Daily Run - Every 2h"), Power on 9200 Switch at 9:47, 9:18, 8:49,
  8:20 PM, Shutdown 9200 Switch 8:45 PM, AP-Reboot 8:00, 4:00, 2:00, 12:00 (each about 20 minutes); all scheduled
  [verified 2026-12-06]. These are the lab's own fault injections, not remediation. A completed run's side panel
  works; "View run details" says "Workflow Instance Not Found. Please contact ... to request the required roles."
  and the running row says "Something Went Wrong" [verified 2026-12-06].
- **Rules:** 4 Schedule rules ("Daily Run - Every 10min", "Power on Switch", "Power off Switch every two hours",
  "Daily Run - Every 2h"); History 120 matches; 21 system Calendars; **Webhooks 1** (a demo login's test webhook,
  11/21; "No Webhooks found." on 2026-11-16) [verified 2026-12-06].
- **Targets** 17 (same as 2026-11-16); **Variables** (first look): six globals including an array "mexico_aps" and
  RF-profile strings, which ties the lab's AP fault workflows to Mexico City (likely); **User Tasks** 0
  [verified 2026-12-06].
- Exchange not reopened: search "webhook" returned 7 items including "Meraki Restrict Client BW -
  Webhook_Driven" (Cisco Verified) [verified 2026-11-16].
- **Earlier Workflows readings:** Workspace 49 workflows on 2026-09-24 and 77 on 2026-11-16, including other users'
  test items; a row opens a read-only side panel and View workflow opens the editor [verified 2026-11-16]. Run
  Monitoring 1,201 runs in 30 days on 2026-09-24 and 1,241 on 2026-11-16, almost all from Schedule rules [verified].
  Rules > Automation Rules: 4 rules, all type Schedule; the Type filter offers Approval Task, Email, Schedule,
  Webhook [verified 2026-11-16]. User Tasks: Approvals and Prompts tabs, 0 tasks, "No User Tasks found." [verified
  2026-11-16]. Targets: 15 on 2026-09-24; 17, all Valid, on 2026-11-16, including Cisco ISE, Identity Fabric, Meraki,
  a PseudoCo Meraki organization, a Catalyst SD-WAN test target, a Cisco Inventory target, several HTTP targets, and
  AI endpoints; the Type list includes Splunk Platform Endpoint, ServiceNow Endpoint, and Webex Control Hub Endpoint,
  but no Splunk target exists [verified 2026-11-16]. Exchange: Meraki webhook items are marked Cisco-Managed, and the
  Integration filter with ISE returns no Exchange workflows [verified 2026-11-16]. Editor fields render disabled and
  Exchange Install buttons are disabled for this login [verified 2026-11-16].

## Real, staged, or empty

| Item | Status | Last verified | Notes |
|---|---|---|---|
| Scheduled faults (AP reboots, switch shutdown) | real, lab-made | 2026-12-06 | Workflows Run Monitoring: AP-Reboot on rule "Daily Run - Every 2h" (running at 22:04), Power on / Shutdown 9200 Switch about every 30 minutes; Meraki unreachable C9200-Access-1 20:44 to 20:55 and auto-resolved in Meraki and Cloud Control; CW9162-AP-2 unreachable 22:04, back 22:20; Data Fabric listed it Offline at 22:17; Catalyst Center AP Reboot Crash times advance |
| Webhook receiving (Workflows > Rules > Webhooks) | 1 test webhook now | 2026-12-06 | "No Webhooks found." on 2026-11-16 (capability present, none configured); a demo login's test webhook dated 11/21 on 2026-12-06 |
| Webhook automation rule | absent | 2026-12-06 | All 4 rules are Schedule (2026-11-16 and 2026-12-06) |
| Approval inbox (User Tasks) | empty | 2026-12-06 | Approvals and Prompts tabs, 0 tasks (2026-11-16); User Tasks 0 on 2026-12-06 |
| Request Approval step in workflows | absent in those read | 2026-09-24 | Documented (docs 2026-11-16); none of the workflows opened had one |
| "Agentic Workflows" catalog items (Quarantine User Login Remediation, Cisco Secure Access Remediation) | staged | 2026-11-16 | Validated and well described, but the steps opened are Sleep activities with no target; no runs in 30 days (L84); not rechecked |
| "Quarantine a Rogue Client" | staged (hypothesis: enforcement missing) | 2026-11-16 | Its "Quarantine the Rogue client" step only updates a variable; no apply-policy call seen. Still listed in the Workspace on 2026-12-06 |
| "Meraki Restrict Client BW - Webhook_Driven" (Exchange) | real, not installed | 2026-11-16 | Cisco Verified (partner authored and supported). Details page documents body fields, outcomes, release, and limits; showable without installing (L85) |
| "Remediate Webex Performance Degradation" | real write | 2026-09-24 | Changes Meraki traffic steering and posts to Webex with no approval step |
| Scheduled faults, earlier reading | real, lab-made | 2026-09-24 | "AP-Reboot" runs every 2 hours "to trigger device unrechability events"; "Power on 9200 Switch" and "Shutdown 9200 Switch" cycle a switch. Run Monitoring was still all scheduled runs on 2026-11-16 |

## Slow steps

| Step | Time | Last verified |
|---|---|---|
| Plus menu Workflows list to its failure | about 50 s | 2026-12-07 |
| Workflows Workspace; editor; Run Monitoring | 12.6 s; 12.8 s; skeleton rows about 40 s | 2026-12-06 |
| Exchange | about 6 s | 2026-11-16 |

## Documented, not seen in this tenant

- AI Canvas workflows run in Default mode only: "AI Canvas workflows are available in Default mode. They are not
  supported in Reasoning mode." [September 2026 job's sources]. In that September build the canvas plus menu had no
  Workflows item and the action detail had no Assign, Resolve, or Dismiss [2026-09]; re-check before saying either.
- Running a workflow: this login has no Run control; run details need roles it lacks [verified 2026-12-06].
- Workflows webhooks, rules, Request Approval, limits [docs 2026-11-16, Workflows page "Updated November 6, 2026"
  (S11); the earlier map's date "2026-10-27" was wrong, per the cloud-control-pitch job's research comparison].
  Workflows agent "is in beta, and it supports Default only" [S5].
- **Workflows webhooks, in detail** (Cloud Control Workflows documentation, page "Updated November 6, 2026"; quotes and
  URLs are in the `splunk-ccc-remediation` job's sources) [docs 2026-11-16]:
  - Workflows > Rules > Webhooks > New webhook gives a Webhook ID, API key, and URL. POST to it with the
    `x-automate-api-key` header (preferred) or an `api_key` query parameter; it answers 202 with no body. Limits: 30
    webhooks per organization, 10 triggers per minute per event, 5,000 per day, 1 MB payload, 60-minute maximum run.
    Webhook API keys expire after one year by default.
  - A Webhook rule checks headers or body values (ALL, ANY, or Advanced) and maps the request body to one string
    workflow input; one webhook can start several workflows.
  - Request Approval pauses a run for approvers chosen by role or email, with a minimum number of approvals. If the
    request expires, the run resumes, so the workflow must branch on the answer.
  - Availability: "Generally Available in the United States only". The Workflows agent in AI Canvas is beta.
    Workflows are not supported in Reasoning mode.
