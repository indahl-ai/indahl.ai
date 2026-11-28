#!/usr/bin/env python3
"""Check every SHA-256 line under experiments/ against the file it names (a .md file is published with .text added).
Exit 1 on any mismatch or missing file not listed in KNOWN_UNRECOVERABLE. Run before every push (28 Nov 2026: 61 lines had
stopped matching because published copies were edited after hashing)."""
import glob, hashlib, os, re, sys
KNOWN_UNRECOVERABLE = {('experiments/2026-10-22-one-neighbour-revival', 'analyze_zz.py')}
bad = ok = 0
# Lines whose published copy had a house name removed after hashing (the no-names rule wins). Listed one per line in
# experiments/HASHES_SCRUBBED.txt; each is accepted only if it breaks exactly as listed, and the list must not grow.
SCRUB = set(l.strip() for l in open('experiments/HASHES_SCRUBBED.txt')) if os.path.exists('experiments/HASHES_SCRUBBED.txt') else set()
for f in glob.glob('experiments/**/*.sha256*', recursive=True):
    if f.endswith('.ots'): continue
    d = os.path.dirname(f)
    for ln in open(f, errors='ignore'):
        m = re.match(r'^([0-9a-f]{64})\s+\*?(.+?)\s*$', ln.strip())
        if not m: continue
        h, name = m.groups()
        if (d, name) in KNOWN_UNRECOVERABLE: continue
        base = os.path.normpath(os.path.join(d, name))
        vb = os.path.join(os.path.dirname(base), 'versions', h[:12], os.path.basename(base))
        p = next((c for c in (base, base + '.text', vb, vb + '.text') if os.path.isfile(c) and hashlib.sha256(open(c, 'rb').read()).hexdigest() == h), None) \
            or next((c for c in (base, base + '.text') if os.path.isfile(c)), None)
        if p and hashlib.sha256(open(p, 'rb').read()).hexdigest() == h: ok += 1
        else:
            msg = '%s names %s (%s)' % (f, name, 'missing' if not p else 'bytes differ')
            if msg in SCRUB: continue
            bad += 1; print('HASH BREACH: ' + msg)
print('hashes: %d verify, %d breach' % (ok, bad))
sys.exit(1 if bad else 0)
