#!/usr/bin/env python3
"""arxiv_hold.py: no new Zenodo version of the two papers until both are live on arXiv (the owner, 9 Dec 2026, via the Executive Seat).
check(method, url, token) is called first thing by every script that talks to the Zenodo deposit API. It refuses (SystemExit) a POST to
.../depositions/<id>/actions/newversion or .../actions/publish when that deposition belongs to the idle concept 23169755 or the kick
concept 23843467, unless papers/ARXIV_LIVE.txt exists and names two different arXiv IDs. One exception: the first publish of the two
drafts prepared on 9 Dec (25009164 idle v7, 25009173 kick v3), while they are still unsubmitted. (Downloader, 9 Dec 2026)"""
import json, os, re, sys, urllib.request
HELD = {'23169755': 'idle (A Readout Is Not an Idle)', '23843467': 'kick (A Readout\'s Kick Is a Turn)'}
ALLOW_FIRST_PUBLISH = {25009164, 25009173}
LIVE = os.path.expanduser('~/forge/papers/ARXIV_LIVE.txt')
PAT = re.compile(r'/deposit/depositions/(\d+)/actions/(newversion|publish)\b')

def arxiv_live():
    if not os.path.isfile(LIVE): return False
    ids = set(re.findall(r'\b\d{4}\.\d{4,5}(?:v\d+)?\b', open(LIVE).read()))
    return len({i.split('v')[0] for i in ids}) >= 2

def check(method, url, token):
    m = PAT.search(url or '')
    if not m or str(method).upper() != 'POST': return
    did, action = int(m.group(1)), m.group(2)
    api = url[:url.index('/deposit/depositions/')]
    req = urllib.request.Request(f'{api}/deposit/depositions/{did}', headers={'Authorization': 'Bearer ' + token})
    dep = json.loads(urllib.request.urlopen(req, timeout=60).read())
    concept = str(dep.get('conceptrecid'))
    if concept not in HELD or arxiv_live(): return
    if action == 'publish' and did in ALLOW_FIRST_PUBLISH and not dep.get('submitted'): return
    raise SystemExit(f'REFUSED (arxiv_hold): {action} on deposition {did}, concept {concept} = {HELD[concept]}. No further Zenodo version of '
                     f'this paper until it is live on arXiv: {LIVE} must name both arXiv IDs.')
