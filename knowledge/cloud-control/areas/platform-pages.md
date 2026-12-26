# Cisco Cloud Control: Topology, Admin Console, Data Fabric, Marketplace, Studio, and the Apps

- **Last verified:** 2026-12-08. Each fact keeps its own date.
- **Level:** Mapped
- What every job needs is in `../PLATFORM_MAP.md`; signing in again, the top bar, and menus are in `navigation.md`. Name tags (rc1, rc2, rehearsal, take), A-numbers, and
  S-numbers are explained in `history.md`.

## Topology (top bar Topology, or product menu > Platform Services > Topology; `/topology`)

- About 11 s. Sites (52), status Poor 6, Warning 5, Healthy 41; Troubleshoot in Canvas is disabled until a site is
  chosen. The Mexico City site showed only "Misconfigured DNS" warnings, not its AP outage; Open Device Topology
  draws the site's FTD, switches, and APs [verified 2026-09-24]. The cloud-control-pitch job did not open Topology
  (kept off camera); see `traps-and-evidence.md` for the topology views inside products.

## Admin Console (product menu > Admin Console; 17 s), view only

- Sidebar: Users, Tenants, Domains, Identity Providers, Environment Settings, Integrations, Audit Log, Token Usage.
  **No Products section** and no connect tiles for Catalyst Center or Nexus Dashboard (S1 documents an Admin
  Console Products page) [absent 2026-12-06].
- **Integrations: 7**, name and date only: Meraki, Nexus Dashboard, Nexus Hyperfabric, Firewall, Webex,
  ThousandEyes, Aws-oauth. No status column, no add or connect control for this login. **Catalyst Center is not
  listed**; it reaches Cloud Control through the Meraki organization "PseudoCo - Catalyst Center" (shown as
  "PseudoCo + Bangalore" in the Meraki dropdown) [verified 2026-12-06; why it is not listed is a hypothesis].
- Users (the landing page) lists thousands of real people's names and email addresses; Audit Log shows names,
  logins, browser strings and public IP addresses; Token Usage shows a top-10 users list. **Not showable.** Token
  Usage also shows quarter totals and a Canvas / Assistant / Studio split [verified 2026-12-06].
- Environment Settings > Data Preferences: the AI training setting is admin-managed and greyed for this login; its
  on/off state is unclear [verified 2026-12-06]. Tenants, Domains, Identity Providers not opened (tenant
  administration).

## Data Fabric (product menu > Data Fabric; 17 s) [new]

- Sidebar: Overview, Search, Network-to-App Intelligence; a "Splunk Cloud" upsell line in the footer.
- **Overview:** "Cisco Data Fabric, powered by Splunk, helps teams correlate operational data across domains in
  real time." Tiles Devices 42 and Sites 14 (Meraki), Tests 228 and Agents 1,093 (ThousandEyes), **Connected
  products 2**; Critical card "1 device is not responding" (Offline 1, Alerting 4, Online 36; "Counts cover the
  connected Meraki organizations."); five Search chips [verified 2026-12-06, 22:12]. Connected products 2 vs the
  Admin Console's 7 integrations: both true, likely (Data Fabric counts its searchable sources; A25).
- **Network-to-App Intelligence** (12 s): the same Critical card, "0 saturated access points", "0 high-memory
  devices", and two cards "Uplink quality could not be loaded" and "Uplink ports could not be loaded" (Retry not
  clicked); a device table whose not-online rows at 22:17 were **Offline CW9162-AP-2 (Mexico City)**, three
  Alerting devices (Buenos Aires and Miami edges, a Buenos Aires AP) and one Dormant hub [verified 2026-12-06]. The
  offline Mexico City AP lines up with the AP-Reboot run that started at 10:00 PM (likely; the run's target is not
  readable).
- **Search** is untested: the one chip click was denied by the session's permission check; whether it uses the
  failing AI access check is unknown. Deferred to a later AI session.
