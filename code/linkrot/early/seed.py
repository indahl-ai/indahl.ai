#!/usr/bin/env python3
"""seed.py: the draw seed for the LINKROT broader samples (PLAN.md Addendum 3). The seed is the randomness of the first round of the
drand default chain published after the commit that added Addendum 3 to PLAN.md. Anyone can recompute the round from the commit time
and fetch it from any drand relay. Writes data/early/seed.json once and never overwrites it."""
import os, sys, json, math, subprocess, urllib.request
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(H); OUT = os.path.join(ROOT, 'data', 'early', 'seed.json')
UA = 'HeuremenLLC-linkrot/1.0 (https://indahl.ai)'
def get(u): return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA}), timeout=30).read())
if os.path.exists(OUT): print('seed already fixed:', json.load(open(OUT))['round']); sys.exit(0)
c = subprocess.run(['git', 'log', '-1', '--format=%H %ct', '--grep=addendum 3', '--', 'PLAN.md'], cwd=ROOT, capture_output=True, text=True).stdout.split()
if len(c) != 2: sys.exit('no Addendum 3 commit found')
commit, t = c[0], int(c[1])
info = get('https://api.drand.sh/info'); g, per = info['genesis_time'], info['period']
rnd = math.ceil((t - g) / per) + 1
r = get('https://api.drand.sh/public/%d' % rnd)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump(dict(commit=commit, commit_time=t, chain=info['hash'], genesis=g, period=per, round=rnd, round_time=g + (rnd - 1) * per, randomness=r['randomness'], signature=r['signature']), open(OUT, 'w'), indent=1)
print('seed round', rnd, 'at', g + (rnd - 1) * per, 'after commit time', t)
