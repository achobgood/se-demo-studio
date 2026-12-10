# Shared reading of the talk track. script/speech.txt holds one paragraph per segment, separated by blank lines,
# in the same order as script/segments.json. Respellings (spoken form -> written form) live in job.json "respell",
# e.g. {"S D WAN": "SD-WAN", "Thousand Eyes": "ThousandEyes"}; captions and alignment use the written form.
import json, os, re
from common import JOB, job_config

def respell():
    return job_config().get('respell', {})

def paragraphs(written=True):
    txt = open(os.path.join(JOB, 'script', 'speech.txt')).read()
    if written:
        for spoken, w in respell().items():
            txt = txt.replace(spoken, w)
    return [p.strip() for p in re.split(r'\n\s*\n', txt) if p.strip()]

def segments():
    d = json.load(open(os.path.join(JOB, 'script', 'segments.json')))
    segs = d['segments']; paras = paragraphs()
    if len(segs) != len(paras):
        raise SystemExit('script/segments.json has %d segments but script/speech.txt has %d paragraphs; they must match 1:1.' % (len(segs), len(paras)))
    return d, segs

def ntok(s):
    return re.sub(r'[^a-z0-9]', '', s.lower())

def tokens(text):
    return [t for t in (ntok(p) for p in re.split(r'[\s\-]+', text)) if t]

_ONES = {w: i for i, w in enumerate('zero one two three four five six seven eight nine ten eleven twelve thirteen '
                                     'fourteen fifteen sixteen seventeen eighteen nineteen'.split())}
_TENS = {w: 10 * i for i, w in enumerate('twenty thirty forty fifty sixty seventy eighty ninety'.split(), 2)}
def number(toks):
    # the value of a whole number given as tokens, in digits (['25']) or words (['twenty', 'five']); None if it is not
    # one. Speech-to-text often writes a spoken number word as digits (L55).
    if len(toks) == 1 and toks[0].isdigit(): return int(toks[0])
    total = cur = 0
    for t in toks:
        if t in _ONES: cur += _ONES[t]
        elif t in _TENS: cur += _TENS[t]
        elif t == 'hundred' and cur: cur *= 100
        elif t in ('thousand', 'million') and cur: total += cur * (1000 if t == 'thousand' else 1000000); cur = 0
        elif t == 'and' and (cur or total): continue
        else: return None
    return total + cur if toks else None
