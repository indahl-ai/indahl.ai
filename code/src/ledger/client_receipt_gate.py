#!/usr/bin/env python3
"""client_receipt_gate.py <tree> [<tree> ...]: refuse a public tree, or the Wayback queue, that holds a client receipt (30 Nov 2026, the referee FW-061 #10,
MSA §8, ORDER_TERMS §8). Client receipts carry the marker QIA-CLIENT-RECEIPT and live only under qia_client/cases/ (qia_client/checked_run.py).
Exit 1 on any hit."""
import json, os, sys
MARK = b'QIA-CLIENT-RECEIPT'; B = os.path.expanduser('~/forge')
hits = []
for t in sys.argv[1:]:
    for r, ds, fs in os.walk(t):
        ds[:] = [d for d in ds if d not in ('.git', 'node_modules')]
        for f in fs:
            p = os.path.join(r, f)
            try:
                if os.path.getsize(p) < 20_000_000 and MARK in open(p, 'rb').read(): hits.append(p)
            except OSError: pass
q = os.path.join(B, 'ledger', 'stamps', 'wayback_queue.json')
if os.path.exists(q):
    for x in json.load(open(q)):
        u = x.get('url', '') if isinstance(x, dict) else str(x)
        if 'qia_client' in u or '/cases/' in u or 'checked-run' in u: hits.append('wayback_queue: ' + u)
if hits:
    print('BREACH client receipt in a public tree or the Wayback queue:'); print('\n'.join(hits[:20])); sys.exit(1)
print('client receipt gate: clean')
