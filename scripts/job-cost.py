#!/usr/bin/env python3
"""What a job has cost in Claude use so far, by stage, against its target. The OpenRouter spend is lib/spend.py's.

usage: scripts/job-cost.py <slug> [--log]      --log adds the line to jobs/<slug>/logs/claude_cost.jsonl
Reads the token counts in this Mac's own Claude Code session records for the studio folder (~/.claude/projects) and
prints numbers only. Nothing is sent anywhere. A session belongs to the job its tool calls name most, and its
subagents go with it. Stages end at the marker lines in jobs/<slug>/STATUS.md. Dollars are Anthropic's list prices: on
a subscription they are a measure of use, not a bill. The target is claude_target_usd in job.json: the session's own
estimate (starting points, 2026-12-26: about 75 for a product new to the studio, 40 for one with notes, 20 for a small change).
"""
import collections, datetime, glob, json, os, re, sys

# $ per million tokens: input, cache write 5 min, cache write 1 h, cache read, output (platform.claude.com pricing page, 2026-12-26)
PRICES = [('fable-5-2', 8, 10, 16, .20, 40), ('fable-5-1', 10, 12.5, 20, .25, 50), ('opus-5-6', 4, 5, 8, .20, 20),
          ('opus-5-5', 4, 5, 8, .20, 20), ('sonnet-5-6', 2, 2.5, 4, .10, 10), ('sonnet-5-5', 2, 2.5, 4, .10, 10)]
HAIKU = ((.10, .125, .20, .01, .50), (.50, .625, 1, .05, 2.50))              # haiku-5-5: up to 100,000 tokens, over it
STAGES = [('STORYBOARD READY', 'to the storyboard'), ('RECORDING DONE', 'recording'), ('ROUGH CUT READY', 'voice and first cut'),
          ('FINAL READY', 'review and final')]
OVER = 1.25                                                                  # ask the owner past this share of the target

def price(model, u):
    c = u.get('cache_creation') or {}; w1 = c.get('ephemeral_1h_input_tokens', 0); w5 = u.get('cache_creation_input_tokens', 0) - w1
    n = [u.get('input_tokens', 0), w5, w1, u.get('cache_read_input_tokens', 0), u.get('output_tokens', 0)]
    p = HAIKU[sum(n[:4]) > 100000] if 'haiku-5-5' in model else next((r[1:] for r in PRICES if r[0] in model), None)
    return None if p is None else sum(a * b for a, b in zip(n, p)) / 1e6

def read(f):
    """[(utc time, model, usage)] with one row per message, and how often each job is named in tool calls."""
    msgs, jobs = {}, collections.Counter()
    for line in open(f, encoding='utf-8', errors='ignore'):
        try: d = json.loads(line)
        except ValueError: continue
        m = d.get('message')
        if d.get('type') != 'assistant' or not isinstance(m, dict) or not m.get('usage'): continue
        msgs[m.get('id')] = (d.get('timestamp', ''), m.get('model', ''), m['usage'])
        for b in m.get('content') or []:
            if b.get('type') == 'tool_use': jobs.update(re.findall(r'\bjobs/([\w.-]+)', json.dumps(b.get('input', {}))))
    return list(msgs.values()), jobs

def stage_ends(status):
    """[(utc time, stage)]: the last time each marker was written, in order."""
    last = {}
    try: lines = open(status, encoding='utf-8').read().splitlines()
    except OSError: return []
    for l in lines:
        m = re.match(r'(20\d\d-\d\d-\d\d \d\d:\d\d:\d\d) (.*)', l)
        if m:
            for k, name in STAGES:
                if m[2].startswith(k): last[name] = datetime.datetime.fromisoformat(m[1]).astimezone(datetime.timezone.utc)
    ends, floor = [], None
    for _, name in STAGES:                                                   # a stage redone later ends later; keep them in order
        if name in last and (floor is None or last[name] > floor): floor = last[name]; ends.append((floor, name))
    return ends

def main():
    a = [x for x in sys.argv[1:] if x != '--log']
    if len(a) != 1: sys.exit(__doc__)
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    d = os.getcwd()
    while d != '/' and not os.path.exists(d + '/.demo-studio'): d = os.path.dirname(d)
    root = d if d != '/' else root
    slug = a[0]; job = f'{root}/jobs/{slug}'
    if not os.path.isdir(job): sys.exit(f'No folder {job}')
    proj = os.path.expanduser('~/.claude/projects/') + re.sub(r'[^A-Za-z0-9]', '-', root)
    ends, cost, skipped, n = stage_ends(job + '/STATUS.md'), collections.Counter(), collections.Counter(), 0
    for f in glob.glob(proj + '/*.jsonl'):
        subs = [read(s) for s in glob.glob(f[:-6] + '/subagents/**/*.jsonl', recursive=True)]
        rows, jobs = read(f)
        for _, j in subs: jobs.update(j)
        if not jobs or jobs.most_common(1)[0][0] != slug: continue
        n += 1
        for ts, model, u in rows + [r for s, _ in subs for r in s]:
            c = price(model, u)
            if model == '<synthetic>': continue
            if c is None: skipped[model] += 1; continue
            t = datetime.datetime.fromisoformat(ts.replace('Z', '+00:00')) if ts else None
            cost[next((name for e, name in ends if t and t <= e), 'after the last marker' if ends else 'so far')] += c
    if not n: sys.exit(f'No Claude Code session on this Mac names jobs/{slug} most.')
    try: target = float(json.load(open(job + '/job.json')).get('claude_target_usd') or 0)
    except (OSError, ValueError): target = 0
    total = sum(cost.values()); order = [s for _, s in STAGES] + ['after the last marker', 'so far']
    parts = [f'{s} ${cost[s]:.0f}' for s in order if cost[s] >= .5]
    print(f'Claude use for {slug}: about ${total:.0f} at list price' + (f', target ${target:.0f}' if target else ', no target set') + f' ({"; ".join(parts)}). {n} sessions.')
    if skipped: print('Not priced: ' + ', '.join(f'{v} messages from {k or "an unnamed model"}' for k, v in skipped.items()))
    if target and total > OVER * target: print(f'OVER TARGET: {total / target:.1f} times the target. Ask the owner before the next stage.')
    if '--log' in sys.argv:
        os.makedirs(job + '/logs', exist_ok=True)
        with open(job + '/logs/claude_cost.jsonl', 'a') as f:
            f.write(json.dumps({'time': datetime.datetime.now().isoformat(timespec='seconds'), 'total': round(total, 2), 'target': target, 'stages': {k: round(v, 2) for k, v in cost.items()}}) + '\n')

if __name__ == '__main__': main()
