# Demo studio

This folder is a studio for recording narrated virtual SE product demos from a live, signed-in product.

- When someone asks to record, make, or build a demo (for example "help me record a demo"), to come up with a
  demo idea or scenario for a video, or to continue or redo a video job in `jobs/`, use the `record-demo` skill. It interviews
  them, sets up the job, launches the builder, and stops for their approval at the storyboard.
- When someone asks about a product's live interface and does not want a video (where to click, what changed since the
  last look, a path to follow on a call, a named action such as making a canvas board), or returns to a
  `jobs/explore-*` workspace, use the `explore-product` skill.
- Start sessions from this folder: the studio's agents in `.claude/agents` only register here.
- Run on Opus 5.6 at high effort (`claude-opus-5-6`, set in `.claude/settings.json`). If the session is on
  another model or effort, ask the person to run `/model claude-opus-5-6` and `/effort high` before continuing.
  NodeTerm sessions use the same exact model id, never the `opus` alias. Work handed to a
  "subsession" or "session" runs as a separate NodeTerm session, never an in-process subagent (L135).
- Never read `.env`, never ask for or print the OpenRouter key, and never type or store passwords, codes,
  cookies, or tokens for the person. Never record or screenshot a sign-in page.
- Demo environments with fictional data only (dCloud, a lab, or the person's own sandbox). Never a customer's
  tenant or production system: its screens would go to Anthropic and to OpenRouter models.
- Work for a job stays in `jobs/<slug>/`. Do not modify `knowledge/`, `toolkit/`, `examples/`, or `.claude/`
  during a job; improvements to the studio itself are a separate task the person asks for.
- The person asking for a demo may sell the product rather than operate it. Learn the product yourself in the
  signed-in environment until you can drive it unaided, and write down what you learn (L101).
- Before planning any demo, run `scripts/find-notes.sh <words from the ask>`, choose the products in its table that fit the
  request, and read their notes (L103). How much to explore is your judgement from what those notes hold.
- What earlier jobs learned about a product is in `knowledge/<product>/` (start at its `INDEX.md`), or in a newer
  job's `research/`: the table from `scripts/find-notes.sh` shows the newest copy.
- Research runs in parallel subagents from the start: `demo-researcher` for documentation, `demo-explorer` agents
  for the product, a part each (the builder launches them, as many as it judges the story needs).
- Lessons from past jobs are in `.claude/skills/record-demo/references/LESSONS_LEARNED.md`. The builder reads the
  lessons each part of its prompt cites (`scripts/lessons-for.sh`); anyone else reads a lesson before departing from
  a rule that cites it.
- Motion segments only where the environment cannot show a step or an abstract scene clearly helps, never as
  decoration. Rules: `.claude/skills/record-demo/references/MOTION.md`, read only for such a job or a style
  reference (L104).
- Learner- and customer-facing copy: no em dashes, no slogan stacks, plain and specific.
