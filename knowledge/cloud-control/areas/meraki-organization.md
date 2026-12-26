# Cisco Cloud Control: Meraki, organization-wide pages (firmware upgrades, license info, inventory, configuration)

- **Last verified:** 2026-12-08. Each fact keeps its own date.
- **Level:** Mapped
- What every job needs is in `../PLATFORM_MAP.md`; signing in again, the top bar, and menus are in `navigation.md`. Name tags (rc1, rc2, rehearsal, take), A-numbers, and
  S-numbers are explained in `history.md`.

## What lives where

- **Organization > Overview:** "14 networks", over the last week 6,559 clients, 762.80 GB. Mexico City 11 devices,
  **1 offline** (20:53); MCN Google Cloud us-west2 1 offline; Buenos Aires, Miami, Forde, Stockholm, San Francisco,
  Singapore, two Secure Access Toronto, five MCN cloud networks [verified 2026-12-06].
- **Organization Assurance Overview:** "Forde +3 other networks had low success rate on Wireless successful
  connections metric, impacting 9 of 11 clients, with 6 clients impacted by AUTH." Forde, Mexico City, Buenos Aires
  wireless success 0%, Miami 94% [verified 2026-12-06].
- **Organization > Actions:** **opening the page auto-selects its first alert** (22:25: "Unreachable device",
  CW9162-AP-2, not Agent-managed, so nothing started; if an Agent-managed alert is first, opening the page could
  start its RCA agent) [verified 2026-12-06]. Tabs Incidents 0, Alerts 3, Optimizations 0 (20:53): Unreachable device
  C9200-Access-1
  (Mexico City, Catalyst switch, 20:49, Active); Root guard activated on Buenos-Aires-MS130; Port not forwarding
  traffic due to access policy, C9300X-Leaf-1 (Mexico City). Banner "Introducing Actions: Bringing agentic action to
  every Alert". The unreachable alert's activity repeats daily, matching the lab's scheduled switch shutdown
  [verified 2026-12-06]. At 22:25 the unreachable slot held **CW9162-AP-2** (Mexico City AP, since 22:04, Active).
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
