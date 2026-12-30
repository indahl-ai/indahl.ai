#!/usr/bin/env python3
"""16 Dec 2026 (the owner).
It didn't: six tools and data records were missing. This lists every Zenodo record whose creators are ours
(latest versions only) and reports any whose DOI is not on the live heuremen.com. Records we choose to keep
off the page go in SKIP with a reason. scan() returns (missing, unreadable)."""
import json, re, urllib.request
OURS = ('Heuremen LLC', 'Indahl, the owner', 'Heuremen LLC')
SKIP = {
    '25125952': 'heuremen.org site snapshot (heuremen.org is linked)',
    '25125921': 'indahl.ai snapshot (indahl.ai is linked)',
    '25125970': 'nodes probes snapshot, internal plumbing',
    '25009164': 'idle paper data, reached from the paper DOI',
    '25009173': 'kick paper package, reached from the paper DOI',
    '24423534': 'old ATLAS pack, replaced by ATLAS Desk Packs',
    '24639807': 'old OY pack, replaced by OY Desk Packs',
    '24295081': 'QIA list pack, reached from indahl.ai',
    '24311491': 'IRIS list pack, reached from indahl.ai',
}
# 22 Dec 2026, his word: these stay off heuremen.com, which carries the papers and the Standard; anyone who wants them finds them on indahl.ai.
# Keyed by Zenodo CONCEPT id so every new version inherits the skip: the 20 Dec versions got new record ids, missed the record-id SKIP
# above, and raised portfolio:missing for two days.
SKIP_CONCEPT = {
    '23764147': 'heuremen.org site, paper sources and experiment code snapshots, every version (on indahl.ai)',
    '23764106': 'indahl.ai live records, code and plans snapshots, every version (on indahl.ai)',
    '23764163': 'nodes second-seat probes snapshots, every version, internal plumbing',
    '23764161': 'faultsguards catalogue as data, every version (on indahl.ai)',
}
# Pulled work: must NOT appear on heuremen.com. The owner 16 Dec.
PULLED = {'24296305': 'A Pinned Model Is Not a Stable Tool (pulled, not up to the Heuremen Standard)'}
UA = {'User-Agent': 'heuremen-portfolio-check'}
def get(u):
    # 16 Dec 2026: one HTTPError (Zenodo rate limit) raised portfolio:missing; retry twice with backoff before failing.
    import time
    for i in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read().decode()
        except Exception:
            if i == 2: raise
            time.sleep(5 * (i + 1))
def scan():
    page = get('https://heuremen.com/')
    hits = []
    for pg in (1, 2, 3):
        d = json.loads(get('https://zenodo.org/api/records?q=Heuremen&size=25&page=%d' % pg))
        hits += d['hits']['hits']
        if len(d['hits']['hits']) < 25: break
    missing = []
    for h in hits:
        rid = str(h['id']); m = h['metadata']
        if not any(c.get('name') in OURS for c in m.get('creators', [])): continue
        if rid in PULLED: continue
        cid = str(h.get('conceptrecid') or '')   # 16 Dec 2026: desk packs version nightly; the page links the all-versions DOI, which always resolves to the newest
        if rid in SKIP or cid in SKIP_CONCEPT or ('zenodo.' + rid) in page or (cid and ('zenodo.' + cid) in page): continue
        missing.append('%s %s' % (rid, m['title'][:60]))
    for rid, why in PULLED.items():
        if ('zenodo.' + rid) in page: missing.append('PULLED WORK ON PAGE: %s %s' % (rid, why))
    return missing, []
if __name__ == '__main__':
    mi, _ = scan(); print('portfolio_check: %d missing' % len(mi)); [print(' ', x) for x in mi]
