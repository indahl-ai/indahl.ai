#!/usr/bin/env python3
"""hosted_sandbox.py: a QIA-hosted demonstration sandbox for a prospect (24 Nov 2026, owner: "build the hosted sandbox").

  python3 ledger/hosted_sandbox.py grant "<who, for the record>" [--hours 24] [--clip | --link] [--family heron_r2|nighthawk_r2] [--backend ibm_x] [--for "Org"]
  python3 ledger/hosted_sandbox.py revoke <pod id | name | all> ["why"]   (end one now: test done, client done)
      Starts a CPU pod on the house RunPod account from the private template (JupyterLab on port 8888, same setup as the public
      template), with a fresh random password. Waits until the notebook answers, then prints the link, the password and a reply draft
      (--clip puts the draft on the clipboard; it is never sent from here). Refuses past CAP live sandboxes.
  python3 ledger/hosted_sandbox.py list         live hosted sandboxes, age, expiry
  python3 ledger/hosted_sandbox.py sweep        terminates every hosted sandbox past its expiry, and at a week old any with no activity (a desk_bus rider runs this)

Record: ledger/gates/hosted_sandboxes.jsonl (who, pod id, created, expiry, terminated). The password is never written to the record.
Cost: the cpu3c-2-4 pod is $0.06 an hour, so a 24 h sandbox is about $1.44. The RunPod key is read from the keychain, never printed."""
import json, os, secrets, subprocess, sys, time, urllib.request

TEMPLATE = 'xkgdhxfb9o'          # private template "QIA hosted sandbox": public template's setup + ports 8888/http,22/tcp
INSTANCE = 'cpu3c-2-4'
CAP = 10**6                      # 28 Nov 2026 (owner): no cap; pods are the pipeline to cash. Was 25.
REC = os.path.expanduser('~/forge/ledger/gates/hosted_sandboxes.jsonl')
PREFIX = 'qia-hosted-'
NB = 'lab/tree/demo/QIA_demonstrations.ipynb'


def gql(q, v=None):
    k = subprocess.run(['security', 'find-generic-password', '-s', 'runpod-api-key', '-w'], capture_output=True, text=True).stdout.strip()
    r = urllib.request.Request('https://api.runpod.io/graphql?api_key=' + k, data=json.dumps({'query': q, 'variables': v or {}}).encode(),
                               headers={'Content-Type': 'application/json', 'User-Agent': 'curl/8.7.1'})
    out = json.load(urllib.request.urlopen(r, timeout=60))
    if out.get('errors'): raise SystemExit('RunPod: %s' % out['errors'][0].get('message'))
    return out['data']


def pods():
    return [p for p in gql('query { myself { pods { id name desiredStatus costPerHr } } }')['myself']['pods'] if p['name'].startswith(PREFIX)]


def records():
    if not os.path.exists(REC): return []
    return [json.loads(l) for l in open(REC) if l.strip()]


def write(rec):
    os.makedirs(os.path.dirname(REC), exist_ok=True)
    with open(REC, 'a') as f: f.write(json.dumps(rec) + '\n')


