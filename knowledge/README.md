# Product knowledge

What earlier jobs learned about a product, kept so the next job on the same product starts from a map instead of
from zero (L101, L103). The person asking for a demo often sells the product rather than operates it, so the
studio learns the product itself and writes it down here.

Find what exists for a product with `scripts/find-notes.sh <product words>` (for example `scripts/find-notes.sh
cloud control`). It understands other names, short names, and spellings ("sd-wan", "sdwan"), names the product's own
notes to start from or says there are none, and says how much to explore. A family word ("security") lists its products.

## Four layers, each opened only when needed

1. `CATALOG.md`: one line per product, written by `scripts/notes.py` from the page headers. Search it with find-notes.
2. `<product>/PLATFORM_MAP.md`: what every job on the product needs.
3. `<product>/areas/<area>.md`: one part of the product.
4. A job's `research/` and screenshots: opened only to settle a doubt.

One folder per product, side by side. The family is a line on the page, so a renamed or regrouped product moves no
folder. A product seen inside another one (Meraki opened from Cloud Control) is an area page there, with its own Family line,
because its sign-in and data are that demo's; the product on its own gets its own folder.

## Levels

| Level | What the notes hold | What the next video job does |
|---|---|---|
| Spotted | Its name, seen in another product's menu | Explores widely, up to `max_explorers` |
| Mapped | Sign-in, menus, traps, main areas | Explores only what the story needs and the notes lack: one explorer |
| Filmed | A path that worked in a finished video | Rechecks that path live, then films it: no explorer |

Each area page has its own level; one that is not a screen (traps, load times, history) is marked Reference and is never
explored. Nobody maps a whole product in advance: each job adds what it touched and lists what
it saw and did not open.

## Size limits

`PLATFORM_MAP.md` 1,500 words, an area page 2,000. `scripts/notes.py check` (part of `scripts/check-repo.sh`) fails on a page over
its limit. Move a section to a new area page word for word, or cut readings that a newer one replaced; never drop a trap
or a dated fact to fit.

## Layout

Each product folder (`knowledge/cloud-control/`, a short slug) holds:

- `INDEX.md`: every file in the folder with its word count, date, level, and sections. `scripts/index-notes.sh
  knowledge/<product>` writes it and the catalog; never edit either by hand.
- `PLATFORM_MAP.md`: how to drive the product's demo environment. These lines go above its first section:
  `- **Last verified:**` a date (copies are compared by it); `- **Product:**`; `- **Also called:**` other names, comma
  separated; `- **Family:**` platform, networking, security, collaboration, data center, or observability;
  `- **Level:**` Mapped, or `Filmed <date>: <the path that was filmed>`; `- **Spotted:**` products seen from here and not
  opened, as `Name / other name (family); ...`; then the environment, the identity and role used, and the source jobs. Then:
  Navigation; What lives where; Real, staged, or empty; Actions that change state; Agent probe results (dated); Slow steps;
  Traps; Evidence that is easy to overstate; Not yet explored. When it nears its limit, the full sections move to area pages and
  it keeps a table of which page to read when, and the traps and state changes every job needs. A page that shows
  licensing, entitlement, or tenant-admin state gets a line under Navigation as well as under Traps: filmed by accident,
  it becomes a licensing claim on screen.
- `areas/<area>.md`: one file per product or large area reached from the shell, with the same section names, used only
  where it has content. It needs Last verified and Level; add Product, Also called, and Family when it is a product of its own. Each
  title names what the file holds, so `INDEX.md` shows it. More pages on one product start with its name (`meraki.md`,
  `meraki-networks.md`), so a search brings them together.
- `ASK_ROUTING.md`: customer asks mapped to candidate demo paths, in a table with the columns Customer ask,
  Candidate path, Evidence we have, and Recheck and stopping point. Read it at interview Step 1.

## Rules for every fact

- Date it (last verified) and label it: **verified** (seen in the UI or an API response on that date), **docs**
  (official documentation only), **absent** (looked for in the tenant and not found on that date), or
  **hypothesis** (inferred, not checked).
- Re-check it live before a storyboard depends on it (L90). These files are maps, not sources: a claim in a video
  still needs the live screen or an official source in the job's `research/SOURCES.md`.
- This folder is committed to a public repo. Write no real people's names or email addresses (fictional demo
  data and shared demo login names are fine), no session, thread, board, or action IDs, no keys or tokens, and no
  one person's working preferences. Write where an ID appears on screen, not the ID itself.
- Keep it to what helps the next build: click paths, what the data supports, what is staged or empty, what
  changes state, what failed and how it failed.

## Upkeep

- The builder never edits `knowledge/`. A local change to a tracked file in the jobs copy makes the next
  `git pull` that touches that file abort.
- At the end of a job, the builder merges the job's `research/DEMO_MAP.md` and `research/AGENT_PROBE.md` (and the
  explorers' reports) into the product's platform map and writes the result in this layout to the job's own
  `research/PLATFORM_MAP.md` and `research/areas/`, starting from the copy `scripts/find-notes.sh` names (the newest by the date in its
  header, knowledge/ or a job's): new facts with their dates, changed facts with the new date and the old value noted ("15 targets on
  2026-09-24, 17 on 2026-11-16"), and anything that no longer appears marked absent with its date. It writes
  `research/ASK_ROUTING.md` the same way, with this job's ask added. Job folders are not committed;
  `scripts/find-notes.sh` lists these copies newest first.
- At release, the owner copies the newest job's `research/PLATFORM_MAP.md`, `research/areas/`, and
  `research/ASK_ROUTING.md` into the publishing copy's `knowledge/<product>/`, runs `scripts/index-notes.sh
  knowledge/<product>`, and commits them (RELEASING.md). Copy only these, never job folders, and check them against
  the rules above first. A job made before this layout wrote one `research/PLATFORM_MAP.md`: split it into the
  shell and `areas/` files first.
- A new product gets a new folder started from the job's copies, and its Spotted entry leaves the catalog by itself.
