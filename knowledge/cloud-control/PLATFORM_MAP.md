# Cisco Cloud Control: platform map

- **Last verified:** 2026-12-08 (recorded takes). Each fact in `areas/` keeps its own date.
- **Product:** Cloud Control
- **Also called:** Cisco Cloud Control, AgenticOps, AI Canvas, AI Assistant
- **Family:** platform
- **Level:** Filmed 2026-12-08: the paths are on the area pages
- **Spotted:** IQ (platform); Duo / Cisco Duo (security); Secure Access / SSE (security); AI Defense (security);
  Hypershield (security); Secure Workload (security); Talos Threat Intel Center (security); SD-WAN / Catalyst SD-WAN / Viptela (networking)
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
| Anything you will film | `state-and-timing` (what clicks change, load times, what is staged), `traps-and-evidence` (what to blur, what not to claim), and `cross-launch` § Loading and reading the screen. These cover the shell; each product's own clicks, waits, and things to blur are on its page |

## Navigation

- **The top bar changes between loads and pages.** Click a button by its label, never its position. When it is missing,
  open the grid button "Open product search": it lists Platform Services, Products, and Apps [verified 2026-12-07]. Inside
  Hyperfabric it once showed only its search field: go Home first [verified 2026-12-06]. Catalyst Center is never listed.
- Products opened from the top bar or that menu stay in the same tab [verified 2026-12-06]. **These open a new tab:** Catalyst
  Center (Meraki > PseudoCo + Bangalore > Organization Summary > "India") and Inventory's "View in" buttons, one of which lands
  on a Meraki sign-in page. Per product: `areas/cross-launch.md` and `areas/inventory-assets.md`.
- Typed addresses fail where menus work: navigate by clicking [verified 2026-11-16].
- **Licensing and admin pages, plan around them:** Licensing (product menu only), Meraki Organization > License Info,
  Security's landing page, Catalyst Center's Health banner, and Hyperfabric Subscriptions read as licensing claims when
  filmed by accident. Admin Console Users, Audit Log and Token Usage show real people: never open them on camera
  [verified 2026-12-06].

## Actions that change state

Other demo users see most of these. The shell's list is in `areas/state-and-timing.md`; each product's own are on its page.

- **Opening the Actions tab selects its first row**, and so do its tabs, filters, and search [verified 2026-12-06], and
  "Reset all" [verified 2026-12-07]. A row with no analysis starts one and saves it for everyone. The safe way in is to type the
  search while the list is still loading (`areas/home-actions.md`) [verified 2026-12-08].
- Every Assistant prompt adds to a shared thread. Canvas "+ New" makes a board that cannot be deleted; new boards start
  with the demo login's name [verified 2026-12-06].
- Opening a ThousandEyes event sends a summary request by itself; whether it saves anything is unknown [verified
  2026-12-21]. A Meraki alert marked Agent-managed starts an analysis on click [verified 2026-12-06].
- Match buttons by role and exact name: a part-word match has opened an action [verified 2026-09-24] and sent a prompt
  [verified 2026-12-06]. In the product menu, match the button's exact text instead [verified 2026-12-07].

## Traps

The shell's list, with what to blur, is in `areas/traps-and-evidence.md`; each product's own are on its page.

- **Sign-ins expire:** Cloud Control overnight, and ThousandEyes twice in one day while Cloud Control stayed signed in.
  Check both before a take [verified 2026-12-08]. Sign in again by hand, and never record or screenshot a sign-in page.
- **One dead tab blocks every explorer.** Never open Catalyst Center's Provision > Inventory: it hung twice in one evening.
  Close finished tabs [verified 2026-12-06].
- **Launch addresses can carry a sign-in token** while a product loads (seen for Meraki, ThousandEyes, and Inventory's
  "View in" buttons): keep the address bar and tab title out of frame [verified 2026-12-06].
- **AI answers differ between runs** [verified 2026-12-08], and one evening the AI failed for at least 43 minutes [verified
  2026-12-06]. Probe minutes before the take and plan a fallback.
- **A first zero or empty table can mean loading.** Wait and look again. Page text can include hidden panels and the page
  before: a screenshot decides. Clock times disagree between pages, so narrate dates (`areas/cross-launch.md`).
- **The shared login's settings move:** Meraki turned Japanese once. Read each portal's language before a take [verified
  2026-12-07].
- Always blur or avoid: the demo user's name in the Assistant greeting, Canvas names and headers; the profile menu; the
  Threads panel; organization numbers [verified 2026-12-06].

## Not yet explored

- Never opened: IQ, Models, Identity's Posture and Compliance views. Not reached in the December sessions, with older readings on their
  pages: the Reasoning-mode Skills menu, Reasoning on a canvas, Canvas Share, a working answer from the Nexus Dashboard
  agent. The full list, and most features the docs describe that this tenant lacks, are in `areas/history.md`; each product's own
  are on its page.