def grant(who, hours, clip, family=None, backend=None, prepared_for=None):
    live = pods()
    if len(live) >= CAP: sys.exit('REFUSED: %d hosted sandboxes are live (cap %d). Run list, or sweep.' % (len(live), CAP))
    pw = secrets.token_urlsafe(12)
    name = PREFIX + time.strftime('%m%d-%H%M%S')
    env = [{'key': 'JUPYTER_PASSWORD', 'value': pw}]   # 27 Nov: a bespoke pod presets the notebook's owner cells (demo-sandbox v1.4+)
    for k, v in (('QIA_FAMILY', family), ('QIA_MY_BACKEND', backend), ('QIA_PREPARED_FOR', prepared_for)):
        if v: env.append({'key': k, 'value': v})
    d = gql('mutation($i: deployCpuPodInput!) { deployCpuPod(input: $i) { id costPerHr } }',
            {'i': dict(name=name, instanceId=INSTANCE, cloudType='SECURE', templateId=TEMPLATE, containerDiskInGb=10, startJupyter=True,
                       env=env)})['deployCpuPod']
    if not d: sys.exit('RunPod returned no pod (no CPU capacity?). Try again in a minute.')
    pid, t0 = d['id'], time.time()
    write(dict(event='created', who=who, pod=pid, name=name, created=int(t0), expires=int(t0 + hours * 3600), cost_per_hr=d.get('costPerHr'), family=family, backend=backend))
    url = 'https://%s-8888.proxy.runpod.net/' % pid
    ok = False
    for i in range(60):                                   # up to 10 minutes: pod start, setup (about a minute), JupyterLab
        time.sleep(10)
        try:
            r = urllib.request.urlopen(urllib.request.Request(url + 'api/status', headers={'User-Agent': 'curl/8.7.1'}), timeout=15)
            if r.status in (200, 403): ok = True
        except urllib.error.HTTPError as e:
            if e.code in (401, 403): ok = True
        except Exception: pass
        if ok: break
    if not ok:
        print('JupyterLab did not answer within 10 minutes; terminating pod %s' % pid)
        gql('mutation { podTerminate(input:{podId:"%s"}) }' % pid); write(dict(event='terminated', pod=pid, at=int(time.time()), why='never answered'))
        sys.exit(1)
    link = url + NB + '?token=' + pw                   # the link carries the password, so one click opens the notebook
    exp = time.strftime('%d %b %Y %H:%M %Z', time.localtime(t0 + hours * 3600))
    draft = ('A sandbox is ready for the Quantum Idle Audit demonstrations.\n\n'
             'Link (opens the notebook directly): %s\nIf asked for a password or token: %s\n\n'
             'It opens a notebook with a finance replay already printed. Select Run > Run All Cells to recompute it, or change DEMO to '
             'chemistry, optimization, simulation, error_correction or ai_kernels. A live run on your own IBM Quantum account is optional and '
             'is switched on in its own cell. No account is needed for the sandbox itself.\n\n'
             'The sandbox is a private container that is deleted on %s, with everything in it. Nothing is sent to Heuremen.\n' % (link, pw, exp))
    print('READY in %.0f s: pod %s, expires %s, presets: %s\n' % (time.time() - t0, pid, exp, ', '.join('%s=%s' % (e['key'], e['value']) for e in env if e['key'] != 'JUPYTER_PASSWORD') or 'none'))
    print(draft)
    if clip == 'link':                                   # 25 Nov: the bare link, for an internal test (draft clipboard got overwritten once)
        subprocess.run(['pbcopy'], input=link, text=True)                # 25 Nov: the clipboard came back empty twice, so also a file and the browser
        f = os.path.expanduser('~/Downloads/qia_sandbox_link.txt'); open(f, 'w').write(link + '\n'); os.chmod(f, 0o600)
        subprocess.run(['open', link]); print('(link on the clipboard, in ~/Downloads/qia_sandbox_link.txt, and opened in the browser)')
    elif clip:
        subprocess.run(['pbcopy'], input=draft, text=True); print('(reply draft on the clipboard)')


REVIEW_DAYS = 7                  # 29 Nov 2026 (owner): every pod stays up a week; at a week, any with no sign-in or activity comes down
BASE = os.path.expanduser('~/forge/ledger/gates/hosted_activity_baseline.json')
SCAN_GRACE = 1800                # a mail scanner opens the notebook once, minutes after the send; a person comes back or keeps working


def activity(pid):
    """JupyterLab's own last_activity for one pod (api/status does not bump it), or None when the notebook has never been opened."""
    env = gql('query { pod(input:{podId:"%s"}) { env } }' % pid)['pod']['env'] or []
    env = dict(e.split('=', 1) for e in env) if env and isinstance(env[0], str) else {e['key']: e['value'] for e in env}
    req = urllib.request.Request('https://%s-8888.proxy.runpod.net/api/status' % pid,
                                 headers={'Authorization': 'token ' + env.get('JUPYTER_PASSWORD', ''), 'User-Agent': 'curl/8.7.1'})
    st = json.load(urllib.request.urlopen(req, timeout=20))
    return st.get('last_activity') if st.get('kernels') or st.get('connections') or st.get('last_activity') else None


def real_activity(pid, r):
    """True when someone used the pod. Scanner opens (all 28 Nov sends) are in the baseline snapshot taken 29 Nov; activity after the
    baseline counts. A pod with no baseline counts activity more than SCAN_GRACE after its first observed open (kept in the baseline)."""
    import datetime
    try: last = activity(pid)
    except Exception: return True                        # cannot read the notebook: keep the pod, never take one down blind
    if not last: return False
    t = datetime.datetime.fromisoformat(last.replace('Z', '+00:00')).timestamp()
    base = json.load(open(BASE)) if os.path.exists(BASE) else {}
    b = base.get(pid)
    if b is None:                                        # first sight of an open: remember it, a person shows up later than that
        base[pid] = {'first_open': t, 'grace': SCAN_GRACE}; json.dump(base, open(BASE, 'w'), indent=1); return False
    if isinstance(b, dict): return t > b['first_open'] + b.get('grace', SCAN_GRACE)
    return t > b + 1


