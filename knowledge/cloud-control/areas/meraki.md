# Cisco Cloud Control: Meraki area

- **Last verified:** 2026-12-08. Opened from the Cloud Control top bar (Meraki dropdown: PseudoCo, or PseudoCo +
  Bangalore) or the product menu (Products > Meraki). Navigation and cross-launch timing are in `../PLATFORM_MAP.md`, the
  Assistant in `home.md`; the main file's header explains the labels, the name tags (rc1, rc2, rehearsal, take), and the
  A-numbers and S-numbers. The rules for every fact are in `knowledge/README.md`.

## Navigation

- Top bar Meraki > PseudoCo opens Meraki inside the Cloud Control shell, in the same tab (timings in the shell's
  cross-launch table). Reach a network from Organization > Overview, never the network selector (Traps).
- **Licensing page:** Organization > License Info shows "License Required" and license keys in License History;
  it reads as a licensing claim on camera (Traps). Organization > Users, Login Attempts and Administrators are
  user lists and tenant administration: not opened [verified 2026-12-06].

## What lives where

- Sidebar: Global, Organization PseudoCo, Network <name>, Network-wide, Assurance, Security & SD-WAN, Switching,
  Wireless, Insight, Organization, WAN & Cloud, Security, SASE, Automation, Access Manager. Menus open on hover; two
  entries are both named "Organization" (the switcher card on top and the menu lower down; use the second)
  [verified 2026-12-06].
- **Reach a network without the network selector:** Organization > Overview > click the network name in the table
  (first visible match; the table has hidden duplicates). Mexico City took 13 s. Mexico City is three Meraki
  networks behind one name (environment, cameras, switches) [verified 2026-12-06].
- Banners on every page: yellow "This is a Cisco internal organization." and a cookie banner [verified 2026-12-06].
- **Organization > Overview:** "14 networks", over the last week 6,559 clients, 762.80 GB. Mexico City 11 devices,
  **1 offline** (20:53); MCN Google Cloud us-west2 1 offline; Buenos Aires, Miami, Forde, Stockholm, San Francisco,
  Singapore, two Secure Access Toronto, five MCN cloud networks [verified 2026-12-06].
- **Organization Assurance Overview:** "Forde +3 other networks had low success rate on Wireless successful
  connections metric, impacting 9 of 11 clients, with 6 clients impacted by AUTH." Forde, Mexico City, Buenos Aires
  wireless success 0%, Miami 94% [verified 2026-12-06].
- **Meraki lands on the last network used** (Buenos Aires at 20:5x, Mexico City at 22:23); about 14 s
  [verified 2026-12-06].
- **Organization > Actions:** **opening the page auto-selects its first alert** (22:25: "Unreachable device",
  CW9162-AP-2, not Agent-managed, so nothing started; if an Agent-managed alert is first, opening the page could
  start its RCA agent) [verified 2026-12-06]. Tabs Incidents 0, Alerts 3, Optimizations 0 (20:53): Unreachable device
  C9200-Access-1
  (Mexico City, Catalyst switch, 20:49, Active); Root guard activated on Buenos-Aires-MS130; Port not forwarding
  traffic due to access policy, C9300X-Leaf-1 (Mexico City). Banner "Introducing Actions: Bringing agentic action to
  every Alert". The unreachable alert's activity repeats daily, matching the lab's scheduled switch shutdown
  [verified 2026-12-06]. At 22:25 the unreachable slot held **CW9162-AP-2** (Mexico City AP, since 22:04, Active).
- **Device pages** (13 to 20 s each) [verified 2026-12-06, 22:31 to 22:37]:
  - **CW9162-AP-2:** Online at 22:31, uptime 11 minutes, last boot 22:20:54, firmware upgrade scheduled Dec 11. One
    AP at a time drops and returns, matching the lab's AP-Reboot workflow every 2 hours (A6, changed).
  - **C9200-Access-1:** Online, uptime 205 days (not rebooted), and a **red gap on the 2-hour Connectivity bar at
    about 20:44 to 20:55**, which matches the Resolved Cloud Control action "Unreachable device" (8:55 PM): it lost
    its cloud link for about 10 minutes and recovered. The 2-hour window moves.
  - **C9300X-Leaf-1:** banner "Port 6 not forwarding traffic due to access policy." with "Suggested actions"; port 6
    amber on the port map; Cloud CLI tab with "Launch terminal" (creates a session record) and other users' session
    history (emails: redact).
  - **Buenos-Aires-Edge MX75** (Security & SD-WAN > Appliance Status): banner **"Application performance degradation
    detected by ThousandEyes."** with "Suggested actions"; MX 26.2.3 up to date, both WAN links active, connectivity
    green all day. This is the device behind the Cloud Control action "Application performance degradation".
  - Mexico City Switching > Switches: 7 online, 0 offline (22:32).
