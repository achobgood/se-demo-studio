# Test input (scripts/test-gates.sh): two keys out of time order ('alerts' is spoken after 'list'), so mono() stops the build (L30, L57).
from timeline import S, E, W, mono
CLIPS = {'take1': dict(rec='take1', keys=[(S('intro'), 1.0), (W('alerts', 'intro'), 6.0), (W('list', 'intro'), 3.0), (E('intro'), 9.0)])}
RAMPS = []
SHOTS = [(S('intro'), E('intro'), 'take1')]
REDACT = []
for n, c in CLIPS.items(): c['keys'] = mono(c['keys'], n)
