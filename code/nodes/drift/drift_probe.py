#!/usr/bin/env python3
"""drift_probe.py: DRIFT SEAT per drift/PLAN.md. Runs on a GitHub runner. Stdlib only."""
import json, re, hashlib, time, datetime as D, urllib.request, urllib.error, os, sys, subprocess
UA = {'User-Agent': 'heuremen-drift-seat/0.1 (+https://github.com/indahl-ai/nodes)'}
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); T = json.load(open(os.path.join(HERE, 'targets.json')))
SITE = 'https://indahl.ai/'; REPO = 'https://github.com/indahl-ai/indahl.ai'; RAW = 'https://raw.githubusercontent.com/indahl-ai/indahl.ai/main/'
# 21 Nov 2026 (Addendum 5): the repository side is read at the commit main points to now (git ls-remote), never through raw's cached main/ path,
# which serves the copy from before a push for up to 5 minutes. A page that does not match is read again until main has caught up with the
# release that wrote it (SETTLE_ROUNDS x SETTLE_S), because a release writes the site minutes before the repository. The comparison is unchanged.
SETTLE_ROUNDS, SETTLE_S = 8, 90
def head():
    try: return subprocess.run(['git', 'ls-remote', REPO, 'refs/heads/main'], capture_output=True, text=True, timeout=60).stdout.split()[0]
    except Exception: return 'main'
def raw_at(rev): return 'https://raw.githubusercontent.com/indahl-ai/indahl.ai/%s/' % rev
def get(u, n=3):
    for i in range(n):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read()
        except urllib.error.HTTPError as e:
            if e.code in (404, 410): return None
            time.sleep(2 * (i + 1))
        except Exception: time.sleep(2 * (i + 1))
    return None
sha = lambda b: hashlib.sha256(b).hexdigest()
def stamp(d, now, path=None):
    # 30 Oct 2026 (site pass H-17, I-9): a feed whose top-level stamp is a one-time read names the stamp the live keeper writes (targets.json "stamps", e.g. "live.updated")
    if path:
        s = d
        for k in path.split('.'): s = s.get(k) if isinstance(s, dict) else None
    else: s = d.get('updated') or d.get('read')
    if not isinstance(s, str): return None
    m = re.match(r'(\d{4})-(\d{2})-(\d{2})[ T](\d{2}):(\d{2})', s)
    if m: return D.datetime(*map(int, m.groups()), tzinfo=D.timezone.utc)
    m = re.match(r'(\d{1,2}) ([A-Za-z]{3}) (\d{2}):(\d{2})', s)
    if m:
        mo = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'].index(m.group(2).lower()) + 1
        t = D.datetime(now.year, mo, int(m.group(1)), int(m.group(3)), int(m.group(4)), tzinfo=D.timezone.utc)
        return t if t <= now + D.timedelta(hours=1) else t.replace(year=now.year - 1)
now = D.datetime.now(D.timezone.utc)
# known-good
def compare(p, rev):
    a = get(SITE + p); b = get(raw_at(rev) + ((p or 'index') + '.html'))
    return 'UNREACHABLE' if a is None or b is None else ('MATCH' if sha(a) == sha(b) else 'DIFFER')
missing = get(SITE + 'this-page-does-not-exist-heuremen-seat'); rev = head()
front = compare('', rev); read = {p: compare(p, rev) for p in T['pages'] if p}
settle = 0
while settle < SETTLE_ROUNDS and (front != 'MATCH' or any(v != 'MATCH' for v in read.values())):
    time.sleep(SETTLE_S); settle += 1; rev = head()
    if front != 'MATCH': front = compare('', rev)
    for p in [p for p, v in read.items() if v != 'MATCH']: read[p] = compare(p, rev)
control = bool(front == 'MATCH' and missing is None)
row = dict(t=now.strftime('%Y-%m-%dT%H:%M:%SZ'), control='PASSED' if control else 'CONTROL_FAILED', repo_commit=rev, settle_rounds=settle)
if control:
    pages = {('/' if not p else p): ('MATCH' if not p else read[p]) for p in T['pages']}
    feeds = {}
    for f, lim in T['feeds']:
        b = get(SITE + f)
        try: d = json.loads(b) if b else None
        except Exception: d = None
        t = stamp(d, now, T.get('stamps', {}).get(f)) if isinstance(d, dict) else None
        if t is None: feeds[f] = dict(state='UNREACHABLE')
        else:
            age = round((now - t).total_seconds() / 3600, 2)
            _pz = T.get('_paused_with_our_runs_20261208', {})
            if f in _pz.get('feeds', []):   # 8 Dec 2026: paused with our own runs while /qia/cal.json says NOT MEASURED
                try: _cm = (json.loads(get(SITE + 'qia/cal.json') or '{}').get('measurement') or {})
                except Exception: _cm = {}
                if _cm.get('state') == 'NOT MEASURED':
                    feeds[f] = dict(age_h=age, limit_h=lim, state='PAUSED', note='paused with our runs since %s' % str(_cm.get('since') or '?')[:16].replace('T', ' ')); continue
            feeds[f] = dict(age_h=age, limit_h=lim, state=('STATIC' if f in T.get('_static_feeds_20261205', {}).get('feeds', []) else ('FRESH' if age <= lim else 'STALE')))   # 5 Dec 2026: feeds frozen at their last reading (no IBM account) read STATIC, not STALE; they stay in the list so the site build's cadence gate still finds them
    # 22 Nov 2026: the archive chain is no longer published (receipts and chains are internal), so the probe no longer reads it.
    row.update(pages=pages, feeds=feeds)
os.makedirs(os.path.join(ROOT, 'data', 'drift'), exist_ok=True)
with open(os.path.join(ROOT, 'data', 'drift', 'history.jsonl'), 'a') as f: f.write(json.dumps(row) + '\n')
json.dump(row, open(os.path.join(ROOT, 'data', 'drift', 'latest.json'), 'w'), indent=1)
print(row['control'], {k: v for k, v in row.items() if k in ('chain',)}, sum(1 for v in row.get('pages', {}).values() if v != 'MATCH'), 'pages not matching', sum(1 for v in row.get('feeds', {}).values() if v['state'] != 'FRESH'), 'feeds not fresh')
