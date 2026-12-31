#!/usr/bin/env python3
"""self_audit_gate.py: no paper of ours publishes without its own Standard self-audit (the owner, 9 Dec 2026, via the Executive Seat). Sibling of arxiv_hold.py; check(method, url, token) is called
first by every Zenodo caller.

A POST .../depositions/<id>/actions/publish is a PAPER publish when the deposition's concept is in PAPERS below, or the draft carries a .pdf
file and its concept is not in NOT_PAPERS. A paper publish is refused unless ~/forge/papers/<slug>/SELF_AUDIT.json exists, names this
concept (or, for a first version, this draft id), and passes validate():
  checklist        Standard CHECKLIST Part A and Part B answered for our own paper, reported as found (Seat ruling 9 Dec: complete,
                   not all-yes): every line answered, every no / cannot tell / N/A with its reason, and a not_tested list;
  parity           release-seed parity for every resampled reading: each family PASS with passed == checked > 0 and a script sha256;
  two_seed         outcomes at a second seed: a source file, its sha256, and the row count;
  printed_map      every printed reading mapped to a released line: a source, its sha256, and unmapped == 0;
  counting         like-for-like counting definitions: every count the paper prints, with its unit and rule;
  sources          every file cited above with its sha256, re-hashed here; a changed file refuses.
A new paper: make papers/<slug>/SELF_AUDIT.json with "zenodo_draft_id" before its first publish. (Downloader, 9 Dec 2026)"""
import hashlib, json, os, sys, urllib.request
PAPERS = {'23169755': 'idle', '23843467': 'kick'}
NOT_PAPERS = {'24164029': 'The Heuremen Standard (the ruler itself, technical note, its own 2.x process)'}
ROOT = os.path.expanduser('~/forge/papers')
ALLOW = os.path.expanduser('~/forge/ledger/ZENODO_ALLOW.json')
NEED = ('checklist', 'parity', 'two_seed', 'printed_map', 'counting', 'sources')

def _sha(p): return hashlib.sha256(open(os.path.expanduser(p), 'rb').read()).hexdigest()

def validate(a):
    bad = []
    for k in NEED:
        if not a.get(k) or (isinstance(a[k], dict) and a[k].get('status') == 'MISSING'): bad.append(f'{k}: MISSING')
    if bad: return bad
    c = a['checklist']
    # Seat ruling 9 Dec: complete, not all-yes. Our papers are reported as found under the Standard's own rule.
    for line in c.get('part_b', []):
        if line.get('answer') not in ('yes', 'no', 'N/A'): bad.append(f"checklist Part B {line.get('id')}: unanswered ({line.get('answer')})")
        if line.get('answer') in ('no', 'N/A') and not line.get('reason'): bad.append(f"checklist Part B {line.get('id')}: {line.get('answer')} without reason")
    if not c.get('part_a') or not c.get('part_b'): bad.append('checklist: Part A or Part B empty')
    for line in c.get('part_a', []):
        if line.get('answer') not in ('yes', 'no', 'cannot tell', 'N/A'): bad.append(f"checklist Part A {line.get('id')}: unanswered")
        if line.get('answer') in ('no', 'cannot tell', 'N/A') and not line.get('reason'): bad.append(f"checklist Part A {line.get('id')}: {line.get('answer')} without reason")
    if not isinstance(c.get('not_tested'), list): bad.append('checklist: not_tested list absent (an empty list is allowed; a missing one is not)')
    for fam, r in a['parity'].get('families', {}).items():
        # Seat ruling 9 Dec (kick-C): a FAIL is complete when recorded as found, with the ruling, the miss, the reason it cannot be exact,
        # that every printed line passes, and the next-version fix. The family's own rule is never loosened here.
        rf = r.get('ruling_as_found') or {}
        if r.get('status') == 'FAIL' and r.get('script_sha256') and r.get('checked') and rf.get('as_found') is True and rf.get('printed_all_pass') is True \
           and all(rf.get(k) for k in ('miss', 'reason_not_exact', 'ruling', 'next_version_fix')):
            continue
        if r.get('status') != 'PASS' or not r.get('checked') or r.get('passed') != r.get('checked') or not r.get('script_sha256'):
            bad.append(f'parity {fam}: {r.get("status")} {r.get("passed")}/{r.get("checked")}')
    if not a['parity'].get('families'): bad.append('parity: no families')
    if not a['two_seed'].get('rows'): bad.append('two_seed: no rows')
    pm = a['printed_map']; um = pm.get('unmapped', None)
    if um is None: bad.append('printed_map: unmapped count absent')
    elif um != 0:
        named = pm.get('unmapped_readings') or []
        if len(named) != um or any(not (x.get('reading') and x.get('reason')) for x in named):
            bad.append(f'printed_map: {um} unmapped, but not each named with its reason ({len(named)} named)')
    t = c.get('tallies') or {}
    if not (t.get('part_a') and t.get('part_b')): bad.append('checklist: tallies for Part A and Part B absent')
    if any(k in c for k in ('score', 'percent', 'conformance_score')) or c.get('declares_conformance'): bad.append('checklist: a single score or conformance claim is not allowed (tallies only)')
    if not a['counting'].get('definitions'): bad.append('counting: no definitions')
    for p, h in a['sources'].items():
        try:
            if _sha(p) != h: bad.append(f'source changed since the audit: {p}')
        except OSError: bad.append(f'source missing: {p}')
    return bad

