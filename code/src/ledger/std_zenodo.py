#!/usr/bin/env python3
"""std_zenodo.py: publish a new edition of The Heuremen Standard as a new Zenodo version of concept 10.5281/zenodo.24164029
(Downloader, 9 Dec 2026; the 2.1.1 pattern in faultsguards/V1_1_PUBLISH_STEPS.md). Two stages, so the reserved DOI is in the files before upload:
  std_zenodo.py --draft  <folder>                 newversion draft from the latest published version (or the open draft an earlier run left);
                                                   prints the reserved DOI and records it in <folder>/.zenodo_draft.json. Nothing public.
  std_zenodo.py --publish <folder> <version>      refuses if any {{DOI}}/{{DOIBARE}} placeholder is left or SHA256SUMS.txt does not verify;
                                                   replaces the draft's inherited files with the folder's files, sets version and date, publishes,
                                                   and checks the published DOI equals the reserved one and every md5 read back matches.
Uses ledger/zenodo_sync.py's API helpers and token (never printed)."""
import hashlib, json, os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zenodo_sync as Z
CONCEPT = '24164029'
SKIP = {'.zenodo_draft.json', 'NOTES.md'}

def files(folder):
    return sorted(f for f in os.listdir(folder) if os.path.isfile(os.path.join(folder, f)) and f not in SKIP and not f.startswith('.'))

def draft(folder):
    deps = [d for d in Z.call('GET', f'{Z.API}/deposit/depositions?size=100&all_versions=1') if str(d['conceptrecid']) == CONCEPT]
    old = max((d for d in deps if d['state'] == 'done'), key=lambda d: d['id'])
    open_ = [d for d in deps if d['state'] != 'done' and d['id'] > old['id']]
    if open_:
        dr = Z.call('GET', f'{Z.API}/deposit/depositions/{max(open_, key=lambda d: d["id"])["id"]}')
    else:
        nv = Z.call('POST', f'{Z.API}/deposit/depositions/{old["id"]}/actions/newversion'); dr = Z.call('GET', nv['links']['latest_draft'])
    doi = dr['metadata']['prereserve_doi']['doi']
    json.dump(dict(draft_id=dr['id'], reserved_doi=doi, from_published=old['id'], from_doi=old.get('doi'), at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())),
              open(os.path.join(folder, '.zenodo_draft.json'), 'w'), indent=1)
    print('draft', dr['id'], 'reserved DOI', doi, '(from published', old.get('doi'), ')')

def publish(folder, version):
    rec = json.load(open(os.path.join(folder, '.zenodo_draft.json')))
    fs = files(folder)
    left = [f for f in fs if re.search(r'\{\{DOI(BARE)?\}\}', open(os.path.join(folder, f), encoding='utf-8', errors='ignore').read())]
    if left: sys.exit('REFUSED: placeholders left in %s' % left)
    sums = dict(reversed(l.split(None, 1)) for l in open(os.path.join(folder, 'SHA256SUMS.txt')) if l.strip())
    sums = {k.strip().lstrip('*'): v for k, v in sums.items()}
    for f in fs:
        if f in ('SHA256SUMS.txt',) or f.endswith('.ots'): continue
        if sums.get(f) != hashlib.sha256(open(os.path.join(folder, f), 'rb').read()).hexdigest(): sys.exit('REFUSED: SHA256SUMS does not verify for %s' % f)
    dr = Z.call('GET', f'{Z.API}/deposit/depositions/{rec["draft_id"]}')
    if dr['metadata']['prereserve_doi']['doi'] != rec['reserved_doi']: sys.exit('REFUSED: draft reserved DOI changed')
    for f in dr['files']:
        Z.call('DELETE', f'{Z.API}/deposit/depositions/{dr["id"]}/files/{f["id"]}')
    for f in fs:
        Z.call('PUT', f'{dr["links"]["bucket"]}/{f}', raw=open(os.path.join(folder, f), 'rb').read())
    md = dict(dr['metadata']); md.pop('doi', None)
    md['version'] = version; md['publication_date'] = time.strftime('%Y-%m-%d')
    Z.call('PUT', f'{Z.API}/deposit/depositions/{dr["id"]}', data={'metadata': md})
    pub = Z.call('POST', f'{Z.API}/deposit/depositions/{dr["id"]}/actions/publish')
    if pub.get('doi') != rec['reserved_doi']: sys.exit('PUBLISHED BUT DOI DIFFERS: %s vs reserved %s' % (pub.get('doi'), rec['reserved_doi']))
    got = {f['filename']: f['checksum'] for f in Z.call('GET', f'{Z.API}/deposit/depositions/{pub["id"]}')['files']}
    bad = [f for f in fs if got.get(f) != hashlib.md5(open(os.path.join(folder, f), 'rb').read()).hexdigest()]
    if bad: sys.exit('PUBLISHED BUT md5 differs for %s' % bad)
    rec.update(published_doi=pub['doi'], published_at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), files=len(fs))
    json.dump(rec, open(os.path.join(folder, '.zenodo_draft.json'), 'w'), indent=1)
    print('published', pub['doi'], len(fs), 'files, md5 verified')

if __name__ == '__main__':
    if sys.argv[1] == '--draft': draft(sys.argv[2])
    elif sys.argv[1] == '--publish': publish(sys.argv[2], sys.argv[3])
    else: sys.exit(__doc__)
