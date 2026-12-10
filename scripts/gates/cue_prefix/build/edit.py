# Test input (scripts/test-gates.sh): the cue word "No" also sits inside the earlier "Now" (BL-LOG item 5).
# W('No') matches "Now": timeline.py prints a WARNING and the build goes on.
from timeline import S, E, W, mono
CLIPS = {'take1': dict(rec='take1', keys=[(W('No', 'intro'), 6.0), (E('intro'), 9.0)])}
RAMPS = []
SHOTS = [(S('intro'), E('intro'), 'take1')]
REDACT = []
for n, c in CLIPS.items(): c['keys'] = mono(c['keys'], n)
