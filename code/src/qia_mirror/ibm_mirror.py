#!/usr/bin/env python3
"""ibm_mirror.py: mirrors the calibration IBM publishes for every processor we can see. Runs on the HST tick bus, never on a timer.
Per run, per processor: read the published properties (no QPU seconds used), save the full record whenever IBM's stamp or values change,
append one row per read to polls.jsonl (COMMITTED / NOTHING_RETURNED), and rewrite summary.json for the QIA page. Keys are read from the
key files and passed straight to the service, never printed or stored."""
import os, sys, json, gzip, hashlib, time, statistics as S, datetime as D
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.expanduser('~/forge')
sys.path.insert(0, os.path.join(ROOT, 'qvenv', 'lib'))
def svc():
    from qiskit_ibm_runtime import QiskitRuntimeService
    last = 'no key'
    for kf in ('.ibm_quantum_key', '.ibm_quantum_key_2', '.ibm_quantum_key_3'):
        try: return QiskitRuntimeService(channel='ibm_quantum_platform', token=open(os.path.join(ROOT, kf)).read().strip())
        except Exception as e: last = type(e).__name__
    raise RuntimeError(last)
def med(x): x = [v for v in x if v is not None]; return round(S.median(x), 6) if x else None
def stats(p):
    q = p.get('qubits', []); T1 = []; T2 = []; RO = []
    for qq in q:
        d = {x['name']: x['value'] for x in qq}; T1.append(d.get('T1')); T2.append(d.get('T2')); RO.append(d.get('readout_error'))
    g2 = []
    for g in p.get('gates', []):
        if len(g.get('qubits', [])) == 2:
            for x in g.get('parameters', []):
                if x['name'] == 'gate_error': g2.append(x['value'])
    return dict(n_qubits=len(q), t1_us=med(T1), t2_us=med(T2), readout_error=med(RO), two_qubit_error=med(g2))
def kept_rows(ch, n):
    """Rows of changes.jsonl whose record file still exists, in time order, and how many were overwritten. A row without a 'file' key was saved under the
    stamp alone: a later row of the same backend and stamp replaced its file. A row with a 'file' key has its own file."""
    rows = [c for c in ch if c['backend'] == n]; kept = []; lost = 0
    for i, c in enumerate(rows):
        if 'file' not in c and any('file' not in d and d['stamp'] == c['stamp'] for d in rows[i + 1:]): lost += 1
        else: kept.append(c)
    return kept, lost
