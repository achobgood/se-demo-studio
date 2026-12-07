# Platform census: every surface, covered or skipped with the owner's reason (L109)

List every surface before exploring: each group and entry in the product menu, each top-bar item, each app, and
each AI feature (assistant modes, AI buttons on pages), plus one row per feature the docs and marketing name
(item 8 of research/PRODUCT_UNDERSTANDING.md), marked "Docs:" in Group. Status: "covered" (opened once, its tabs and
sub-pages named in the report), "covered: not in this build", "skipped: owner said ..." (quote it), or "down: <what
failed, when>" during an outage, which stays open. Explorer is the tag the row is given to, one product per explorer.
`python3 lib/census_check.py` must exit 0 before the owner checkpoint and the storyboard.

| Group | Surface | Status | Where | Explorer |
|---|---|---|---|---|
