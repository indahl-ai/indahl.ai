#!/usr/bin/env python3
"""checks_loader.py (17 Dec 2026): the ONE way to count or sum our whole-chip checks (qia_cal/data/res_*.json).
Cause it guards: 24 jobs from 30 Oct have two result files, res_<job>.json and its Note 3 correction res_<job>n3.json (field corrects_results).
Anything that globbed res_*.json counted those jobs twice (F157 printed "2,909 checks" for 2,885 distinct jobs, 17 Dec). Two failed known-good runs
were also in the file count but not in the printed readings (the 312 gap: 2 x 156).
Rules: one check per job_id, the correction REPLACES the base file, known_good must be 'passed' to count (failed ones are listed apart).
A reader that keeps its own loop wraps its file list in one_per_job(); qia_cal/test_one_per_job.py fails on one that does not (22 Dec).
  python3 checks_loader.py            print the counts and the all-weeks / last-week shares
  python3 checks_loader.py --selftest plant duplicates in a temp folder and prove they collapse, then verify the live folder (exit 1 on failure)
  python3 checks_loader.py --consumers list code that still globs res_*.json without this loader (report only)
Standard library only. Import: from checks_loader import load_checks, summary"""
import json, os, sys, glob, re, tempfile, shutil
H = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(H, 'data')
def one_per_job(paths):
    """A reader's own list of res_*.json paths -> the same list, same order, one file per job id: the Note 3 correction replaces the job's
    first reading. Any other repeat of a job id stops the run. Every reader that lists the result files passes the list through here
    (qia_cal/test_one_per_job.py fails on one that does not)."""
    keep = {}                                   # job id -> (path, is the correction)
    for p in paths:
        with open(p) as f: d = json.load(f)
        jid, corr = d['job_id'], bool(d.get('corrects_results')) or os.path.basename(p)[:-5].endswith('n3')
        if jid in keep and corr == keep[jid][1]: raise SystemExit('two %s files for job %s: %s and %s' % ('corrected' if corr else 'base', jid, keep[jid][0], p))
        if jid not in keep or corr: keep[jid] = (p, corr)
    kept = {p for p, _ in keep.values()}
    return [p for p in paths if p in kept]
def load_checks(data=DATA, passed_only=True):
    """-> (checks, failed): checks = one dict per job_id (the n3 correction in place of its base file, key 'file'), failed = known-good failures."""
    allc = []
    for f in one_per_job(sorted(glob.glob(os.path.join(data, 'res_*.json')))):
        with open(f) as fh: d = json.load(fh)
        d['file'] = os.path.basename(f); allc.append(d)
    failed = [d for d in allc if d.get('known_good') != 'passed']
    ok = [d for d in allc if d.get('known_good') == 'passed'] if passed_only else allc
    assert len({d['job_id'] for d in ok}) == len(ok), 'duplicate job_id survived'
    return ok, failed
def summary(checks, since=None):
    c = dict(checks=0, n=0, off=0, worse=0, better=0)
    for d in checks:
        if since and d['window_utc'][0][:10] < since: continue
        c['checks'] += 1
        for q in d['qubits']:
            ro = (q.get('p10_outcome'), q.get('p01_outcome')); t = q.get('t1_outcome')
            w = 'BELOW' in ro or t == 'ABOVE'; b = 'ABOVE' in ro or t == 'BELOW'
            c['n'] += 1; c['worse'] += w; c['better'] += b; c['off'] += (w or b)
    return c
def pct(c, k): return 100.0 * c[k] / c['n'] if c['n'] else float('nan')
def _selftest():
    ok_all = True
    def chk(name, cond):
        nonlocal ok_all; print(('PASS ' if cond else 'FAIL ') + name); ok_all &= bool(cond)
    t = tempfile.mkdtemp(prefix='cl_selftest_')
    try:
        q = [dict(qubit=0, p10_outcome='BELOW', p01_outcome='CONSISTENT', t1_outcome='CONSISTENT')]
        def w(name, jid, kg='passed', corr=False, out='BELOW'):
            d = dict(job_id=jid, processor='ibm_fez', window_utc=['2026-11-30T00:00:00Z', 'x'], known_good=kg, qubits=[dict(q[0], p10_outcome=out)])
            if corr: d['corrects_results'] = '/qia/cal/%s.json' % jid
            json.dump(d, open(os.path.join(t, name), 'w'))
        w('res_a.json', 'a'); w('res_an3.json', 'a', corr=True, out='CONSISTENT'); w('res_b.json', 'b'); w('res_c.json', 'c', kg='failed')
        ok, failed = load_checks(t)
        chk('base + correction of one job count once', len(ok) == 2)
        chk('the correction replaces the base file', [d['file'] for d in ok if d['job_id'] == 'a'] == ['res_an3.json'])
        chk('failed known-good listed apart, not counted', len(failed) == 1 and failed[0]['job_id'] == 'c')
        chk('summary counts one reading per kept check', summary(ok)['n'] == 2 and summary(ok)['worse'] == 1)
        w('res_b2.json', 'b')   # a second base file for the same job must stop the run
        try: load_checks(t); chk('two base files for one job are refused', False)
        except SystemExit: chk('two base files for one job are refused', True)
    finally: shutil.rmtree(t)
    ok, failed = load_checks()
    files = len(glob.glob(os.path.join(DATA, 'res_*.json')))
    chk('live: distinct job ids = checks kept + failed', len({d['job_id'] for d in ok}) + len(failed) == len({json.load(open(f))['job_id'] for f in glob.glob(os.path.join(DATA, 'res_*.json'))}))
    chk('live: file count minus corrected base files = distinct jobs', files - sum(1 for d in ok + failed if d.get('corrects_results')) == len(ok) + len(failed))
    wk = summary(ok, since='2026-11-25')
    chk('live: last week reproduces F157 (166,212 readings, off 29.4%)', wk['n'] == 166212 and round(pct(wk, 'off'), 1) == 29.4)
    return ok_all
def _consumers():
    B = os.path.dirname(H); hits = []
    for root, ds, fs in os.walk(B):
        ds[:] = [d for d in ds if d not in ('node_modules', '.git', 'venv', 'qvenv', '__pycache__', 'hf_stage', 'sink_sorted', 'archive_private', 'public_mirror', '_site_backups', 'worktrees', 'site-packages')]
        for f in fs:
            if f.endswith('.py') and 'bak' not in f and f != 'checks_loader.py':
                p = os.path.join(root, f)
                try: s = open(p, errors='ignore').read()
                except Exception: continue
                if re.search(r"res_\*\.json|res_%s\.json|'res_'|\"res_\"", s) and 'qia_cal' in s and 'checks_loader' not in s: hits.append(os.path.relpath(p, B))
    return sorted(hits)
if __name__ == '__main__':
    if '--selftest' in sys.argv: sys.exit(0 if _selftest() else 1)
    if '--consumers' in sys.argv:
        for h in _consumers(): print(h)
        sys.exit(0)
    ok, failed = load_checks(); a = summary(ok); wk = summary(ok, since='2026-11-25')
    print('checks (distinct job ids, known-good passed, correction in place of base): %d | known-good failed, not counted: %d' % (len(ok), len(failed)))
    print('ALL     readings %d  off %.2f%%  worse %.2f%%  better %.2f%%' % (a['n'], pct(a, 'off'), pct(a, 'worse'), pct(a, 'better')))
    print('25 Nov+ readings %d  off %.2f%%  worse %.2f%%  better %.2f%%' % (wk['n'], pct(wk, 'off'), pct(wk, 'worse'), pct(wk, 'better')))