# 8 Dec 2026 (Shipper, the owner "fix it" via the Executive Seat): our IBM account has been suspended since about 2 Dec, so svc() fails and this
# mirror stopped, and with it publish_qia_ibm.py, audit.py and stability.py (/qia/ibm.json, audit.json, stability.json frozen from 2 Dec).
# IBM's PUBLIC no-account properties endpoint is read every 12 min by the open-data poller (qubit_map/open_data/tools/ibm_public_poll.py, a desk
# rider, polite: one call per chip). This mirror now takes each NAMED chip's newest public record from that poller's folder (no extra calls to
# IBM) and falls back to the account only when no fresh public record exists and the token works. ibm_aachen is not served by the public
# endpoint (404), so it is read only through the account and stays NOTHING_RETURNED while the account is down: shown as not read, never as live.
PUBLIC_DIR = os.path.join(ROOT, 'qubit_map', 'open_data', 'ibm_public_props')
PUBLIC_CHIPS = ['ibm_boston', 'ibm_chicago', 'ibm_fez', 'ibm_kingston', 'ibm_marrakesh', 'ibm_phoenix', 'ibm_pittsburgh']   # named; never a wildcard
ACCOUNT_ONLY = ['ibm_aachen']
PUBLIC_MAX_AGE_S = 40 * 60
def public_props(n):
    """(properties dict, fetch epoch) for chip n from the open-data poller: its newest LIVE row in MANIFEST.csv (fetched_utc = when IBM was
    asked; file = the record that answer was, named by IBM's own stamp). Only if that fetch is within PUBLIC_MAX_AGE_S; else (None, None)."""
    import csv as _csv, collections as _co
    if n not in PUBLIC_CHIPS: return None, None
    mf = os.path.join(PUBLIC_DIR, 'MANIFEST.csv')
    if not os.path.exists(mf): return None, None
    with open(mf) as fh:
        head = fh.readline(); tail = _co.deque(fh, maxlen=4000)
    row = None
    for r in _csv.DictReader([head] + list(tail)):
        if r.get('chip') == n and r.get('mode') == 'live' and r.get('state') in ('new', 'duplicate') and r.get('file'): row = r
    if not row: return None, None
    ts = D.datetime.strptime(row['fetched_utc'], '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=D.timezone.utc).timestamp()
    if time.time() - ts > PUBLIC_MAX_AGE_S: return None, None
    f = os.path.join(PUBLIC_DIR, row['file'])
    if not os.path.exists(f): return None, None
    p = json.load(open(f))
    return (p if isinstance(p, dict) and p.get('qubits') and p.get('last_update_date') else None), ts


def main():
    state_f = os.path.join(HERE, 'state.json'); state = json.load(open(state_f)) if os.path.exists(state_f) else {}
    now = time.time(); polls = open(os.path.join(HERE, 'polls.jsonl'), 'a'); changes = open(os.path.join(HERE, 'changes.jsonl'), 'a')
    names = sorted(set(PUBLIC_CHIPS + ACCOUNT_ONLY)); _svc = [None, None]   # [service, error]: the account is tried at most once per run, only when needed
    def account():
        if _svc[0] is None and _svc[1] is None:
            try: _svc[0] = svc()
            except Exception as e: _svc[1] = type(e).__name__
        return _svc[0]
    for n in names:
        p, src = None, None
        pp, pts = public_props(n)
        if pp is not None: p, src = pp, 'ibm_public (fetched %s)' % D.datetime.utcfromtimestamp(pts).strftime('%Y-%m-%dT%H:%M:%SZ')
        else:
            sv = account()
            if sv is not None:
                try: p, src = sv.backend(n).properties(refresh=True).to_dict(), 'account'
                except Exception as e: polls.write(json.dumps(dict(at=now, backend=n, status='NOTHING_RETURNED', why=type(e).__name__, source='account')) + '\n'); continue
        if p is None:
            polls.write(json.dumps(dict(at=now, backend=n, status='NOTHING_RETURNED', why=('not served by the public endpoint; account: %s' % _svc[1]) if n not in PUBLIC_CHIPS else ('no public record within %d min; account: %s' % (PUBLIC_MAX_AGE_S // 60, _svc[1])), source='none')) + '\n'); continue
        stamp = str(p.get('last_update_date')); body = json.dumps({k: p[k] for k in ('qubits', 'gates') if k in p}, sort_keys=True, default=str)
        h = hashlib.sha256((stamp + body).encode()).hexdigest()[:16]; vh = hashlib.sha256(body.encode()).hexdigest()[:16]; st = state.get(n, {}); changed = st.get('hash') != h; vchanged = st.get('vh') != vh
        polls.write(json.dumps(dict(at=now, backend=n, status='COMMITTED', stamp=stamp, hash=h, changed=changed, source=src)) + '\n')
        if changed:
            sd = os.path.join(HERE, 'records', n); os.makedirs(sd, exist_ok=True)
            base = stamp.replace(':', '-').replace('+', 'p').replace(' ', 'T'); fn = os.path.join(sd, base + '.json.gz')
            # 30 Oct 2026 (site pass B-9): a record is never replaced. Until 30 Oct the file was named by the stamp alone, so when IBM changed values under an
            # unchanged stamp the earlier version was overwritten. A second version of one stamp now goes to its own file, named by the stamp, '~', the read
            # time and the first eight characters of its hash, so sorted file names stay in time order.
            if os.path.exists(fn): fn = os.path.join(sd, f'{base}~{int(now)}_{h[:8]}.json.gz')
            # 24 Dec 2026: written under a name no reader globs, then moved into place. A reader taking the newest record got an empty one mid-write (LL64's rerun, 19:09).
            part = os.path.join(sd, '.%s.%d.part' % (os.path.basename(fn), os.getpid()))
            with gzip.open(part, 'wt') as f: f.write(json.dumps(p, default=str))
            os.replace(part, fn)
            s = stats(p); changes.write(json.dumps(dict(at=now, backend=n, stamp=stamp, hash=h, values_changed=vchanged, file=os.path.basename(fn), **s)) + '\n'); st = dict(hash=h, vh=vh, stamp=stamp, **s)
        st['last_read'] = now; st['source'] = src; state[n] = st
    json.dump(state, open(state_f, 'w'), indent=1); polls.close(); changes.close()
    wk = now - 7 * 86400; ch = [json.loads(l) for l in open(os.path.join(HERE, 'changes.jsonl'))]; pl = [json.loads(l) for l in open(os.path.join(HERE, 'polls.jsonl'))]
    out = []
    for n in sorted(state):
        s = state[n]; kept, lost = kept_rows(ch, n)
        # 30 Oct 2026 (site pass B-9): records_saved counts files on disk. A restamp is a saved record after the first, so restamps = records saved minus one.
        # versions_replaced counts versions saved before 30 Oct that a later version of the same stamp overwrote (their files are gone).
        out.append(dict(backend=n, stamp=s['stamp'], n_qubits=s['n_qubits'], t1_us=s['t1_us'], t2_us=s['t2_us'], readout_error=s['readout_error'], two_qubit_error=s['two_qubit_error'],
            records_saved=len(kept), versions_replaced=lost, restamps_7d=sum(1 for c in kept[1:] if c['at'] >= wk), value_changes_7d=sum(1 for c in kept[1:] if c['at'] >= wk and c.get('values_changed')), reads=sum(1 for q in pl if q.get('backend') == n and q['status'] == 'COMMITTED'),
            missed=sum(1 for q in pl if q.get('backend') == n and q['status'] != 'COMMITTED'), last_read=D.datetime.utcfromtimestamp(s['last_read']).strftime('%d %b %H:%M'), since=D.datetime.utcfromtimestamp(min(c['at'] for c in ch if c['backend'] == n)).strftime('%d %b %Y')))
    json.dump(dict(updated=D.datetime.utcfromtimestamp(now).strftime('%d %b %H:%M'), backends=out), open(os.path.join(HERE, 'summary.json'), 'w'), indent=1)
    try:
        import subprocess; subprocess.run([sys.executable, os.path.join(HERE, 'publish_qia_ibm.py')], timeout=120)
    except Exception as e: print('publish step failed', type(e).__name__)
    try: subprocess.run([sys.executable, '-I', os.path.join(HERE, 'audit.py')], timeout=240)   # 29 Oct: published-calibration audit after every pull (AUDIT_PLAN.md)
    except Exception as e: print('audit step failed', type(e).__name__)
    _sm = os.path.join(HERE, '.stability_last')   # 22 Nov efficiency: hourly, not every mirror pass (100% CPU, 2.5 GB each run, every 11 min)
    _due = not os.path.exists(_sm) or time.time() - os.path.getmtime(_sm) >= 3600
    try:
        if _due: subprocess.run([sys.executable, '-I', os.path.join(HERE, 'stability.py')], timeout=900); (open(_sm, 'w').write(str(time.time())) if os.environ.get('HEUREMEN_PUBLISH') == '1' else None)   # 8 Dec 2026: only a publishing run spends the hourly slot (a hand run at 11:09 UTC used it without publishing and held /qia/stability.json for an hour)   # 29 Oct: stability index (STABILITY_PLAN.md)
    except Exception as e: print('stability step failed', type(e).__name__)   # 22 Nov 2026: 240 s killed it 6 times today (stale /qia/stability.json); 900 s
    print('mirror:', len(names), 'processors,', sum(1 for n in names if state.get(n, {}).get('last_read') == now), 'read')
    if not any(state.get(n, {}).get('last_read') == now for n in names): sys.exit(2)   # 8 Dec 2026: nothing read = a failed run (rings after two in a row), never a quiet success
if __name__ == '__main__': main()