FU = os.path.expanduser('~/forge/qia_leads/followups.jsonl')
FU_MAP = os.path.expanduser('~/forge/ledger/gates/hosted_pod_followup_org.json')


def followup_mark(pid, what):
    """29 Nov 2026 (owner): the pitch follow-up is the pod-removal notice. On removal the org's waiting row is due today with
    followup=pod_removed (template qia_leads/POD_REMOVED_FOLLOWUP.txt); a pod kept for activity turns the row back to a plain follow-up.
    Nothing is sent from here: alerts_check rings, the operator checks the inbox for a reply and puts the draft on his clipboard."""
    import datetime
    try:
        org = json.load(open(FU_MAP)).get(pid)
        if not org: return
        rows = [json.loads(l) for l in open(FU) if l.strip()]
        for x in rows:
            if x.get('org') == org and x.get('status') == 'waiting':
                if what == 'removed': x['due'] = datetime.date.today().isoformat(); x['pod_removed'] = x['due']
                else: x['followup'] = 'plain'; x['pod_kept'] = datetime.date.today().isoformat()
        open(FU, 'w').write(''.join(json.dumps(x, ensure_ascii=False) + '\n' for x in rows))
    except Exception as e: print('followup_mark failed for %s: %s' % (pid, type(e).__name__))


def sweep(quiet=False):
    rec = {r['pod']: r for r in records() if r.get('event') == 'created'}
    kept = {r['pod'] for r in records() if r.get('event') == 'kept'}
    now = time.time(); n = k = 0
    for p in pods():
        r = rec.get(p['id'])
        exp = r['expires'] if r else 0                    # a hosted pod with no record is past its expiry by definition
        if now > exp:
            gql('mutation { podTerminate(input:{podId:"%s"}) }' % p['id']); n += 1
            write(dict(event='terminated', pod=p['id'], at=int(now), why='expired' if r else 'no record'))
        elif p['id'] not in kept and now > r['created'] + REVIEW_DAYS * 86400:
            if real_activity(p['id'], r):
                write(dict(event='kept', pod=p['id'], at=int(now), why='activity in the first week')); k += 1
                followup_mark(p['id'], 'kept')
            else:
                gql('mutation { podTerminate(input:{podId:"%s"}) }' % p['id']); n += 1
                write(dict(event='terminated', pod=p['id'], at=int(now), why='no activity in the first week'))
                followup_mark(p['id'], 'removed')
    if n or k or not quiet: print('sweep: %d hosted sandbox(es) terminated, %d kept for activity' % (n, k))


def revoke(which, why):
    """25 Nov 2026: end a sandbox the moment its test or client is done (the owner); before this only expiry ended one."""
    n = 0
    for p in pods():
        if which in ('all', p['id'], p['name']):
            gql('mutation { podTerminate(input:{podId:"%s"}) }' % p['id']); n += 1
            write(dict(event='terminated', pod=p['id'], at=int(time.time()), why=why)); print('revoked %s %s' % (p['id'], p['name']))
    if not n: print('revoke: no live hosted sandbox matches %r' % which)


def lst():
    rec = {r['pod']: r for r in records() if r.get('event') == 'created'}
    live = pods()
    if not live: print('no hosted sandboxes live'); return
    for p in live:
        r = rec.get(p['id'], {})
        print('%s %s %s  for %s  age %.1f h  expires in %.1f h' % (p['id'], p['name'], p['desiredStatus'], r.get('who', '?'),
              (time.time() - r.get('created', time.time())) / 3600, (r.get('expires', 0) - time.time()) / 3600))


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] not in ('grant', 'list', 'sweep', 'revoke'): sys.exit(__doc__)
    if a[0] == 'grant':
        if len(a) < 2: sys.exit('grant needs "<who>"')
        hours = float(a[a.index('--hours') + 1]) if '--hours' in a else 24.0
        opt = lambda f: a[a.index(f) + 1] if f in a else None
        grant(a[1], hours, 'link' if '--link' in a else '--clip' in a, family=opt('--family'), backend=opt('--backend'), prepared_for=opt('--for'))
    elif a[0] == 'sweep': sweep('--quiet' in a)
    elif a[0] == 'revoke':
        if len(a) < 2: sys.exit('revoke needs <pod id | pod name | all> [why]')
        revoke(a[1], a[2] if len(a) > 2 else 'revoked by hand')
    else: lst()
