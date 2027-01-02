#!/usr/bin/env python3
"""Is any file that people pay for sitting in something public? 1 Jan 2027. Reads only.
A paid file is one in cloudflare-workers/kit-paid that is not also in a free activity (they share fonts and a few helpers).
Looks by content, not by name, in the public copies on disk, and with --history in everything their repositories have ever held.
  python3 paid_pages_gate.py [--history] [--root FOLDER]      exit 0 clean, 1 found, 2 could not look"""
import hashlib, os, subprocess, sys
B = sys.argv[sys.argv.index('--root') + 1] if '--root' in sys.argv else os.path.expanduser('~/forge')
W = B + '/cloudflare-workers/'; PAID = W + 'kit-paid'; FREE = [W + 'quantumplaykit/public', W + 'kit-demos/public']
PUBLIC = [B + '/public_mirror', B + '/heuremen.org', W + 'heuremen-door/public', W + 'quantumplaykit/public', W + 'heuremen-home']
NOT = {'.git', 'node_modules', '.wrangler', '__pycache__', 'served'}; OWN = {'worker.js', 'wrangler.toml'}
def sha(p):
    b = open(p, 'rb').read(); return hashlib.sha1(b'blob %d\0' % len(b) + b).hexdigest()   # the name git gives the same bytes
def walk(r, sizes=None):
    for d, ds, fs in os.walk(r):
        ds[:] = [x for x in ds if x not in NOT]
        for f in fs:
            p = os.path.join(d, f)
            if os.path.islink(p) or not os.path.isfile(p): continue
            if sizes is None or os.path.getsize(p) in sizes: yield p
if not os.path.isdir(PAID): print('PAID PAGES GATE COULD NOT LOOK: no', PAID); sys.exit(2)
mine = {p: os.path.getsize(p) for p in walk(PAID) if not (os.path.dirname(p) == PAID and os.path.basename(p) in OWN) and os.path.getsize(p) > 64}
sizes = set(mine.values()); paid = {}
for p in mine: paid.setdefault(sha(p), os.path.relpath(p, PAID))
both = {h for r in FREE[1:] for h in map(sha, walk(r, sizes))} & set(paid)   # the builders' free pages, never the live folder, so a paid page dropped there is still caught
only = {h: n for h, n in paid.items() if h not in both}; pages = {n for n in only.values() if n.endswith('index.html')}
if not pages: print('PAID PAGES GATE COULD NOT LOOK: no paid page found in', PAID); sys.exit(2)
hits = []; looked = 0
for r in PUBLIC:
    if not os.path.isdir(r): print('  not here, so not looked at:', os.path.relpath(r, B)); continue
    n = 0
    for p in walk(r):
        n += 1
        if os.path.getsize(p) in sizes and (h := sha(p)) in only: hits.append('%s is the paid file %s' % (os.path.relpath(p, B), only[h]))
    looked += n
    if '--history' in sys.argv:
        gits = {os.path.join(d, '.git') for d, ds, fs in os.walk(r) if '.git' in ds or '.git' in fs}
        for g in gits:
            q = subprocess.run(['git', '-C', os.path.dirname(g), 'cat-file', '--batch-all-objects', '--batch-check=%(objectname)'], capture_output=True, text=True)
            if q.returncode: print('PAID PAGES GATE COULD NOT LOOK in the history of', os.path.relpath(g, B)); sys.exit(2)
            ids = set(q.stdout.split()); looked += len(ids); hits += ['the history of %s holds the paid file %s' % (os.path.relpath(os.path.dirname(g), B), only[h]) for h in ids & set(only)]
for h in hits[:20]: print('  PAID FILE IN PUBLIC:', h)
print('PAID PAGES GATE %s: %d paid files (%d pages) looked for in %d public files%s' % ('FAIL %d' % len(hits) if hits else 'OK', len(only), len(pages), looked, ' and saved versions' if '--history' in sys.argv else '')); sys.exit(1 if hits else 0)
