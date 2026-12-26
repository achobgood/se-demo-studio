# Cisco Cloud Control: Inventory, one asset: drawer, "View in" targets, and AI search

- **Last verified:** 2026-12-08. Each fact keeps its own date.
- **Level:** Filmed 2026-12-08: a switch's drawer and its source; View in Nexus Hyperfabric; AI search for Mexico City's edge routers
- What every job needs is in `../PLATFORM_MAP.md`; signing in again, the top bar, and menus are in `navigation.md`. Name tags (rc1, rc2, rehearsal, take), A-numbers, and
  S-numbers are explained in `history.md`.

## What lives where

- **Asset drawer** (click a Name; 7.6 to 8.1 s at 19:3x, 1.1 to 1.8 s at 22:0x): network devices have tabs General,
  Interfaces & ports, Asset Hierarchy; ThousandEyes agents, Security Cloud Control, Secure Access, Identity, Webex
  and Hyperfabric assets have General and Asset Hierarchy only. **No "Issues" tab** on any of 11 drawers (S3
  documents one) [absent 2026-12-06]; Overview
  (Health, Reachability, Security Advisories), Asset information, Asset metadata, Topology preview (network devices;
  off limits this job), footer "View in Topology" and "View in <product>" [verified 2026-12-06]. Opened from an AI
  search, it adds "AI Match Explanation" with "Relevant Fields". Every drawer read lists **one Source**; none showed
  several sources for one asset [absent in four drawers, 2026-12-06].
  - **BLR-C3850-Access1.dev.pseudoco.com** (best drawer): WS-C3850-24P-E, Healthy, Reachable, "7 critical, 94 high";
    Created in Cloud Control 9/17/2026, Updated 12/2/2026, **Last collected 31m ago**, **Source Catalyst Center**,
    Source Tenant "PseudoCo + Bangalore.<org number>", Site Hierarchy Global/India/Bangalore, Last Day of Support
    4/29/2027, **Software End of Vulnerability/Security Support 7/30/2021**, software 16.6.2. Interfaces & ports "33
    reported ports, 3 Up, 30 Down". Asset Hierarchy 9 rows (stack ports, fans, power supply, uplink module). Its twin
    -Access2 has the same values [verified 2026-12-06]. Re-read 2026-12-07 (rc1) and 2026-12-08 (take): Healthy,
    Reachable, "7 critical, 94 high", EoVSS 7/30/2021, Source Catalyst Center. "Last collected" read "2h ago" at
    22:28 just before the hourly sync landed, "1h ago" at 23:41, "8m ago" on the 2026-12-08 take: never narrate it
    as fresh without reading it [verified].
  - **Drawer sections (rehearsal, 2026-12-07 23:4x):** Overview, Asset information (collapsed by default; it holds
    EoVSS, Source, Last collected, Source Tenant, serial and IP), Asset metadata, and **Topology preview, expanded by
    default and collapsible** (the "Topology preview" button). **It re-expands on every drawer open**: collapse it
    each time, and cut the frames before (for lon-hf-leaf1 it draws a fabric diagram). The footer buttons "View in
    Topology" and "View in product" stay at the drawer bottom: never hover them [verified 2026-12-07].
  - **sng-ai1-srv5** (Intersight): Health "Non-compliant" with no reason given, "2 high"; metadata includes a
    real-looking street address and "Total Memory 2097152 GiB" (implausible) [verified 2026-12-06].
  - **C9200-Access-1** (Meraki Dashboard): Site Mexico City, but metadata latitude and longitude point to
    California [verified 2026-12-06].
  - **SNG-AI1-Leaf3** (Nexus Dashboard): Critical, "1 critical", Realm SNG-ND-AI, "Hardware Conformance healthy,
    Software Conformance healthy", vPC "Consistent Status false"; footer View in Topology only [verified 2026-12-06].
  - **MexicoCity-Campus-Edge1 / Edge2**: SD-WAN Network Routers (C8200-1N-4T parts beneath, Site SITE_105, Warning,
    Reachable), each with a **nested ThousandEyes Observability Agent of the same name** (Site "Mexico City, Mexico,
    MX", Health "Conflict Detected"). Forde-C9300-1, -C9300-2, -C9350 appear twice: Meraki switch and ThousandEyes
    agent [verified 2026-12-06]. That the agents run on those routers is a hypothesis (the nesting suggests it).
- **Search with AI** (table view, typed, Enter): answers show "Results are AI-generated and may not be fully
  accurate. Please verify critical information." and "N results found in X ms". Created no Assistant thread
  [likely, 2026-12-06]. Results on 2026-12-06:

| Query | Result | Time |
|---|---|---|
| non-compliant switches | 0 | 501 ms |
| devices with critical security advisories | 44 | 2,022 ms |
| switches in Bangalore | 9 (all Catalyst Center BLR switches) | 2,716 ms |
| devices past end of software support | 2 (the BLR-C3850 pair) | 2,015 ms |
| SNG-AI1-Leaf3 | 1 | 1,388 ms |
| access points | 13 (CW9162/9164/9172 Meraki, CW9178I Catalyst Center) | 2,027 ms |
| MexicoCity | 3 (two edge routers with nested agents, MexicoCity-Campus-HA firewall) | 1,531 ms |
| licensed AP models or a licensed AP serial | 0 | about 2 s |

  Docs say AI search needs queries "longer than three words" (S3); one-word and three-word queries worked tonight.
  Keep on-camera queries at four or more words.
  **2026-12-07 22:46 (rc2):** "Mexico City edge routers with ThousandEyes agents" returned "2 results found in
  2998ms", "30 search matches in table": MexicoCity-Campus-Edge2 (auto-expanded, with its nested ThousandEyes
  Observability Agent and 12 C8200 component rows, which push Edge1 below the fold: collapse it first) and
  MexicoCity-Campus-Edge1. No MexicoCity-Campus-HA row this time; no Assistant thread saved (Threads list checked)
  [verified 2026-12-07]. **2026-12-08:** the same query was sent four times for the take: one returned "2 results
  found in 2666ms" with both edges and their agents, and at least one retake returned 0 results. The search is not
  repeatable; keep the first good take [verified 2026-12-08, take sheet]. Each search may
  land in the shared Recent searches list. The table and insights toggles have raw-key accessible names
  (`inventory.tableView`, `inventory.insights.title`); the visible UI is English [verified 2026-12-07].

