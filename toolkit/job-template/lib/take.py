# Record one voice take or audition through OpenRouter speech (or HeyGen, below), convert to WAV, log the billed cost.
# usage: python3 lib/take.py NAME MODEL VOICE [--text script/speech.txt] [--dir audio/takes] [--extra '{"instructions":"..."}']
# Gemini TTS returns raw 24 kHz PCM; everything else returns MP3. Output: <dir>/NAME.wav plus NAME.log.
# Your own voice clone: MODEL heygen-voice-1 (no slash) calls HeyGen directly; VOICE `me` is HEYGEN_VOICE_ID from the
# studio .env. Sends similarity max (closest to your recording) and job.json "pronunciation_ipa" ({"Meraki": "/məˈrɑːki/"})
# when set; --extra adds other HeyGen fields. The take is denoised (no low cut; --no-denoise to skip).
# A full take of script/speech.txt (into audio/takes) is refused until lib/word_budget.py has passed on the current
# script and takes with the voice's measured rate (L133); auditions and other texts are not checked.
import argparse, json, os, sys, time, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import post, log_cost, generation_cost, check_budget, run_ff, heygen_call, heygen_balance, env_value, job_config
ap = argparse.ArgumentParser()
ap.add_argument('name'); ap.add_argument('model'); ap.add_argument('voice')
ap.add_argument('--text', default='script/speech.txt'); ap.add_argument('--dir', default='audio/takes')
ap.add_argument('--extra', default='{}'); ap.add_argument('--no-denoise', action='store_true')
a = ap.parse_args()
if os.path.normpath(a.dir) == os.path.normpath('audio/takes'):
    from word_budget import voice_gate; voice_gate(a.text)
check_budget()
os.makedirs(a.dir, exist_ok=True)
text = open(a.text).read().strip()
wav = os.path.join(a.dir, a.name + '.wav')
if a.model.startswith('heygen-voice'):
    voice = env_value('HEYGEN_VOICE_ID') if a.voice == 'me' else a.voice
    if not voice: raise SystemExit('VOICE is `me` but HEYGEN_VOICE_ID is not set in the studio .env.')
    if len(text) > 10000: raise SystemExit('HeyGen takes up to 10,000 characters per take; this text has %d.' % len(text))
    body = {'model': a.model, 'voice_id': voice, 'text': text, 'language': 'en', 'similarity': 'max'}
    if job_config().get('pronunciation_ipa'): body['pronunciation_dictionary'] = job_config()['pronunciation_ipa']
    body.update(json.loads(a.extra))
    t = time.time(); b0 = heygen_balance()
    d, h = heygen_call('/models/audio/tts', body, timeout=600)
    raw = os.path.join(a.dir, a.name + '_heygen.wav'); urllib.request.urlretrieve(d['data']['audio_url'], raw)
    if a.no_denoise: run_ff(['-i', raw, wav])
    else: run_ff(['-i', raw, '-af', 'afftdn=nr=18:nf=-45:tn=1,agate=threshold=0.01:ratio=3:attack=5:release=150', wav])
    b1 = heygen_balance(); cost = round(b0 - b1, 4) if b0 is not None and b1 is not None else None
    gid = h.get('X-Request-Id'); log_cost(a.model, 'voice %s (HeyGen %s)' % (a.name, a.voice), cost, gid)
    info = {'out': wav, 'gen': gid, 'cost': cost, 'secs': round(time.time() - t, 1), 'words': len(text.split()),
            'audio_secs': round(d['data'].get('duration', 0), 2)}
    open(os.path.join(a.dir, a.name + '.log'), 'w').write(json.dumps(info)); print(json.dumps(info)); raise SystemExit
pcm = 'gemini' in a.model
body = {'model': a.model, 'input': text, 'voice': a.voice, 'response_format': 'pcm' if pcm else 'mp3'}
body.update(json.loads(a.extra))
t = time.time()
r = post('/audio/speech', body, timeout=600, raw=True)
data = r.read(); gid = r.headers.get('X-Generation-Id')
raw = os.path.join(a.dir, a.name + ('.pcm' if pcm else '.mp3')); open(raw, 'wb').write(data)
if pcm:
    run_ff(['-f', 's16le', '-ar', '24000', '-ac', '1', '-i', raw, wav])
else:
    run_ff(['-i', raw, wav])
cost = generation_cost(gid) if gid else None
log_cost(a.model, 'voice %s (%s)' % (a.name, a.voice), cost, gid)
info = {'out': wav, 'bytes': len(data), 'gen': gid, 'cost': cost, 'secs': round(time.time() - t, 1), 'words': len(text.split())}
open(os.path.join(a.dir, a.name + '.log'), 'w').write(json.dumps(info))
print(json.dumps(info))
