---
name: explore-product
description: Use when someone asks about a Cisco product's live interface (dCloud or a sandbox) and does not want a video - where to click, what a page shows, whether a feature works, what changed since the last look, a click path for a customer call, a named action such as "make me a canvas board", "go look at Cloud Control", or returning to a jobs/explore-* workspace. Not for planning, recording, or revising a demo video.
model: claude-opus-5-6
effort: high
---

# Explore a product

Answer questions about a product's interface from the studio's notes and the live demo, and save what you learn so the
next session starts further along. No interview, storyboard, or builder: that is `record-demo`.

The notes are a dated map. The live screen is the fact.

## 1. Find the right notes

1. Name the product and the goal from the conversation. Ask only for what is missing.
2. Run `scripts/find-notes.sh <product words>`. Read the title and environment of each file it names under "Start from"
   before you use it, and tell the person which demo and login it came from. Files under "Passing mentions" are leads
   only. Skip what it says on how much to explore and its closing advice, which are for video jobs. For a family
   ("security") it lists products: ask which one.
3. Read `INDEX.md` if there is one, then search the map's folder and the workspace (step 3) for the words of the question
   (`grep -rniE 'firmware|complian' knowledge/cloud-control`) and open the files that match.
4. Quote each fact's own date, often older than the file's header. A page that is only related is a lead: say what it
   shows and what it does not.

No map of its own for this product, or a different sandbox: ask which demo or sandbox to use, check that it holds no
customer data, and start a new map in the workspace, in the layout in `knowledge/README.md`. Do not copy the other map in.

## 2. Choose how far to go

| Request | Do |
|---|---|
| A named action ("make me a board") or "check it live" | Go live (steps 3 and 4) and do it, even when the notes explain how. |
| A customer call | Give the known path and its gaps now, then have that exact path run once live. When setup will not finish in time, guide them through it in their own window. When the path creates something, creating it is the one live run: agree which of you does it. |
| "What changed", "go look at...", "is X working yet" | Change check (step 5). Plan it before the first live look. |
| "Where is...", "does it have..." | Answer from the notes with their date, mark any missing click **not confirmed**, and offer a live check. Look live when the notes do not answer it or disagree. |

## 3. Open the workspace

Each product has one standing workspace, `jobs/explore-<product>/`. Reuse it; create it only when it is missing. Run these
from the studio root.

1. `ls -d toolkit/node_modules/playwright-core toolkit/node_modules/ffmpeg-static`. If either is missing, tell the person the
   first look needs a download of about 400 MB, then run `scripts/setup.sh`. "SETUP INCOMPLETE" for the OpenRouter line
   alone is fine: exploring does not use it.
2. If the workspace is missing: `scripts/new-job.sh explore-<product>`, then set `title`, `app_url`, `app_match`, and
   `"theme": null` in its `job.json`.
3. Bring the workspace's `research/` up to date from this product's own files in step 1: the map with its `areas/`, and
   `ASK_ROUTING.md`, which can come from a different folder. When both sides have news, merge fact by fact and keep the
   dates; never copy over a finding that only the workspace has.
4. `scripts/chrome.sh explore-<product> <start page>`. Ask the person to sign in in that window, even if they have the demo
   open elsewhere: the studio's sign-in and token safeguards work only there. If it says Chrome is already running, it
   ignored the start page: ask them to return to the demo in that window. Wait until they say they are in. On a call they
   present from their own window.

| Product | `app_url` | `app_match` | Start page |
|---|---|---|---|
| Cloud Control | `https://cloud.cisco.com/home` | `cloud.cisco.com` | `https://dcloud2-rtp.cisco.com/content/instantdemo/agenticops-with-cisco-cloud-control`, where they sign in and launch the demo |

## 4. Look

Before the first click, read what the notes say about navigation, state changes, and traps for the pages you will open. For
Cloud Control, the main map's table names the pages to read.

Work from the workspace folder. Put double quotes inside the single-quoted script, and `await` every click:

```sh
node capture/tab.js look 'await safeClick("button", "Open product search"); await sleep(3000); await shot("menu"); return await dtext({visibleOnly: true})'
```

When `safeClick` finds no match because an icon's text joins the name (Cloud Control's product menu), match the visible
text and still require exactly one:

