#!/usr/bin/env python3
"""holds.py (Shipper, 8 Dec 2026; Executive Seat): ONE shared check for every hold file, so a forgotten hold is LOUD instead of a quiet refusal.
A hold = any file in ledger/ whose name contains "HOLD" and is not a lifted record (".lifted-") or a backup (".bak"). Example: ledger/QIA_HOLD.
  python3 ledger/holds.py            prints one "HOLD ACTIVE: <file> (<age> old): <first line>" per hold, or "holds: none"; always exits 0
  from holds import active_holds     -> [(name, first_line, age_hours)]
Callers: ledger/ship_qia.sh (every run) and lib/cf.py guarded_put (when a hold stops a KV put). Lifting a hold = renaming it to
<NAME>.lifted-<yyyymmdd> on the owner's word, so the record of the hold is kept."""
import os, time
L = os.path.dirname(os.path.abspath(__file__))


def active_holds():
    out = []
    for n in sorted(os.listdir(L)):
        if 'HOLD' not in n or '.lifted-' in n or '.bak' in n or n.endswith('.py'): continue
        p = os.path.join(L, n)
        if not os.path.isfile(p): continue
        try: first = open(p, encoding='utf-8', errors='replace').readline().strip()
        except Exception: first = '(unreadable)'
        out.append((n, first, (time.time() - os.path.getmtime(p)) / 3600))
    return out


def lines():
    h = active_holds()
    return ['HOLD ACTIVE: ledger/%s (%s old): %s' % (n, ('%.1f days' % (a / 24)) if a >= 48 else ('%.1f h' % a), t) for n, t, a in h] or ['holds: none']


if __name__ == '__main__':
    print('\n'.join(lines()))
