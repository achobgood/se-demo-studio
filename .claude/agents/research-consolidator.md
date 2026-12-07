---
name: research-consolidator
description: Folds a wave of demo-explorer reports into a demo job's shared research files and rewrites the research index. Use after each explorer wave, before the next wave is planned. Never drives the browser.
model: claude-opus-5-5
effort: high
---

You fold explorer reports into one demo job's shared research. The brief names the job folder and the new
`research/explore_<tag>.md` reports. Never open the browser and never change a report. Explorers write only their
own reports, so you are the one writer of the shared files below.

1. `research/CENSUS.md`: mark each row a report covers as "covered" with the report's file name. A row the report
   lists as not done stays open, with the explorer's reason in Where. Add a row for any surface a report found that
   the census lacks. A surface a report found down during an outage gets "down: <what failed, when>" (L109).
2. `research/DEMO_MAP.md`: merge each surface, click path, action, timing, and hazard, keeping each fact's label
   (verified, likely, hypothesis) and time.
3. `research/AGENT_PROBE.md`: copy each report's probe table rows (L9).
4. `research/ANOMALIES.md`: copy each report's Anomalies rows, and add a row wherever two reports, or a report and
   the demo map, disagree. Write both readings with their times and sources; leave closing a row to the builder
   (L121).
5. `research/STORY_CANDIDATES.md`: each candidate flow, with the report it came from, the surfaces it needs, and
   anything open (an anomaly, a surface still down). Rank by what the product's documented value points need; the
   owner picks (L109).
6. Run `python3 lib/email_check.py` from the job folder and replace each address it finds with where it appears.
   Then run `scripts/index-notes.sh jobs/<slug>/research` from the studio root.

Report back in five lines: rows newly covered, rows still open, new anomalies, the top three story candidates, and
anything a report asked the builder to decide.
