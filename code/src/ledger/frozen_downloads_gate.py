#!/usr/bin/env python3
"""Frozen downloads (the owner 30 Nov 2026).
Every PDF served from cloudflare-workers/qia-site/static must match its frozen sha256 in ledger/frozen_downloads.sha256.
A changed PDF, or a new PDF not yet frozen, refuses the ship. A real correction is a NEW file number (qia-2026-008.pdf), frozen with
    python3 ledger/frozen_downloads_gate.py --freeze qia-2026-008.pdf
Cause: on 30 Nov the six sample reports were re-rendered twice in one afternoon while prospects already had the links."""
import hashlib, os, sys
L = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(L, '..', 'cloudflare-workers', 'qia-site', 'static'); F = os.path.join(L, 'frozen_downloads.sha256')
def h(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
frozen = dict(l.split()[::-1] for l in open(F) if l.strip() and not l.startswith('#')) if os.path.exists(F) else {}
if len(sys.argv) == 3 and sys.argv[1] == '--freeze':
    n = sys.argv[2]; assert n not in frozen, '%s is already frozen; publish a new file number instead' % n
    open(F, 'a').write('%s  %s\n' % (h(os.path.join(S, n)), n)); print('frozen', n); sys.exit(0)
bad = []
for n in sorted(os.listdir(S)):
    if not n.lower().endswith('.pdf'): continue
    if n not in frozen: bad.append('%s is not frozen (freeze it once, on purpose)' % n)
    elif h(os.path.join(S, n)) != frozen[n]: bad.append('%s changed after it was published' % n)
for n in sorted(k for k in frozen if '/' in k):   # 22 Dec 2026: published PDFs outside qia-site (path from forge)
    p = os.path.join(L, '..', n)
    if not os.path.exists(p) or h(p) != frozen[n]: bad.append('%s changed or is missing after it was published' % n)
if bad: print('FROZEN DOWNLOADS: REFUSED'); print('\n'.join('  ' + b for b in bad)); sys.exit(1)
print('frozen downloads: %d PDFs unchanged' % sum(1 for n in os.listdir(S) if n.lower().endswith('.pdf')))