def find(concept, draft_id):
    for slug in sorted(os.listdir(ROOT)) if os.path.isdir(ROOT) else []:
        f = os.path.join(ROOT, slug, 'SELF_AUDIT.json')
        if not os.path.isfile(f): continue
        a = json.load(open(f))
        if str(a.get('zenodo_concept')) == concept or int(a.get('zenodo_draft_id') or 0) == draft_id: return f, a
    return None, None

def check(method, url, token):
    import re
    m = re.search(r'/deposit/depositions/(\d+)/actions/publish\b', url or '')
    if not m or str(method).upper() != 'POST': return
    hold = os.path.expanduser('~/forge/ledger/ZENODO_HOLD.txt')      # 30 Dec 2026, the owner: nothing publishes while this file exists
    did = int(m.group(1)); api = url[:url.index('/deposit/depositions/')]; ok = None
    if os.path.exists(hold):      # 30 Dec 2026: the owner let one record through and left the hold on. ZENODO_ALLOW.json names the draft, its exact files and their words; anything else is refused
        ok = next((x for x in json.load(open(ALLOW)) if x.get('draft_id') == did and x.get('word') and x.get('files')), None) if os.path.exists(ALLOW) else None
        if not ok: raise SystemExit('REFUSED (Zenodo hold): draft %d is not in ledger/ZENODO_ALLOW.json. ' % did + open(hold).read().strip())
    dep = json.loads(urllib.request.urlopen(urllib.request.Request(f'{api}/deposit/depositions/{did}', headers={'Authorization': 'Bearer ' + token}), timeout=60).read())
    if ok:
        have = {f.get('filename'): str(f.get('checksum', '')).replace('md5:', '') for f in dep.get('files', [])}
        if have != ok['files']: raise SystemExit('REFUSED (Zenodo hold): draft %d holds %s, and what was allowed is %s' % (did, have, ok['files']))
    concept = str(dep.get('conceptrecid'))
    is_paper = concept in PAPERS or (concept not in NOT_PAPERS and any(f.get('filename', '').lower().endswith('.pdf') for f in dep.get('files', [])))
    if not is_paper: return
    f, a = find(concept, did)
    if not a: raise SystemExit(f'REFUSED (self_audit_gate): deposition {did} (concept {concept}) is a paper and has no papers/<paper>/SELF_AUDIT.json')
    bad = validate(a)
    if bad: raise SystemExit(f'REFUSED (self_audit_gate): {f} fails: ' + '; '.join(bad[:12]) + (f' (+{len(bad) - 12} more)' if len(bad) > 12 else ''))

if __name__ == '__main__':
    for f in sys.argv[1:]:
        b = validate(json.load(open(f))); print(f, 'PASS' if not b else 'FAIL: ' + '; '.join(b))
