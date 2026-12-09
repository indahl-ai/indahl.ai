#!/usr/bin/env python3
"""paper_zenodo_publish.py MANIFEST.json [--go]: publish a paper's prepared newversion draft (paper_zenodo_draft.py) from a manifest:
  {"draft_json": ..., "version": "...", "remove": [inherited filenames to drop], "upload": {"<name on record>": "<local path>"},
   "keep": [inherited filenames carried unchanged], "description_file": optional path (replaces the description)}
Refuses unless every inherited file is named in remove or keep, the draft's reserved DOI is unchanged, and every upload exists.
Without --go it prints the plan only. With --go: removes, uploads, sets version + date, publishes, then checks the DOI equals the reserved
one and every md5 read back (uploads against local files, kept files against the inherited checksums). (Downloader, 9 Dec 2026)"""
import hashlib, json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zenodo_sync as Z
m = json.load(open(sys.argv[1])); go = '--go' in sys.argv
rec = json.load(open(m['draft_json']))
dr = Z.call('GET', f'{Z.API}/deposit/depositions/{rec["draft_id"]}')
if dr['state'] == 'done': sys.exit('REFUSED: draft already published')
if dr['metadata']['prereserve_doi']['doi'] != rec['reserved_doi']: sys.exit('REFUSED: reserved DOI changed')
have = {f['filename']: f for f in dr['files']}
if set(have) != set(m['remove']) | set(m['keep']): sys.exit('REFUSED: inherited %s vs remove+keep %s' % (sorted(have), sorted(set(m['remove']) | set(m['keep']))))
for n, p in m['upload'].items():
    if not os.path.isfile(p): sys.exit('REFUSED: missing upload %s' % p)
if m.get('description_file') and 'next version will' in open(m['description_file']).read(): sys.exit('REFUSED: description still promises the next version')
if not m.get('self_audit_md') or not os.path.isfile(m['self_audit_md']): sys.exit('REFUSED: the paper\'s SELF_AUDIT.md is not in the release (%s)' % m.get('self_audit_md'))
import zipfile
_zips = [p for n, p in m['upload'].items() if n.endswith('.zip') and 'code_and_results' in n]
if not any('SELF_AUDIT.md' in zipfile.ZipFile(z).namelist() for z in _zips if os.path.isfile(z)): sys.exit('REFUSED: SELF_AUDIT.md is not inside the code-and-results zip')
import tempfile, subprocess
for _z in _zips:
    _t = tempfile.mkdtemp(); zipfile.ZipFile(_z).extractall(_t)
    _r = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'release_pack_gate.py'), _t, '--imports-only'], capture_output=True, text=True)
    if _r.returncode != 0: sys.exit('REFUSED: release_pack_gate imports for %s:\n%s' % (os.path.basename(_z), _r.stdout[-3000:]))
import self_audit_gate as SA
_f, _a = SA.find(str(dr['conceptrecid']), dr['id'])
_b = SA.validate(_a) if _a else ['no SELF_AUDIT.json']
if _b: sys.exit('REFUSED: self-audit: ' + '; '.join(_b))
g = m.get('require_signed')
if not g: sys.exit('REFUSED: manifest has no require_signed gate')
if not os.path.isfile(g['file']): sys.exit('REFUSED: gate file %s not there yet (the referee has not signed)' % g['file'])
if 'MISSING' in g['must_contain']: sys.exit('REFUSED: a gated file is still missing (BATCH_SHAS.txt shows MISSING)')
gt = open(g['file']).read(); miss = [h for h in g['must_contain'] if h not in gt]
if miss: sys.exit('REFUSED: gate file lacks %s' % miss)
md5 = lambda p: hashlib.md5(open(p, 'rb').read()).hexdigest()
print('draft', dr['id'], rec['reserved_doi'], 'version', m['version'])
for n in m['remove']: print('  remove', n)
for n in m['keep']: print('  keep  ', n, have[n]['checksum'])
for n, p in m['upload'].items(): print('  upload', n, md5(p), os.path.getsize(p))
if not go: sys.exit(0)
for n in m['remove']: Z.call('DELETE', f'{Z.API}/deposit/depositions/{dr["id"]}/files/{have[n]["id"]}')
for n, p in m['upload'].items(): Z.call('PUT', f'{dr["links"]["bucket"]}/{n}', raw=open(p, 'rb').read())
md = dict(dr['metadata']); md.pop('doi', None); md.pop('prereserve_doi', None)
md['version'] = m['version']; md['publication_date'] = time.strftime('%Y-%m-%d')
if m.get('description_file'): md['description'] = open(m['description_file']).read()
Z.call('PUT', f'{Z.API}/deposit/depositions/{dr["id"]}', data={'metadata': md})
pub = Z.call('POST', f'{Z.API}/deposit/depositions/{dr["id"]}/actions/publish')
if pub.get('doi') != rec['reserved_doi']: sys.exit('PUBLISHED BUT DOI DIFFERS: %s vs %s' % (pub.get('doi'), rec['reserved_doi']))
got = {f['filename']: f['checksum'] for f in Z.call('GET', f'{Z.API}/deposit/depositions/{pub["id"]}')['files']}
bad = [n for n, p in m['upload'].items() if got.get(n) != md5(p)] + [n for n in m['keep'] if got.get(n) != have[n]['checksum']]
if bad: sys.exit('PUBLISHED BUT md5 differs: %s' % bad)
rec.update(published_doi=pub['doi'], published_at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
json.dump(rec, open(m['draft_json'], 'w'), indent=1)
print('published', pub['doi'], 'md5 verified for', len(got), 'files')
