#!/usr/bin/env python3
"""paper_zenodo_draft.py CONCEPT_RECID OUT_JSON: open (or reuse) a newversion draft of a paper's Zenodo concept and record the reserved DOI.
Nothing is published. Token via zenodo_sync (never printed). (Downloader, 9 Dec 2026; same pattern as std_zenodo.py --draft)"""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zenodo_sync as Z
concept, out = sys.argv[1], sys.argv[2]
deps, page = [], 1
while True:
    got = Z.call('GET', f'{Z.API}/deposit/depositions?size=100&page={page}&all_versions=1')
    deps += [d for d in got if str(d['conceptrecid']) == concept]
    if len(got) < 100: break
    page += 1
old = max((d for d in deps if d['state'] == 'done'), key=lambda d: d['id'])
open_ = [d for d in deps if d['state'] != 'done' and d['id'] > old['id']]
if open_:
    dr = Z.call('GET', f'{Z.API}/deposit/depositions/{max(open_, key=lambda d: d["id"])["id"]}'); how = 'reused open draft'
else:
    nv = Z.call('POST', f'{Z.API}/deposit/depositions/{old["id"]}/actions/newversion'); dr = Z.call('GET', nv['links']['latest_draft']); how = 'new draft'
doi = dr['metadata']['prereserve_doi']['doi']
rec = dict(concept_recid=concept, draft_id=dr['id'], reserved_doi=doi, from_published=old['id'], from_doi=old.get('doi'),
           inherited_files=[(f['filename'], f['filesize'], f['checksum']) for f in dr.get('files', [])], at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
json.dump(rec, open(out, 'w'), indent=1)
print(how, dr['id'], 'reserved', doi, 'from', old.get('doi'), 'files inherited', len(rec['inherited_files']))
