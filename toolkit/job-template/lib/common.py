# Shared helpers for every job script. Run scripts from the job folder: `python3 lib/<script>.py ...`.
# Finds the studio root (the folder holding .demo-studio), the bundled ffmpeg, the OpenRouter key,
# and enforces the job's spend cap from logs/costs.jsonl before any paid call.
# HeyGen (optional, for your own voice clone) is called directly with HEYGEN_API_KEY from the same .env.
import json, os, sys, time, urllib.error, urllib.request

JOB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def _studio():
    d = JOB
    while d != os.path.dirname(d):
        if os.path.exists(os.path.join(d, '.demo-studio')):
            return d
        d = os.path.dirname(d)
    sys.exit('Cannot find the studio root (.demo-studio). Run jobs from inside the studio folder.')

STUDIO = _studio()
NM = os.path.join(STUDIO, 'toolkit', 'node_modules')
FF = os.path.join(NM, 'ffmpeg-static', 'ffmpeg')
FFPROBE = os.path.join(NM, 'ffprobe-static', 'bin', 'darwin', os.uname().machine.replace('x86_64', 'x64'), 'ffprobe')
COSTS = os.path.join(JOB, 'logs', 'costs.jsonl')
API = 'https://openrouter.ai/api/v1'

def job_config():
    p = os.path.join(JOB, 'job.json')
    return json.load(open(p)) if os.path.exists(p) else {}

def api_key():
    k = os.environ.get('OPENROUTER_API_KEY')
    if k:
        return k
    env = os.path.join(STUDIO, '.env')
    if os.path.exists(env):
        for line in open(env):
            line = line.strip()
            if line.startswith('OPENROUTER_API_KEY='):
                k = line.split('=', 1)[1].strip().strip('"').strip("'")
                if k:
                    return k
    sys.exit('OPENROUTER_API_KEY is not set. Put it in the studio .env (see .env.example), never in chat.')

HEYGEN = 'https://api.heygen.com/v3'

def env_value(name):
    v = os.environ.get(name)
    if v:
        return v
    env = os.path.join(STUDIO, '.env')
    if os.path.exists(env):
        for line in open(env):
            line = line.strip()
            if line.startswith(name + '='):
                v = line.split('=', 1)[1].strip().strip('"').strip("'")
                if v:
                    return v
    return None

def heygen_call(path, body=None, timeout=300):
    # Direct HeyGen API, for your own voice clone (OpenRouter's heygen/ models reach only HeyGen's public voices).
    k = env_value('HEYGEN_API_KEY')
    if not k:
        sys.exit('HEYGEN_API_KEY is not set. Put it in the studio .env (see .env.example), never in chat.')
    h = {'X-Api-Key': k, 'Accept': 'application/json'}
    if body is not None:
        h['Content-Type'] = 'application/json'
    req = urllib.request.Request(HEYGEN + path, data=json.dumps(body).encode() if body is not None else None, headers=h)
    try:
        r = urllib.request.urlopen(req, timeout=timeout)
    except urllib.error.HTTPError as e:
        msg = e.read().decode()[:800]
        if e.code == 401:
            sys.exit('HEYGEN KEY REJECTED (401): check HEYGEN_API_KEY in the studio .env. ' + msg)
        if e.code == 402:
            sys.exit('HEYGEN OUT OF CREDIT (402): add funds in your HeyGen account, then rerun. ' + msg)
        sys.exit('HEYGEN ERR %s %s' % (e.code, msg))
    return json.load(r), r.headers

def heygen_balance():
    try:
        return heygen_call('/users/me', timeout=30)[0]['data']['wallet']['remaining_balance']
    except (Exception, SystemExit):
        return None

def cost_rows():
    # The logged paid calls. A price that was not ready when a call was logged is looked up again here and kept in
    # logs/prices.json (costs.jsonl stays append-only, so parallel scripts cannot overwrite each other's lines).
    rows = []
    for line in open(COSTS) if os.path.exists(COSTS) else []:
        try:
            rows.append(json.loads(line))
        except Exception:
            pass
    kept = os.path.join(os.path.dirname(COSTS), 'prices.json')
    try:
        prices = json.load(open(kept))
    except Exception:
        prices = {}
    known = len(prices)
    for r in rows:
        gid = str(r.get('id') or '')
        if r.get('cost') is None and gid.startswith('gen-'):   # OpenRouter ids only
            if gid not in prices:
                c = generation_cost(gid, tries=1)
                if c is not None:
                    prices[gid] = c
            r['cost'] = prices.get(gid)
    if len(prices) > known:
        json.dump(prices, open(kept, 'w'))
    return rows

def spent():
    return sum(float(r.get('cost') or 0) for r in cost_rows())

def check_budget(estimate=0.0):
    cap = float(job_config().get('budget_usd', 15))
    s = spent()
    if s + estimate > cap:
        sys.exit('BUDGET STOP: this job has spent $%.2f of its $%.2f cap. Ask the owner before raising budget_usd in job.json.' % (s, cap))
    return s

def log_cost(model, purpose, cost, gen_id=None):
    os.makedirs(os.path.dirname(COSTS), exist_ok=True)
    with open(COSTS, 'a') as f:
        f.write(json.dumps({'t': time.strftime('%Y-%m-%d %H:%M:%S'), 'model': model, 'purpose': purpose,
                            'cost': cost, 'id': gen_id}) + '\n')

def post(path, body, timeout=600, raw=False):
    req = urllib.request.Request(API + path, data=json.dumps(body).encode(),
                                 headers={'Authorization': 'Bearer ' + api_key(), 'Content-Type': 'application/json',
                                          'X-Title': 'demo-builder'})
    try:
        r = urllib.request.urlopen(req, timeout=timeout)
    except urllib.error.HTTPError as e:
        msg = e.read().decode()[:800]
        if e.code == 402:
            sys.exit('OPENROUTER OUT OF CREDITS (402): the account balance is empty even if the key limit has room. '
                     'Add credits at https://openrouter.ai/settings/credits, then rerun. ' + msg)
        if e.code == 401:
            sys.exit('OPENROUTER KEY REJECTED (401): check OPENROUTER_API_KEY in the studio .env. ' + msg)
        sys.exit('ERR %s %s' % (e.code, msg))
    return r if raw else json.load(r)

def generation_cost(gen_id, tries=8):
    # Some endpoints (speech) return no usage; the generation record has the billed cost a few seconds later.
    for attempt in range(tries):
        try:
            req = urllib.request.Request(API + '/generation?id=' + gen_id, headers={'Authorization': 'Bearer ' + api_key()})
            return json.load(urllib.request.urlopen(req, timeout=30))['data'].get('total_cost')
        except Exception:
            if attempt + 1 < tries:
                time.sleep(3)
    return None

def run_ff(args, check=True):
    import subprocess
    return subprocess.run([FF, '-nostdin', '-hide_banner', '-loglevel', 'error', '-y'] + args, check=check)