```sh
node capture/tab.js look 'const l = page.locator("button,a,[role=button],[role=link]").filter({hasText: /^\s*Licensing\s*$/}).filter({visible: true}); const n = await l.count(); if (n !== 1) return "STOP: " + n + " matches"; await l.click(); await sleep(6000); await shot("licensing"); return await dtext({visibleOnly: true})'
```

- **Read the output every time.** The command exits normally even when a click failed: `ERR`, `STOP`, or `REFUSED` means it
  did not happen. Confirm the new page or saved result before you go on.
- **Navigate** by the product's own menus and links; never type an inner address.
- **Sign-in pages:** after any hand-off to another product, and when you return to an open window, run
  `return await C.signInReason(page)` before you read the page. If it returns anything, stop, leave the tab open, and ask
  the person to sign in.
- **Open what the request needs,** including pages the notes list as changing something, and say what the effect is. In a
  change check, a page that starts something when opened (Cloud Control's Actions tab) follows step 5, item 5. Ask the
  product's AI when the request needs its answer, one question per new thread.
- **Do what they clearly asked for, once.** Ask first only when the target or the action is unclear. Find the control before
  you promise it. Before you create something, say if it cannot be deleted and that other demo users will see it, name
  included; then click once and check the list before any second click. Have them open the result in the window they will
  present from.
- Log every AI question and every change with `python3 lib/logchange.py "what" "where" "why"`.
- **More than three product areas in depth:** launch `demo-explorer` agents, one area each. Read single opening pages
  yourself, one after another. Your own tab counts toward
  `max_explorers` in `job.json`. Put this in each brief: the workspace path and a tag; the map is in `research/`, not
  `research/prior/`; check only the assigned pages; no whole-product sweep, AI questions, retries, or demo flows unless
  listed here; make no changes; return dated readings and gaps. When only the signed-in tab works, set `"sso": true` and
  check the areas one after another yourself.

## 5. Change check

1. Cover the areas they named. If they named none: Home, the top bar, the product menu, the opening page of every product
   and platform page in that menu, and whatever the map and area files last listed as failing. List anything you leave out
   as not checked.
2. Before the first look, list each surface in `research/RECHECK.md` with its last reading, that reading's date, and an
   empty "Now" column. Give each explorer its rows; you fill in the table.
3. Compare like with like: the same demo, role, page, and filters, after loading settles. Some products reopen
   the last page used, so go to the page the earlier reading came from. With no earlier reading, write
   "first seen here", not "new".
4. For a difference in layout, run `await page.reload()` three times, reopen the same view by its menu each time, and report
   the count ("on the top bar in 1 of 4 loads"). For a feature that works or fails, count real attempts at it, not reloads.
5. When a retest would create or save something they did not ask for, ask first; without a yes, it is not checked.
6. Sort every difference: **product** (menus, pages, features, wording, what works), **demo data** (counts, alerts, health
   scores, which move by themselves), or **not checked**, with the reason.

## 6. Save it

Do this after every live look, however short. Never edit `knowledge/`.

- Merge new facts into the full map in the workspace's `research/`, by the rules in `knowledge/README.md`: date and label
  each one, keep the old value beside the new. Leave out customer names: these files can reach a public repo.
- Something the person saw in their own window goes in as "reported by the person" with the date, not as verified.
- Right under the title of `PLATFORM_MAP.md`, **even when only an area file changed**, and of each other file you changed,
  add the line `- **Last updated:** <YYYY-MM-DD> (partial: <pages looked at>)`. Replace an earlier line of this form; leave
  the "Last verified" text below it as it is. `find-notes.sh` picks by the map's date alone, so without this the next
  session is sent to an older copy.
- Add only what you touched. Something seen and not opened goes under Not yet explored, or on the main map's Spotted line
  when it is a product of its own. A page new to the notes starts at `- **Level:** Mapped`; only a finished video makes one Filmed.
- From the studio root, run `scripts/index-notes.sh jobs/explore-<product>/research`, then `scripts/notes.py check
  jobs/explore-<product>/research`, and fix what it prints.
- From the workspace, release each tag with `node capture/tab.js <tag> --close`. The signed-in tab stays open.

## The reply

1. The answer, the click path, or the result first, with exact on-screen names.
2. How current it is: "seen today" or "from our December 6 notes". Mark any click that neither the notes nor the screen
   showed you as **not confirmed**, and say where checking stopped.
3. For a change check: product changes, then what is fixed or newly broken, then one line on demo data, then what was not
   checked.
4. After a live look: where the findings are saved.
