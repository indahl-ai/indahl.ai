#!/usr/bin/env python3
"""zenodo_release.py: prepares a Zenodo record from a folder of files. The token comes from the ZENODO_TOKEN environment variable for one run and is never written anywhere.
  draft   --title T --description-file F --files A B ... [--license ID] [--type dataset|software] [--keywords k1,k2] [--version V]   creates a private draft and uploads the files, prints the draft link
  publish ID --yes-publish                                                                                                           mints the DOI. Permanent. Only on his word for that release.
  status  ID
Creators match the physics record: Indahl, Heuremen LLC, both Heuremen LLC."""
# arxiv_hold: no new version of the idle or kick paper until both are live on arXiv (the owner, 9 Dec 2026)
import sys as _s, os as _o
_s.path.insert(0, _o.path.expanduser('~/forge/ledger'))
import arxiv_hold
# self_audit_gate: no paper publishes without papers/<paper>/SELF_AUDIT.json (the owner, 9 Dec 2026)
import self_audit_gate
import os, sys, json, argparse, urllib.request, urllib.error
API = 'https://zenodo.org/api'; TOK = os.environ.get('ZENODO_TOKEN', '')
def call(method, url, data=None, raw=None, ctype='application/json'):
    arxiv_hold.check(method, url, TOK)
    self_audit_gate.check(method, url, TOK)
    h = {'Authorization': 'Bearer ' + TOK}
    body = raw if raw is not None else (json.dumps(data).encode() if data is not None else None)
    if body is not None: h['Content-Type'] = ctype
    if hasattr(body, 'fileno'): h['Content-Length'] = str(os.fstat(body.fileno()).st_size)   # 31 Dec 2026: a file goes up block by block, so the 600 s limit is per block. Sent as one lump, a 1.25 GB file hit it
    try: return json.load(urllib.request.urlopen(urllib.request.Request(url, data=body, method=method, headers=h), timeout=600))
    except urllib.error.HTTPError as e:
        print('HTTP', e.code, e.read()[:600].decode('utf8', 'ignore'), file=sys.stderr); sys.exit(1)
ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest='cmd')
d = sub.add_parser('draft'); d.add_argument('--title', required=True); d.add_argument('--description-file', required=True); d.add_argument('--files', nargs='+', required=True)
d.add_argument('--license', default='cc-by-4.0'); d.add_argument('--type', default='dataset'); d.add_argument('--keywords', default=''); d.add_argument('--version', default='1.0.0'); d.add_argument('--related', default='https://indahl.ai'); d.add_argument('--publication-type', default='')
d.add_argument('--into', default='', help='an unpublished draft of ours to finish, by id, in place of a new one')
p = sub.add_parser('publish'); p.add_argument('id'); p.add_argument('--yes-publish', action='store_true')
s = sub.add_parser('status'); s.add_argument('id')
a = ap.parse_args()
if not TOK: sys.exit('ZENODO_TOKEN is not set')
if a.cmd == 'draft':
    import private_scan
    if not private_scan.IDS: sys.exit('REFUSED: private_scan could not read our account number')
    n, bad = private_scan.check(list(a.files) + [a.description_file])
    if bad or not n: [print('PRIVATE', *b, file=sys.stderr) for b in bad[:40]]; sys.exit('REFUSED: %d private hits in the files or their names' % len(bad))
    dep = call('GET', API + '/deposit/depositions/' + a.into) if a.into else call('POST', API + '/deposit/depositions', {})
    if dep.get('submitted'): sys.exit('REFUSED: %s is already published' % dep['id'])
    print('draft', dep['id'], 'private, uploading', flush=True)
    for f in a.files:
        with open(f, 'rb') as fh: up = call('PUT', dep['links']['bucket'] + '/' + os.path.basename(f), raw=fh, ctype='application/octet-stream')
        print('uploaded', os.path.basename(f), up.get('checksum'), flush=True)
    md = dict(title=a.title, upload_type=a.type, description=open(a.description_file).read(), creators=[{'name': 'Indahl, the owner', 'affiliation': 'Heuremen LLC'}, {'name': 'the operator's, 'affiliation': 'Heuremen LLC'}],
              access_right='open', license=a.license, version=a.version, language='eng', keywords=[k for k in a.keywords.split(',') if k],
              related_identifiers=[{'identifier': a.related, 'relation': 'isDocumentedBy', 'resource_type': 'other', 'scheme': 'url'}])
    if a.type == 'publication': md['publication_type'] = a.publication_type or 'report'      # Zenodo refuses a publication without one
    call('PUT', API + '/deposit/depositions/%d' % dep['id'], {'metadata': md})
    print('DRAFT', dep['id'], 'https://zenodo.org/deposit/%d' % dep['id'], '(private, not published)')
elif a.cmd == 'publish':
    if not a.yes_publish: sys.exit('refusing: publishing mints a permanent DOI. Pass --yes-publish on his word for this release.')
    r = call('POST', API + '/deposit/depositions/%s/actions/publish' % a.id); print('PUBLISHED', r.get('doi'), r.get('links', {}).get('html'))
elif a.cmd == 'status':
    r = call('GET', API + '/deposit/depositions/%s' % a.id); print(r['id'], r['state'], r.get('doi'), r['metadata'].get('title'), [f['filename'] for f in r.get('files', [])])
