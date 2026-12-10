# Test input (scripts/test-gates.sh): the same cue as cue_prefix, written as a whole-word match; it must pass.
from timeline import S, E, W, mono
CLIPS = {'take1': dict(rec='take1', keys=[(S('intro'), 1.0), (W('list', 'intro'), 3.0), (W('No', 'intro', exact=True), 6.0), (E('intro'), 9.0)])}
RAMPS = []
SHOTS = [(S('intro'), E('intro'), 'take1')]
REDACT = []
for n, c in CLIPS.items(): c['keys'] = mono(c['keys'], n)