- **Mexico City > Assurance > Actions:** one alert, "Port not forwarding traffic due to access policy", C9300X-Leaf-1
  / 6, Dec 6 17:33 EST, Active, **Agent-managed**. Briefing: "Port 6 on switch C9300X-Leaf-1 ... is blocking all
  traffic in both directions because access policy #1 ('Clients-802.1x-Login') requires 802.1X authentication and
  has no RADIUS servers configured"; Impact; Root cause "zero RADIUS servers configured"; three recommended actions
  (tag "Deep Reasoning"); Reasoning log "Deep reasoning agent investigation completed Dec 6, 2026 at 20:56 EST" with
  evidence lines "confirmed via GET ..." and "No configuration changes to port 6 or access policy #1 found in the
  30-day change history". About 13.6 s to load [verified 2026-12-06]. The analysis may have been started by an
  explorer's click at 20:55 (logged).
- **Switching > Access Policies** (Mexico City, about 15 s): 3 policies; **Clients-802.1x-Login, 3 affected ports**,
  Single-Host. Its detail page (click the name, about 13 s): **Authentication method: Access Manager**, Policy Type
  802.1X, control direction Both, **Guest VLAN None, Failed Auth VLAN None**: the fallback the analysis recommends
  adding is visibly missing. There is no RADIUS server list on this page at all, so **never narrate "no RADIUS
  servers" over it** (A44, open: what Access Manager holds is unchecked; its Users page is a user list
  and was left unopened). The page is a live form with Save: keep the cursor off fields [verified 2026-12-06,
  23:28].
- **Mexico City > Clients** (landing): Switches 7 All Online, Access points 4 All Online (20:56; 1 Offline at
  22:23); 9 clients;
  group policies Bandwidth_Restrict_Phone and Bandwidth_Restrict applied. Client descriptions include people's
  names [verified 2026-12-06].
- **Mexico City > Assurance > Overview:** Experience metrics: Wireless successful connections 0% (1 AP, 1 client;
  Authentication 100% of failures), Channel availability and Coverage 100%, the rest blank. **Network health score**
  tab: notice "Network health score will be deprecated by June 2027"; **Fair 87/100** (20:58); Clients Poor 74;
  Network devices Fair 89 (APs 1 issue, 2 APs impacted; Switches 1 issue); Applications "3 potential outages
  detected: Webex Video, WebEx Meeting, Webex Audio" [verified 2026-12-06]. Again **Fair 87/100** at 22:47 ("0 pts
  last day"), so the Meraki side is steady; the Assistant's 93 stays a conflict (A7).
  **2026-12-07:** "Fair 87/100 +1 pts last day" at 10:56:41, Clients Poor 73 (Wireless 100, Wired 72), Network
  devices Fair 89 (Access points 89, -11; Switches 98, -2), Infrastructure connectivity Good 99 (LAN 99, RF 100),
  Applications "5 potential outages detected" (Office 365 2, Webex Video, WebEx Meeting, Webex Audio); the
  Assistant's answer 40 s earlier matched every sub-score (A7 closed, changed). A Canvas answer at 12:51 said 92 over
  "the last 2 hours": the window changes the score. Mexico City landing 10:54:49: "Access points 4 total, All
  Online"; Switches 7 total, All Online. Top bar Meraki > PseudoCo landed on Mexico City > Clients in about 12.5 s
  [verified 2026-12-07].
  **2026-12-07 evening (rc2, Meraki in Japanese then):** the Network health score page has a time picker (Last 2
  hours, Last day, Last week; default Last day). At 22:53 Last day read 87/100 Fair, 0 pts, while **Last 2 hours read
  90/100 Fair, +2 pts with every sub-score equal to the Assistant's answer** from 22:52 (which named "the last 2
  hours"). The picker is a view setting; it was set back to Last day [verified 2026-12-07]. Match Meraki's window to
  the window the answer states before comparing the two.
- **Lab switch drop, 2026-12-07 evening:** Mexico City landing read Switches 7 total, all online at 22:41:20 and 1
  offline at 22:56:30; a Cloud Control action "Unreachable device" (C9200-Access-1) appeared at 10:48 PM. This is the
  scheduled C9200 drop seen on 2026-12-06 [verified 2026-12-07, rc2]. The Meraki network picker (PseudoCo > Mexico
  City) took 12 s and did not hang this time [verified 2026-12-07, rc2]; Organization > Overview stays the safer way
  to reach a network.