- **2026-12-07 (AI session):** Overview (18 s, "As of Dec 7, 2026, 12:44 PM EST"): Devices 42, Sites 14, Tests 228,
  Agents 1,094, Connected products 2; Insights card **"4 devices are reporting issues"** (warning): Offline 0,
  Alerting 4, Online 37, Source Meraki, "Open in Search" [verified 2026-12-07]. **Changed** from the 22:12 Critical
  card. **Search** (sidebar, 10 s, `/data-fabric/search`): "Explore live operational data across Cisco, Splunk, and
  third-party sources. Start visually, in natural language, or with SPL.", a collapsible Prompt library of seven chips
  (Overview's five plus "Which ThousandEyes events have the broadest impact right now?" and "Which providers have the
  most widespread ThousandEyes outages?"), tabs Natural Language and SPL. The chip "Which sites have the
  biggest offline-device problem right now?" (once, 12:45:33, logged): "Receiving grouped results…" at +3 s, settled
  by +9 s on "0 results (-7d to now)", "Statistics (0)", "No results for this query and time range."; the SPL tab
  shows a search over `index=meraki_device_statuses` joined to `meraki_networks`. No history, saved search or toast
  appeared; whether the SPL is canned or AI-generated is unknown [verified 2026-12-07].

## Marketplace, Studio, Token Management, Apps

- **Marketplace** (13 s): Beta, "Demo only. Marketplace page is for demonstration purposes only and is not
  currently functional."; cards for ServiceNow ITSM, Slack, AWS connectors, Cisco agents and skills; several cards
  repeat [verified 2026-12-06; "Demo only" also 2026-10-02].
- **Studio:** "Studio access is temporarily unavailable. We couldn't verify your Studio permissions." [verified
  22:19 and 22:22; A24, likely the A21 outage]. **Changed:** it opened on 2026-10-02 (Agent and App Quick
  starts, "Install is not available for Apps yet"). **2026-12-07:** the same, now with "No authoring access has been
  granted. Try again, or contact your administrator if the problem continues." at 12:43:22, 13:01:25, 13:36:10 while
  the AI answered: not the outage (A24) [verified 2026-12-07].
- **Token Management:** "User Tokens", Active / Inactive tabs, "No active tokens.", "Create Token" (a state change;
  never on camera) [verified 2026-12-06].
- **Apps** (about 14 s each) [verified 2026-12-06, 22:18 to 22:22]:
  - DefenseClaw: a six-step guided tour over an agent-health dashboard (51 agents). Agentic Security: agent events
    by tool (its "Demo only ... not currently functional" banner seen 2026-11-16 was not re-read). Agent Security:
    setup dashboard. All off-pitch.
  - **Agent Observability:** "Splunk Agent Observability is currently unavailable in your account." **Changed:**
    project "PseudoCo Assistant" on 2026-10-01.
  - **Network App Impact:** "We couldn't verify Splunk Observability Cloud availability." **Changed:** 37 services on
    2026-10-01. Both readings twice, about 4 minutes apart (A24).
  - **2026-12-07:** both still unavailable at 12:43/12:44, 13:01/13:02, 13:36: Agent Observability "Projects
    unavailable", "Unable to connect to Splunk Agent Observability."; Network App Impact "We couldn't verify Splunk
    Observability Cloud availability. Refresh the page or try again later." [verified 2026-12-07].
  - Multicloud Fabric: "We couldn't load the data for this page." with an "Opt-in early API access" button (a
    Meraki org setting change; never click).
- **Earlier Apps and Studio readings** (before the 2026-12-06 "unavailable" messages):
  - **Network App Impact** ("Powered by Splunk"): 37 services. "coreapi" was degraded with "No network signal" and no
    correlated hosts; "assistant-service" was healthy, network correlated, with eight hosts. Service links point to
    the lab's Splunk APM site (not followed) [verified 2026-10-01].
  - **Agent Observability:** project "PseudoCo Assistant", stream "MedAdvice": requests, tool and LLM failures,
    tokens, cost, signals, controls (observed, denied, steered, not triggered), and evaluator trends. The stream holds
    sensitive-content signal categories; read category summaries, do not open raw prompts on camera [verified
    2026-10-01].
  - **Agentic Security:** banner "Demo only. Agentic Security App is for demonstration purposes only and is not
    currently functional." It is about securing AI agents, not security operations [verified 2026-11-16].
  - **Studio** (`/agent-studio`): Agent and App entry points. App Quick starts: Golden Image Compliance, Unified
    Software and Advisory Attention, Connected Clients and VPN Sessions. Agent Quick starts: Meraki operations, Secure
    Access operations. The App prompt is a read-only text area (custom app prompts are not accepted here); Manage
    Applications showed "No applications yet". A Golden Image build produced a draft whose preview loaded, with
    "Install is not available for Apps yet" [verified 2026-10-02].
  - **Marketplace** (`/marketplace`): its listings are illustrative [verified 2026-10-02].
