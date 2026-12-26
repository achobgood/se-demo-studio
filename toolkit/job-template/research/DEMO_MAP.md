# Demo map: <product and environment> (explored <date>, <start> to <end>)

Identity: <which demo login and role; which surfaces it was signed in to>.
Prior notes read first: <the research/prior/ files>. Facts re-checked live are
marked with today's date; facts carried over unchecked say so.
Labels: **verified** = seen in the UI or an API response today; **docs** = official documentation only;
**absent** = looked for and not found; **hypothesis** = inferred, not checked.

Per surface: the identity it needs, and whether the version on screen is the one live traffic uses (L46).

| Surface | Exact path (clicks) | Demo data there | Actions available and whether they change state | Timing | Notes |
|---|---|---|---|---|---|
| | | | | | |

## Agent availability

Which AI agents or features answered and which errored (L9). Details in `research/AGENT_PROBE.md`.

## Slow steps

| Step | Time | Notes |
|---|---|---|
| | | |

## Which incidents the data supports end to end

## Hazards

State-changing controls (name the exact control and any selector that hits it by accident), shared-tenant
effects, hangs, and the redaction list: every place a real person's name, an email address, or an ID shows.

## Direct links and new tabs

Which surfaces open a new tab, which direct links work, and the menu path to use where a link is refused (L44, L45).

## Events the screen cannot show

Where the product records them, and what stands in for them on screen (L41, L50). When that record masks an input,
point at the result it produced, not the input (L41).

## For the platform map

At the end of the job, merge this file into this job's `research/PLATFORM_MAP.md` and `research/areas/`
(the layout in `knowledge/README.md`), started from the newest copies `scripts/find-notes.sh` lists, with dates (L101, L103). Never edit `knowledge/`;
the owner copies the files there at release. Note here anything that changed since the platform map was last
verified.
