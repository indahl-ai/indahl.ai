#!/usr/bin/env python3
"""Lets a changed script under experiments/ out only if that exact path is already on the site's origin/main and the file holds nothing private.
  python3 posted_scripts_check.py SITE experiments/a/x.py [...]     exit 0 clean, 1 refused. Says which file and what kind of thing, never the thing itself
31 Dec 2026: the deploy refused every script under experiments/, so 26 posted ones that named our own folders could not be corrected. A script nobody has posted yet is still refused."""
import os, re, subprocess, sys
from heuremen_org_scripts import HOLD
NAMES = re.compile(open(os.path.expanduser('~/forge/ledger/private_names.txt'), encoding='utf-8').read().split('\n')[0].strip(), re.I)   # one pattern on the first line, read as public_privacy_gate.py reads it
if not NAMES.pattern: sys.exit('no private names to check against, so nothing goes out')
RULES = {**HOLD, 'an email address': re.compile(rb'[\w.+-]+@[\w-]+\.[A-Za-z]{2,}')}
site, bad = sys.argv[1], []
if not sys.argv[2:]: sys.exit('no files named, so nothing was checked')
for f in sys.argv[2:]:
    if subprocess.run(['git', '-C', site, 'cat-file', '-e', 'refs/remotes/origin/main:' + f], capture_output=True).returncode: bad.append(f + ': not on the site yet (origin/main has no such file)'); continue
    try: b = open(os.path.join(site, f), 'rb').read()
    except OSError: bad.append(f + ': could not be read'); continue
    bad += ['%s: %s' % (f, k) for k, rx in RULES.items() if rx.search(b)] + [f + ': a private name'] * bool(NAMES.search(b.decode('utf-8', 'replace')))
print('\n'.join(bad) or 'posted scripts: %d read, all clean' % len(sys.argv[2:])); sys.exit(1 if bad else 0)
