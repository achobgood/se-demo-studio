# Cisco Cloud Control: platform map

- **Last verified:** 2026-12-08 (recorded takes). Each fact in `areas/` keeps its own date.
- **Product:** Cloud Control
- **Also called:** Cisco Cloud Control, AgenticOps, AI Canvas, AI Assistant
- **Family:** platform
- **Level:** Filmed 2026-12-08: the paths are on the area pages
- **Spotted:** IQ (platform); Duo / Cisco Duo (security); Secure Access / SSE (security); Secure Firewall / FMC / FTD /
  Firewall (security); ISE / Identity Services Engine (security); SD-WAN / Catalyst SD-WAN (networking)
- **Environment:** dCloud instant demo "AgenticOps with Cisco Cloud Control", organization PseudoCo (fictional), at
  `cloud.cisco.com`. Shared with other demo users. The lab regenerates data, injects faults on a schedule, and
  resolves actions by itself: every count is a snapshot.
- **Identity and role:** the shared dCloud demo login, read-only for configuration here and in the products it opens.
- **Source jobs, name tags, A-numbers and S-numbers:** `areas/history.md`.

Read this page whole, then only the pages your story needs. This page repeats the few facts every job needs; the
`areas/` page holds the full reading with its times.

| Your story uses | Read |
|---|---|
| Any product opened from here | `areas/cross-launch.md`, then that product's page: `meraki`, `catalyst-center`, `intersight`, `nexus-hyperfabric`, `nexus-dashboard`, `thousandeyes`, `security`, `splunk`, `collaboration-control-hub` |
| More of one product | `meraki-networks`, `meraki-organization`, `catalyst-center-pages`, `nexus-dashboard-panels`, `nexus-hyperfabric-pages`, `thousandeyes-pages` |
| Assistant, AI Canvas, or Actions | `home-assistant`, `home-canvas`, `home-actions`; which agents answered, and how long they took: `agents` |
| Inventory | `inventory` (cards, table, filters); `inventory-assets` (one asset, AI search, "View in" targets) |
| Licensing, Workflows, Identity | `licensing`, `workflows`, `identity` |
| Topology, Admin Console, Data Fabric, Marketplace, Studio, Apps | `platform-pages` |
| A click path that is not where you expect it | `navigation` |
| Anything you will film | `state-and-timing` (what clicks change, load times, what is staged) and `traps-and-evidence` (what to blur, what not to claim) |

## Navigation

- **The top bar changes between loads and pages.** Click a button by its label, never its position. When it is missing,
  open the grid button "Open product search": it lists Platform Services, Products, and Apps on every version seen
  [verified 2026-12-07].
- Most products open in the same tab with the Cloud Control bar kept. **Exceptions open a new tab:** Catalyst Center (Meraki >
  PseudoCo + Bangalore > Organization Summary > "India") and Inventory's "View in Nexus Hyperfabric" [verified
  2026-12-08].
- Typed addresses fail where menus work: navigate by clicking [verified 2026-11-16].
- **Licensing and admin pages, plan around them:** Licensing (product menu only), Meraki Organization > License Info,
  Catalyst Center's Health banner, and Hyperfabric Subscriptions read as licensing claims when filmed by accident.
  Admin Console Users, Audit Log and Token Usage show real people: never open them on camera [verified 2026-12-06].

## Actions that change state

Every demo user sees these. The full list is in `areas/state-and-timing.md`.

- **Opening the Actions tab selects its first row**, and so do its tabs, filters, search, and "Reset all". A row with no
  analysis starts one and saves it for everyone [verified 2026-12-07].
- Every Assistant prompt adds to a shared thread. Canvas "+ New" makes a board that cannot be deleted and carries the
  demo login's name [verified 2026-12-07].
- Opening a ThousandEyes event sends a summary request by itself [verified 2026-12-21]. A Meraki alert marked
  Agent-managed starts an analysis on click [verified 2026-12-06].
- Match buttons by role and exact name: a part-word match has sent a prompt and opened an action [verified 2026-12-06].

## Traps

The full list, with everything to blur, is in `areas/traps-and-evidence.md`.

- **Sign-ins expire:** Cloud Control overnight, and ThousandEyes twice in one day while Cloud Control stayed signed in.
  Check both before a take [verified 2026-12-08].
- **One dead tab blocks every explorer.** Never open Catalyst Center's Provision > Inventory: it hung the shared Chrome
  twice. Close finished tabs [verified 2026-12-06].
- **Launch addresses carry a sign-in token** while a product loads: keep the address bar and tab title out of frame
  [verified 2026-12-06].
- **AI answers differ between runs** and the AI has been down for hours. Probe minutes before the take and plan a
  fallback [verified 2026-12-08].
- **A first zero or empty table often means loading** (Nexus Dashboard, Identity, Splunk). Wait and look again
  [verified 2026-12-06].
- **The shared login's settings move:** Meraki turned Japanese once. Read each portal's language before a take [verified
  2026-12-07].
- Always blur or avoid: the demo user's name in the Assistant greeting, Canvas names and headers; the profile menu; the
  Threads panel; organization numbers [verified 2026-12-06].

## Not yet explored

- IQ, Models, the Reasoning-mode Skills menu, Reasoning on a canvas, Canvas Share, the Nexus Dashboard agent, Identity's
  Posture and Compliance views. The full list, and features the docs describe that this tenant lacks, are in
  `areas/history.md`; each product's own list is on its page.
