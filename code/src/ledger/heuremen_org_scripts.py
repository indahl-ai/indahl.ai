#!/usr/bin/env python3
"""Puts heuremen.org's own scripts in its public copy. Usage: python3 heuremen_org_scripts.py SITE COPY [--dry]
31 December 2026: push_public.sh skips *.py for both sites and put them back for indahl.ai only, so 878 of heuremen.org's 1,085 scripts never reached GitHub.
It copies what is committed on the site, so an unshipped edit never goes up. A script that names a folder on our machine, or holds a key, is left out and named here;
if the copy already has an older one, that one stays as it is."""
import os, re, subprocess, sys
HOLD = {'a folder on our machine': re.compile(rb'/Users/|/private/tmp'),
        'a key or an account number': re.compile(rb'\b(?:AKIA|ASIA)[A-Z0-9]{16}\b|\bsk-[A-Za-z0-9_-]{20,}|\bgh[pousr]_[A-Za-z0-9]{20,}|\bxox[bp]-|-----BEGIN [A-Z ]*PRIVATE|arn:aws[\w-]*:[\w-]*:[\w-]*:\d{12}')}


def main(site, copy, dry=False):
    L = [x for x in subprocess.run(['git', '-C', site, 'ls-tree', '-r', '-z', '--name-only', 'HEAD'], capture_output=True, check=True).stdout.decode().split('\0') if x.endswith('.py')]
    new = changed = 0; held = []
    for f in L:
        b = subprocess.run(['git', '-C', site, 'show', 'HEAD:' + f], capture_output=True, check=True).stdout; p = os.path.join(copy, f)
        there = open(p, 'rb').read() if os.path.isfile(p) else None
        if there == b: continue
        why = [k for k, rx in HOLD.items() if rx.search(b)]
        if why: held.append((f, why[0], 'the older copy there stays' if there is not None else 'not in the public copy')); continue
        new += there is None; changed += there is not None
        if not dry: os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'wb').write(b)
    print('heuremen.org scripts: %d on the site, %d new in the public copy, %d brought up to date, %d held' % (len(L), new, changed, len(held)))
    for f, w, s in held: print('  held: %s names %s, %s' % (f, w, s) if 'folder' in w else '  held: %s has %s in it, %s' % (f, w, s))


if __name__ == '__main__': main(sys.argv[1], sys.argv[2], '--dry' in sys.argv)
