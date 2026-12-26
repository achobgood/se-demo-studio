# Webex: Contact Center area (Control Hub pages, Flow Designer, Debug, Interaction History, Agent Desktop)

- **Last verified:** 2026-11-18. Older facts carry their own date. Sign-in and menus are in `../PLATFORM_MAP.md`.
- **Level:** Filmed 2026-11-18: Flow Designer, the AI agent step > one recorded call > Interaction History for it
- **Also called:** Webex Contact Center, WxCC, Flow Designer, Agent Desktop

## Navigation

- **Flows:** Contact Center > Flows > type the flow's name in "Search by name" > the open icon at the right end of the
  row. A new tab opens on the **Draft**, read-only [verified 2026-11-18].
- **Show what live calls run, not the Draft:** the arrow beside the flow name > Version history > the eye "View Version N"
  on the row marked Latest. The Export icon is right beside the eye [verified 2026-11-18].
- **A flow step's settings:** Search flow, type the step's name, Enter. Its panel opens [verified 2026-11-18].
- **A call's path:** Debug (bottom left) > click the row's time stamp, 10 to 12 s. A new call appears within about 10 s
  of its first step [verified 2026-10-14].

## What lives where

| Page | What it shows | Before filming |
|---|---|---|
| Flows | 59 flows [verified 2026-11-18] | Filter first: the full list is other projects |
| Flows > Global Variables | Name, default value, "Make agent viewable", desktop label [verified 2026-10-14] | Filter first: the full list names variables such as AuthKey and RefreshToken |
| Entry Points | Phone number and mapped flow [verified 2026-10-26] | Open the record: the list's "Mapped flow" says None for a flow attached through the API |
| Queues | Routing type, skill requirements [verified 2026-10-26] | Filter first |
| Interaction History | Voice calls back at least a month; a call's page shows times, participants, transfers, entry point, queue [verified 2026-11-18] | Blur the caller number (ANI). Set the dates: the picker remembers the last month shown |
| Debug, one step | Inputs and outputs. `promptsTts` holds the sentence the caller heard [verified 2026-10-14] | Blur the Origin column |
| Analyze | "Today" draws each call's path on the canvas; it opens on the last 15 minutes [verified 2026-10-14] | Pick the range off camera |
| Agent Desktop | Offer with 15 s to answer, then the call variables marked agent viewable [verified 2026-10-14] | Blur caller numbers |

## Real, staged, or empty

- **Strong and proven end to end:** change a global variable's default value in Control Hub, call again, and the next
  call speaks the new value. Debug and Agent Desktop both show it [verified 2026-10-14].
- An AI agent answered a real call from start to finish; Interaction History lists it as a participant, with no transfer
  and no queue [verified 2026-10-16, still listed 2026-11-18].
- Handing a caller from the AI agent to a person was never tried on a call [absent 2026-11-18].

## Actions that change state

- Flow Designer: the Edit toggle (it works even in the version view), Save, Publish, Export.
- Control Hub: a variable's default value (the next call uses it), Interaction History > Download as CSV.
- Agent Desktop: Available, Answer, End, Submit Wrap Up.

## Slow steps

- Version view about 5 s; Interaction History list 8 s, one call 6 s; saving a variable under 2 s.

## Traps

- **Do not narrate canvas lines in a flow built through the API.** The AI agent step drew no Handled or Escalated exits,
  though calls took them. Show the path in Debug [verified 2026-11-18].
- Going from Debug back to Design returns to the Draft [verified 2026-11-18].
- Draft and published versions are laid out differently: record positions in the one you will film [verified 2026-10-14].
- The first open can show a "Discover new features" window: close it before a take [verified 2026-10-14].
- Agent Desktop's Answer button sits in a shadow DOM that text locators missed: click by position or walk the shadow
  roots. An unanswered offer sets the agent unavailable [verified 2026-10-14].
- The wrap-up list held codes from another project: cut before it opens [verified 2026-10-14].
- A queue created with a team drops its skill rules without an error, and cannot be switched to skills later: create it
  as skills-based [verified 2026-10-26].

## Evidence that is easy to overstate

- Debug's date picker goes back 30 days. Do not promise the path of an older call [hypothesis 2026-11-18].
- "No recordings" on a call means none in Webex, not that the demo team has none [verified 2026-11-18].

## Not yet explored

- Supervisor views, digital channels, Customer Journey Data, a transfer from AI agent to person.
