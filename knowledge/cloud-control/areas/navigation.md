# Cisco Cloud Control: top bar, product menu, and how to reach every page

- **Last verified:** 2026-12-08. Each fact keeps its own date.
- **Level:** Reference
- What every job needs is in `../PLATFORM_MAP.md`; signing in again, the top bar, and menus are in `navigation.md`. Name tags (rc1, rc2, rehearsal, take), A-numbers, and
  S-numbers are explained in `history.md`.

## Navigation

- The address is `cloud.cisco.com`; `cloudcontrol.cisco.com` does not load [verified 2026-11-16].
- **Top bar on Home (1920 px):** Home, Splunk (dropdown), ThousandEyes, Meraki (dropdown), Collaboration Control Hub,
  Inventory, Topology, Nexus Dashboard; help, bell, profile on the right [verified 2026-12-06]. On other pages it
  compresses to Home, Splunk, ThousandEyes, Meraki, Collaboration Control Hub, Inventory and a "+2" overflow (Nexus
  Dashboard and Topology move into it; "+3" or "+4" inside products), with **Assistant** and **Canvas** buttons on
  the right [verified 2026-12-06]. A click on "+2" did not visibly open a menu once [verified 2026-12-06].
  **Changed:** on 2026-09-24 the bar held Intersight, Nexus Hyperfabric, Security, IQ and a Licensing button; none
  of those is on the bar now.
- **2026-12-07, two builds:** most loads showed a reduced bar, **Home, Inventory, Topology, Meraki, Security,
  ThousandEyes, Identity** (10:23, 10:48, seven readings 12:37:37 to 13:04:38 incl. reloads; bundle
  `v20261205-3976-4bd5273`), with "Good morning/afternoon" greetings and "Here are your top 3 actions that require
  review." cards; one reload at 10:53 brought back the bar above with "There are 152 new actions that require
  review." Cause unknown (hypothesis: a front-end variant per session; A48). Reach Splunk, Collaboration Control Hub and Nexus Dashboard through the product menu, which works on either
  build; inside products the bar compresses to "+3" (Intersight) or "+2" (Control Hub) [verified 2026-12-07].
  **2026-12-07 22:27 (rc1):** Home's bar read Home, Inventory, Topology, Meraki, Security, ThousandEyes, Identity,
  **IQ** (no Splunk, Control Hub or Nexus Dashboard). The buttons move between pages (Identity and IQ are pinned on
  Home): click a top-bar button by its label, never by position [verified 2026-12-07, rc1 and rehearsal].
- **Sessions expire:** the Cloud Control sign-in made on 2026-12-07 had expired by 11:38 on 2026-12-08 (both tabs on
  the sign-in page); sign in again by hand in the job's Chrome. Never record or screenshot a sign-in page
  [verified 2026-12-08].
- **Language per portal (A51):** from about 22:40 on 2026-12-07 Meraki, and the Cloud Control bar on Meraki pages,
  rendered in Japanese (page language "ja") while Cloud Control's own pages stayed English. The cause was the shared
  login's Meraki "preferred language" (Cloud Control user menu > Profile > Meraki My profile > preferred language and
  the Save next to it), changed by someone else; the builder set it back to English (23:17)
  and a fresh Meraki load read English [verified 2026-12-07]. Read `document.documentElement.lang` on every portal
  before a take that enters it [rule from A51]. The Cloud Control profile menu on the way shows the demo user's name,
  email and environment ID: never on camera.
- **Product menu:** the grid button "Open product search" (also Cmd+F) next to "dCloud" [verified 2026-12-06]:
  - **Platform Services:** Home, Inventory, Topology, Data Fabric, Marketplace, Workflows, Identity, Studio,
    Licensing, Token Management, Admin Console. **Changed:** Data Fabric, Marketplace, Studio and Token Management
    are new to this list (the earlier map filed Studio and Marketplace under Apps, 2026-10-02).
  - **Products:** Intersight, Nexus Hyperfabric, Security, Collaboration Control Hub, ThousandEyes, IQ, Nexus
    Dashboard, Meraki (">" submenu), Splunk (">" submenu). No Catalyst Center entry [verified 2026-12-06].
  - **Apps:** DefenseClaw, Agentic Security, Agent Security, Agent Observability, Multicloud Fabric, Network App
    Impact. Favorites "No favorites yet" [verified 2026-12-06, 21:59 and 22:22]. **No "More Cisco Products"**
    [absent 2026-12-06].
  - Each item has a separate "Pin <name>" button, a per-user preference: click the name, never the pin.
  - 2026-12-07: lists unchanged (12:40). Playwright `getByRole("button", {name: "Intersight"})` did not match (the
    logo's alt text joins the name); click the button whose trimmed text is exactly the name. The menu stays open
    between calls and its overlay blocks the grid button [verified 2026-12-07]. The grid opens a full-screen menu;
  Licensing 4.6 s, Nexus Dashboard 3.1 to 5.3 s from it [verified 2026-12-07, rc1 and rehearsal].
  - From inside Hyperfabric the menu once rendered only its search field; go Home first, then open it
    [verified 2026-12-06].
- **Meraki dropdown** (top bar): "PseudoCo" and "PseudoCo + Bangalore" (plain text items; match exact text). The
  second is the Meraki organization "PseudoCo - Catalyst Center" [verified 2026-12-06].
- **Splunk dropdown** (top bar and menu ">"): three stacks, `cisco-dcloud.splunkcloud.com` (base),
  `es.cisco-dcloud.splunkcloud.com` (Enterprise Security), `itsi.cisco-dcloud.splunkcloud.com` (ITSI)
  [verified 2026-12-06].
- **Licensing** is reached only through the product menu (Platform Services > Licensing). It shows license balances
  and associated devices for the tenant's products, so a careless frame becomes a licensing claim: see `traps-and-evidence.md`
  [verified 2026-12-06]. Meraki's own Organization > License Info shows "License Required" for the PseudoCo org
  (see `meraki.md`) [verified 2026-12-06].
- **Help menu** (top bar question-mark "Support" button): "TAC Support >" (Open Support Case, Record Screen, Upload
  File), "Cloud Control Documentation", "Submit Feature Ask" [verified 2026-12-06]. Open Support Case opens a popup
  tab on a Cisco sign-in host (`id.cisco.com`); see `traps-and-evidence.md`.
- Typed paths fail where menus work: `/automate/rules` and `/identity` returned "Page not found"; the sidebar
  routes were `/automate/triggers` and `/identity/integrations` [verified 2026-11-16]. Navigate by clicking.
- Agent Observability's landing URL carries a project, stream, time range, and interval; open it from the menu to
  get a current selection; an old URL replays old timestamps [verified 2026-10-01].
- **Product menu on 2026-09-24** (Apps reconfirmed 2026-10-01): Platform Services Home, Inventory, Topology,
  Workflows, Identity, Licensing, Admin Console; Products Meraki, Intersight, Nexus Hyperfabric, Security, Splunk,
  Collaboration Control Hub, ThousandEyes, IQ, Nexus Dashboard; the same six Apps, then Favorites and "More Cisco
  Products". The top bar then held Home, Intersight, Nexus Hyperfabric, Security, Collaboration Control Hub, Meraki,
  IQ, ThousandEyes and a "+2" overflow [verified 2026-09-24]; a Licensing button was on it on 2026-10-01 [verified
  2026-10-01].
- **Tenant administration:** Admin Console (product menu > Platform Services > Admin Console) is view only for this
  login; its Users, Audit Log and Token Usage pages show real people (`traps-and-evidence.md`). Token Management's "Create Token" is a
  state change [verified 2026-12-06].
