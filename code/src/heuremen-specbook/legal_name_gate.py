#!/usr/bin/env python3
"""30 Nov 2026 (the owner): the legal name is Heuremen LLC,
exactly as the bank and the EIN hold it. Contracts, order terms, the NDA and their print copies carry no accented form.
Usage: legal_name_gate.py [extra files or dirs...]. Exit 1 on any accented form."""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
paths = [os.path.join(H, 'contracts')] + sys.argv[1:]
bad = []
for p in paths:
    fs = [os.path.join(r, f) for r, _, n in os.walk(p) for f in n] if os.path.isdir(p) else [p]
    for f in fs:
        if '.bak' in f or not f.endswith(('.md', '.html', '.txt')): continue
        for i, l in enumerate(open(f, encoding='utf-8', errors='ignore'), 1):
            if re.search(r'heur[éÉ]men', l, re.I): bad.append('%s:%d' % (f, i))
if bad:
    print('BREACH legal name: accented form in legal text (use Heuremen LLC):'); print('\n'.join(bad)); sys.exit(1)
print('legal name gate: clean')
