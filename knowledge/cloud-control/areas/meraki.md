# Cisco Cloud Control: Meraki area

- **Last verified:** 2026-12-08. Opened from the Cloud Control top bar (Meraki dropdown: PseudoCo, or PseudoCo +
  Bangalore) or the product menu (Products > Meraki). Signing in again is in `navigation.md`, cross-launch
  timing in `cross-launch.md`, the Assistant in `home-assistant.md`; `history.md` explains the name tags (rc1, rc2,
  rehearsal, take), A-numbers and S-numbers. The rules for every fact are in `knowledge/README.md`.
- **More on this product:** `meraki-networks.md` and `meraki-organization.md`
- **Product:** Meraki
- **Also called:** Meraki Dashboard
- **Family:** networking
- **Level:** Mapped

## Navigation

- Top bar Meraki > PseudoCo opens Meraki inside the Cloud Control shell, in the same tab (timings in
  `cross-launch.md`). Reach a network from Organization > Overview, never the network selector (Traps).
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
- **Meraki lands on the last network used** (Buenos Aires at 20:5x, Mexico City at 22:23); about 14 s
  [verified 2026-12-06].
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
probe template are in `agents.md`.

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
