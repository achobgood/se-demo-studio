# Test input (scripts/test-gates.sh): the cue word "No" also sits inside the earlier "Now" (BL-LOG item 5).
# W('No') used to match "Now", the key landed before the 'list' key, and mono() dropped it with only a WARNING.
from timeline import S, E, W, mono
CLIPS = {'take1': dict(rec='take1', keys=[(S('intro'), 1.0), (W('list', 'intro'), 3.0), (W('No', 'intro'), 6.0), (E('intro'), 9.0)])}
RAMPS = []
SHOTS = [(S('intro'), E('intro'), 'take1')]
REDACT = []
for n, c in CLIPS.items(): c['keys'] = mono(c['keys'], n)