- **Web App Health:** a one-time "Introducing Smart-Threshold" modal (Escape does not close it; "Continue to Web App
  Health" does); yellow "Invalid account token" error with "Refresh Account Token" (integration reconnect: tenant
  administration, never click); Cisco WebEx "2 / 2 AFFECTED NETWORKS", WAN red [verified 2026-12-06, 20:5x]. Buenos
  Aires at 22:38:
  Cisco WebEx LAN, WAN and Server all green, the token banner still there [verified 2026-12-06].
- **Event Log:** opens "for cameras" with 0 events; switch to "for Catalyst switches": 30 OSPF events at 21:04 on
  C9500-Border-1, -Border-2, -Spine-2, neighbors on Vlan902 "FULL to DOWN, Neighbor Down: Adjacency forced to reset"
  and "SeqNumberMismatch", then back to FULL. **"Summarize this"** (AI) answered in 21 s with "Table summarization",
  five key findings, three recommendations, "AI Generated" [verified 2026-12-06].
- **Firmware Upgrades:** WARNING 8 networks, CRITICAL 6; Schedule upgrades tab: Mexico City Switch "Critical -
  November 05, 2026", Upgrade available; Meraki-scheduled MR upgrades Dec 10 and 11 [verified 2026-12-06].
- **License Info:** "License Required", co-termination, expiration Mar 1, 2027; "Your organization requires a
  dashboard license, because your organization is in excess of its device limits."; C8111 0 / 1, C9350-24 Advanced
  0 / 1, MX75 2 / 1, Access Manager 10 / 5; License History shows license keys [verified 2026-12-06].
- **Inventory:** 51 devices; banner "2 devices have published end of sale dates" > View: two C9500-16X, end of sale
  Apr 29, 2026, end of support Apr 29, 2031 [verified 2026-12-06].
- **Configuration Templates:** 0. **Change Log:** "5000 changes dating back to Nov 17"; recent rows are API PUTs to
  Mexico City group policies by an admin whose name shows (redact); "Summarize this" present [verified 2026-12-06].
- **Buenos Aires landing:** WAN appliances 1 Alerting, Access points 1 Alerting, 9 clients; Assurance Overview
  wireless success 0% (Authentication 100%) [verified 2026-12-06, again 22:36]. Its Event Log ("for security
  appliances") showed all four site-to-site VPN tunnels false at 22:33 and back true at 22:35 (live; whether it
  recurs is unknown).
- **Organization > Overview** at 22:25: Mexico City 1 offline, MCN Google Cloud us-west2 1 offline; at 22:43 Mexico
  City 0 offline (the MCN hub is offline in every reading tonight) (A8, changed) [verified 2026-12-06].
- **Configuration Sync:** "Compare your networks, see what settings differ, and maintain consistency when
  disparity exists."; source and target network pickers; rows Traffic shaping, Security filtering, Content filtering.
  Picking targets compares (likely harmless); any sync is a configuration change. **Security Center:** "No MX
  events" (empty) [verified 2026-12-06].
- **PseudoCo + Bangalore** ("PseudoCo - Catalyst Center"): Organization Summary of a Catalyst Center, site India:
  WLC 1 Good, **Access Points 4 Poor**, Core 2 Good, **Distribution 2 Fair**, Access 5 Good; Critical alerts 1;
  Network devices 14, Clients 6 (Clients 3 at 22:48). Organization menu holds only Summary, Settings,
  Administrators [verified 2026-12-06]. 2026-12-07 23:49 (rehearsal): loads in the same tab in 12 s, English; its
  footer shows the last login, the organization ID and a cookie banner: cut the load or crop [verified 2026-12-07].
  2026-12-08: English on the take sheet [verified 2026-12-08].
- **Organization pages** (17 of 19 opened, 23:19 to 23:30; Users and Login Attempts are user lists, skipped):
  Summary at 23:19 "Switches 19 total, 1 Offline" with Mexico City 1 offline, while the Mexico City landing said 7
  all online at 23:18 and the Switches page 0 offline at 23:27 (A45, open: never narrate a Mexico City
  switch count); **VPN Status** (San Francisco bars all red, MCN Google Cloud us-west2 red then blank); **Adaptive
  Policy** (110 policies, 68 deny, 14 groups); Fabric (PseudoCo-Cloud-Fabric, the EVPN fabric under the Mexico City
  switches); Wireless LAN Controllers (one Catalyst 9800 in Miami); Summary Report, Energy Management, Location
  Analytics (off story); Configuration Profiles, Policy Objects, SmartPorts, Certificates empty; Cloud On-Ramp an
  upsell; **Endpoint Agents "Connect ThousandEyes": not connected** (a different ThousandEyes feature from the agents
  Cloud Control nests; A46, open: keep it out of any ThousandEyes beat; never click Connect) [verified
  2026-12-06].
