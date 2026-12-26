# Cisco Cloud Control: Identity and ISE Health Dashboard

- **Last verified:** 2026-12-08. Each fact keeps its own date.
- **Level:** Mapped
- **Product:** Identity (ISE)
- **Family:** security
- **Also called:** ISE, Identity Services Engine
- What every job needs is in `../PLATFORM_MAP.md`; signing in again, the top bar, and menus are in `navigation.md`. Name tags (rc1, rc2, rehearsal, take), A-numbers, and
  S-numbers are explained in `history.md`.

## What lives where

- Side navigation: Dashboard, Users, Applications, **Devices**, Agents, Non-Human Identities, Checks, Integrations,
  **ISE**, System Logs, settings gear [verified 2026-12-06]. **Changed:** "Endpoints" and "ISE Monitoring" on
  2026-10-01.
- Overview: Organization Posture Score 80 Good, flat over 30 days; recommendations for human identities (853 users
  who never signed in), non-human identities, and MFA (378 users without MFA) [verified 2026-12-06, 23:11 and
  23:18]. The Checks list says "Never Logged In" 856 failing (23:14): A37, open; narrate neither number.
  Other dashboard views: Threats is almost all zeros; Operations "4 of 4 Providers Synced" (AD, Duo, Entra ID, ISE),
  with AD averaging 0 records although its collection reads "Success" (A39, both true, likely); ISA Reports "Inactive
  1,243" where Overview and Checks say 383 inactive internal users (A38, likely different definitions). Posture and
  Compliance views not opened [verified 2026-12-06, 23:20 to 23:21].
- Applications: 28 (Duo 19, Entra ID 9); top by logins "Secure Access PseudoCo.com - Single Sign-On" (94) and "Secure
  Access PseudoCo - VPN" (44); one tagged Agentic. **The "Sensitive" toggle on every row is a state change**, as are
  Saved Filters and share [verified 2026-12-06, 23:12].
- **Agents and Non-Human Identities** show the same 6 identities (Duo 5, Entra ID 1): a Claude Code client, MCP
  clients, and a Copilot connector with 1 failing check. Two rows carry what looks like another lab user's client
  name: blur or avoid [verified 2026-12-06, 23:13 to 23:14].
- **Checks:** 75 (Critical 25); failing include NHI with No Owners Assigned 1, Never Logged In 856, Inactive Users
  383, No MFA 378. The check detail lists frameworks (MITRE ATT&CK, OWASP NHI, NIST CSF, CIS). **"Run checks now",
  "Request check", "Add", "Add tag", "Check Settings", "Notification Settings" are state changes**; the readonly
  role is refused for at least "generateChecksReport" [verified 2026-12-06, 23:14 to 23:15].
- **System Logs:** 136,542 events; Failure filter 1,240; Admin triggered 19,702, many of them ISE proxy commands
  logged by `graphql-mcp` (hypothesis: the Assistant's live path into ISE). Filters or scrolling expose other demo
  logins' emails as initiators: never film past the first rows [verified 2026-12-06, 23:15 to 23:16].
- Devices: 133 devices (Duo 80, Cisco ISE 51, Microsoft Entra ID 2); ISE-sourced rows last seen Aug 13, 2026 while
  the ISE agent is live (A40, both true, likely). These are endpoints and user devices, not network assets; the
  drawer has no switch, port, site or Inventory link [verified 2026-12-06, 23:16].
- **ISE** (click "ISE"; lands straight on the one deployment; **26 s to settle: pre-load before filming**): "ISE
  Health Dashboard", ISE Agent Connected, last heartbeat 56 s ago, uptime 115 days, "Update available"; deployment
  "PseudoCo ISE" 3.4.0.608 Patch 1, one Standalone node, 13 sessions, average auth latency 0.73 ms (0.83 ms at about
  22:20), 24-hour latency and session charts, node CPU 8.3%, memory 67.4%, RADIUS requests 92. All inside Cloud
  Control, no portal jump. **The gear and "Connect another deployment" are configuration: never click.** Blur the
  admin IP and the instance ID in the address [verified 2026-12-06, 23:17; same deployment 2026-10-01].
- Users (people and emails) and Tenant Settings: not opened, never film.
- Integrations: PseudoCo AD Connected with 0 records, last collected Aug 21, 2026; Duo 117 records; Entra ID 0;
  ISE 25 records, collected Dec 7 00:00 UTC [verified 2026-12-06]. "Connected" does not mean recently collected.
- **Earlier Identity readings:** several posture charts showed loading placeholders for a long time [verified
  2026-10-01]. Integrations: AD, Duo, Microsoft Entra ID, and ISE, all labeled Connected; on 2026-10-01 AD's last
  collection was from August and some providers showed zero records; on 2026-11-16 ISE's last collection was that
  day [verified 2026-10-01 and 2026-11-16]. ISE Monitoring was an ISE Health Dashboard marked **Beta** (agent
  connectivity, heartbeat, collected-data age, sessions, authentication latency, a node table), tens of seconds to
  load [verified 2026-10-01].

## Slow steps

| Step | Time | Last verified |
|---|---|---|
| Identity pages; ISE Health Dashboard | 20 to 22 s (28 s on a second Dashboard load); 26 s (pre-load) | 2026-12-06 |
