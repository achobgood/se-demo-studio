# Webex: platform map (Control Hub shell and sign-in)

- **Last verified:** 2026-11-18. Older facts carry their own date.
- **Product:** Webex
- **Family:** collaboration
- **Level:** Filmed 2026-10-20: Overview > smart search > one user's licenses > Calling > Contact Center
- **Also called:** Control Hub, Webex Control Hub, Webex Contact Center, WxCC, Webex Calling, Webex AI Agent, Flow Designer, AI Agent Studio, Agent Desktop
- **Environment:** one Webex sandbox tenant with fictional companies, signed in as a full admin (roles "Full admin" and
  "Webex site admin"). Counts and object names are that tenant's: in any other tenant trust the paths, not the data.
- **Source jobs:** Contact Center menu flow (2026-10-14), AI agent (2026-10-16, redone 2026-11-18), Control Hub
  overview (2026-10-20), Webex Ops (2026-10-26). Labels are explained in `knowledge/README.md`.
- **Other files:** `areas/contact-center.md` (Contact Center pages, Flow Designer, Debug, Interaction History, Agent
  Desktop), `areas/ai-agent-studio.md`, `areas/calling.md`. For Control Hub opened inside Cisco Cloud Control, use
  `knowledge/cloud-control/areas/collaboration-control-hub.md` instead.

## Navigation

- **Work only in the tab the person signed in to.** A new tab at `admin.webex.com` lands on the sign-in page, every time
  it was tried [verified 2026-10-14, 2026-10-16, 2026-10-20, 2026-10-26, 2026-11-18]. Explorers cannot each open their
  own Control Hub tab: plan one Control Hub driver at a time.
- Move with clicks in the page. Off camera, `history.pushState` plus a `popstate` event changes page without a reload
  [verified 2026-10-26]. Reloading the signed-in tab kept the sign-in [verified 2026-10-26].
- Flow Designer and AI Agent Studio open in new tabs from buttons in Control Hub, already signed in [verified
  2026-11-18]. Agent Desktop has its own address and tab [verified 2026-10-14].
- The left menu has three groups, Monitoring, Management, and Services. Services > Contact Center replaces it with its
  own menu; "Main Menu" goes back [verified 2026-10-20].
- Menu text matches a hidden copy first: click by position or with a visible-only locator [verified 2026-11-18].
- **Licensing and admin pages, keep off camera:** Contact Center > Overview (license use and an overage count), Meeting >
  Sites (a subscription ID), Users (email addresses), the "Pro" label in a user's Security section [verified 2026-10-20].

## What lives where

- **Overview:** role card, "What's new" list, and a yellow banner about emergency call settings [verified 2026-10-20].
- **Smart search (header):** settings matches and suggested questions, 3 to 5 s after typing stops. No AI-written answer
  block appeared for three queries [verified 2026-10-20].
- **Users:** a location filter narrows the list; a user's record shows licenses by service [verified 2026-10-26].
- **Devices:** two, one offline and one expired, plus one waiting for activation [verified 2026-10-26].
- **Analytics and Workspaces:** zeros or empty in this tenant [verified 2026-10-20].

## Actions that change state

- A suggested question in smart search opens an AI Assistant conversation, which is kept: do not click it on a look-only
  pass [verified 2026-10-20]. Overview > Customize changes the layout.

## Slow steps

- Control Hub pages 2 to 6 s; Flow Designer 8 to 12 s; AI Agent Studio about 15 s [verified 2026-11-18].

## Traps

- The search result for Calling > Call Recording opened a blank page [verified 2026-10-20].
- Emergency-call and inactivity banners sit above several pages: frame below them [verified 2026-10-20].

## Evidence that is easy to overstate

- **Name:** Cisco is renaming Webex Control Hub to Collaboration Control Hub. Say "Control Hub" [docs 2026-10-20].
- **Alerts:** the page is called Notifications, and threshold alerts need a rule someone wrote [docs 2026-10-20].
- **History:** standard customers keep 3 months of analytics, Pro Pack 13 [docs 2026-10-20].
- Messaging collaboration restrictions are a Pro Pack feature [docs 2026-10-20].

## Not yet explored

- Notifications, Troubleshooting, Reports, Customer Journey Data, Cisco AI Assistant.