- **Mexico City pages (23:26 to 23:30):** **Security > Security Advisories** "3 Critical, 7 High, 10 advisories"
  (as of the minute opened); **Network-wide > Compliance** FIPS 140 100% of 11 devices, configurations 9 of 15
  non-compliant (60%, SNMP checks in red); **Insight > Internet Outages** (ThousandEyes Internet Insights: 13
  outages, 18 locations in 24 h) renders as a **white panel** inside the dark page; OSPF Routing (28 interfaces, a
  live form with Save); Insight > Alerts "No alerts configured"; Staged Upgrades 7 devices. Every Mexico City
  sidebar menu was read (Wireless and Access Manager pages not opened) [verified 2026-12-06].
- **Fourth hang tonight, on Meraki:** at 23:31 the explorer's Meraki tab stopped answering while reopening
  Organization > Summary (it had loaded in 18 s at 23:19); that dead tab then blocked three other explorers until it
  was closed at 23:34. Meraki pages can hang too [verified 2026-12-06].
- Not opened: Assurance > Clients as its own page, Organization Users and Login Attempts, tenant administration
  pages, Buenos Aires network sub-pages (the hang came first), Wireless pages, Cloud CLI terminal, the "Suggested
  actions" and "Summarize this" buttons [absent detail, 2026-12-06].

## Real, staged, or empty

| Item | Status | Last verified | Notes |
|---|---|---|---|
| Buenos Aires MX75 "Application performance degradation detected by ThousandEyes" | real banner, matching a Cloud Control action | 2026-12-06 | Meraki Web App Health shows Webex green at the same site (different apps and vantage points; do not show together) |
| Meraki RCA briefings (Mexico City RADIUS policy, Forde VLAN allow list) | real, saved | 2026-12-06 | Mexico City one finished at 20:56, possibly started by an explorer |
| Meraki Configuration Templates | empty (0) | 2026-12-06 | |
| Meraki Web App Health | broken integration ("Invalid account token") | 2026-12-06 | |
| Meraki Security Center | empty ("No MX events") | 2026-12-06 | |

## Actions that change state

The tenant is shared: other demo users see every one of these. Agree in the interview which ones the job may
use, and log each in `logs/state_changes.md` with the real clock time.

- **Meraki:** selecting an **Agent-managed** alert in Assurance > Actions starts the root-cause agent (POST
  `.../assurance/rca/agents`) [verified 2026-12-06]. "Mark as completed", "Investigate further", "Suggested actions",
  thumbs, firmware scheduling, Claim devices, Dismiss all, "Refresh Account Token" are state changes. "Summarize
  this" (Event Log, Change Log) creates a Meraki AI conversation for the user. The Smart-Threshold and Actions
  intro modals record a per-user seen flag [verified 2026-12-06].
  On 2026-12-06 a write block caught part of an Agent-managed alert's request, and the analysis finished anyway:
  name the click as a state change before making it [verified 2026-12-06].
- **Meraki (more):** opening Organization > Actions auto-selects its first alert; Cloud CLI "Launch terminal"
  creates a session record; Configuration Sync copy; "Opt-in early API access" (Multicloud Fabric app) changes a
  Meraki org setting [verified 2026-12-06].
- **Meraki preferred language** (Cloud Control user menu > Profile > Meraki My profile) is an account setting for the
  shared login: ja to en at 23:17 on 2026-12-07 (A51) [verified 2026-12-07]. The Meraki health-score
  time picker is a view setting; set it back after use.

## Agent probe results

Probe each agent the story needs, in a new thread, before building on it (L9). Shell-level probes and the
probe template are in `../PLATFORM_MAP.md`.

**2026-12-06, Assistant, Default mode** (one question per new thread):

| Agent | Prompt (short) | Result | Completion line |
|---|---|---|---|
| Network Platform Agent (Meraki) | Are any of my Meraki devices currently offline or unreachable? | data: "No Meraki devices are offline. One device is dormant" (19:39) | 21 s |

**2026-12-07, Assistant** (one question per new thread):