- **No "Ask assistant" on Inventory cards or drawers**: hovered a card and searched every element, aria-label, and
  title [absent 2026-12-06, two explorers]. Docs place it on AI Insights (S3), which is not in this build either.
- The documented suggested search "Show assets with critical PSIRTS" (S3) is not there; only the two chips listed in `inventory.md`
  [absent 2026-12-06]. The chips were not clicked (they likely run AI search).
- **"View in" targets per source** (captured at 21:5x to 22:0x with the new-tab call stubbed, so nothing opened;
  whether each target signs in by itself is not verified):

| Source | Drawer footer | Where the click would go |
|---|---|---|
| Catalyst Center | View in Topology, View in product | Meraki's crossLaunch address (organization, destination, device parameters); landed on a Meraki sign-in at 19:3x |
| Meraki Dashboard | View in Topology, View in Meraki | the Meraki dashboard device page, with a sign-in token |
| Intersight | View in Intersight | Intersight's external-launch address, with a sign-in token. Visited at 23:0x for sng-ai1-srv5: a new tab on the server's General page in 2.2 s, no sign-in |
| Security Cloud Control | View in Security Cloud Control | `security.cisco.com` firewall devices, with a sign-in token |
| Nexus Hyperfabric | View in Topology, View in Nexus Hyperfabric | Hyperfabric's login address with a token. Visited at 23:20 for lon-hf-leaf1: a new tab on the switch page in 6.2 s, no sign-in |
| Identity (ise) | View in ISE | a Cloud Control page (`/identity/ise-monitoring/...`): stays inside Cloud Control, likely the safest one to film (not visited) |
| Nexus Dashboard, SD-WAN | View in Topology only | none |
| ThousandEyes, Secure Access, Webex, node-0 | none | none |

  Every token-carrying address must stay off camera.