| Agent | Prompt (short) | Result | Completion line |
|---|---|---|---|
| Network Platform (Meraki) | Are any of my Meraki devices currently offline or unreachable? | data: "0 offline, 3 alerting and 1 dormant device"; listed 4 alerting and said so (A8) | 26 s (10:51) |
| Network Platform (Meraki) | Mexico City unreachable APs / Mexico City health score | data, agrees with Meraki: 0 unreachable, all 4 online; "87 (Fair), up 1 point" (A6, A7 closed) | 31 s, 32 s (10:53, 10:55) |

**2026-12-07 evening (rc2):**

| Agent | Prompt (short) | Result | Completion line |
|---|---|---|---|
| Network Platform | What is the health score of the Mexico City network in my Meraki organization? | data: "90/100 (Fair), up 2 points", "last 2 hours"; matches Meraki's page only with its picker on Last 2 hours | "2 steps completed, 1 agents used, 31s"; 36 s wall (22:51) |

**Product-side AI (2026-12-06):** Meraki Event Log "Summarize this" answered in 21 s [verified 2026-12-06].

## Slow steps

| Step | Time | Last verified |
|---|---|---|
| Meraki PseudoCo landing; network picker to another network | about 13 s; 12 s | 2026-12-07 |
| Meraki cross-launch; any page inside Meraki | 8 to 11 s; 10 to 14 s | 2026-12-06 |
| Meraki "Summarize this" | 21 s | 2026-12-06 |
| Meraki Access Policies; policy detail | about 15 s; about 13 s | 2026-12-06 |
| Meraki device pages (Mexico City, Buenos Aires) | 13 to 21 s | 2026-12-06 |

## Traps

- **Live forms:** Meraki Access Policy detail and OSPF Routing are editable forms with Save; keep the cursor off
  fields [verified 2026-12-06].
- **Light inside dark:** Meraki Insight > Internet Outages embeds a white ThousandEyes panel [verified 2026-12-06].
- **Sign-in token:** the Meraki launch address and, while loading, the tab title carry a `cl_token`. Never show
  the address bar or tab title, and print neither (L115) [verified 2026-12-06].
- **Licensing on screen:** Organization > License Info ("License Required") reads as a licensing or entitlement
  claim if filmed by accident [verified 2026-12-06].
- **Agent-managed Meraki alerts** start an RCA agent on click (Actions that change state).
- **A portal in another language:** the shared login's Meraki language can be changed by another user (Japanese on
  2026-12-07 evening, A51). Read each portal's page language before its take [verified 2026-12-07].
- **Counts move:** Meraki unreachable devices, AP state, and health scores cycle with lab schedules; the
  Assistant, Org Overview, Actions, and landing cards disagreed within 5 minutes (A6, A7, A8) [verified 2026-12-06].
- **First-visit modals:** "Introducing Smart-Threshold" on Web App Health ("Continue to Web App Health" closes
  it; Escape does not) and the Actions intro record a per-user seen flag [verified 2026-12-06].
- The network selector hung the shared Chrome on 2026-09-24 (L12); it took 12 s and did not hang on 2026-12-07
  (rc2). Organization > Overview stays the safer way in [verified 2026-09-24, 2026-12-07].
- Redaction: the footer shows the organization ID and the last sign-in IP [verified 2026-09-24].

## Evidence that is easy to overstate

Planning notes for storyboards and claim checks. Do not copy these "X is not Y" lines into narration (L98).

- Late readings (2026-12-06): the Meraki analysis's "no RADIUS servers" vs a policy page that shows Access
  Manager (A44); Mexico City switch counts 7 / 1 offline / 0 offline within 9 minutes (A45); Meraki Endpoint
  Agents "not connected" to ThousandEyes (A46).
- Assistant Meraki numbers vs Meraki: "5 unreachable APs" (19:48) vs one unreachable switch and 4/4 APs online
  (20:53 to 20:56), then one AP down 22:04 to 22:20 (A6, changed: never 5); health 93 vs 87 (A7, Meraki 87 again at
  22:47); "no devices offline" (19:39) vs "2 offline" (22:25) and "1 offline" (22:43) (A8, changed). A Nov 4
  saved board shows Organization Health 93%; whether the Assistant reported an org score for the site is a
  hypothesis.
- The offline Mexico City AP (Data Fabric, Meraki) is the lab's AP-Reboot schedule (likely), not an organic fault.

## Not yet explored

- Organization Users and Login Attempts (user lists), Buenos Aires network sub-pages, Wireless pages, Access
  Manager [as of 2026-12-06].
