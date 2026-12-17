#!/usr/bin/env python3
"""screen_gate.py (17 Dec 2026, the owner via the operator: an unscreened row must not ship again).
The weapons screen (qia_leads/weapons_screen/SCREEN_*_all.jsonl, Pool) reads every study's funder and affiliation lines. Two refusals:
  1. a row on The List (matrix_page/list.json) that is not in the screen at all;
  2. a row on a By topic page (staged_topics/pages.json, when TOPICS_GO is set) whose verdict is not CLEAR.
A banned id on either is refused by banned.py in build_site as before. Exit 1 on any breach."""
import json, glob, os, re, sys
B = os.path.expanduser('~/forge'); Q = B + '/qia_leads/'
sc = {}
for f in sorted(glob.glob(Q + 'weapons_screen/SCREEN_*_all.jsonl')):
    for l in open(f):
        if l.strip(): x = json.loads(l); sc[x['id'].lower()] = x['verdict']
key = lambda a: (a[6:] if a.startswith('arxiv-') else a).lower()
rows = [r['anchor'] for r in json.load(open(Q + 'matrix_page/list.json'))['studies']]
miss = [a for a in rows if key(a) not in sc]
bad = []
if os.path.exists(Q + 'matrix_page/TOPICS_GO'):
    for p, v in json.load(open(Q + 'matrix_page/staged_topics/pages.json')).items():
        for a in re.findall(r'<tr id="([^"]+)"', v['body']):
            if sc.get(key(a)) != 'CLEAR': bad.append((p, a, sc.get(key(a), 'not in the screen')))
print('screen gate: %d list rows, %d not in the screen; topic rows not CLEAR: %d' % (len(rows), len(miss), len(bad)))
for a in miss[:10]: print('  UNSCREENED list row:', a)
for b in bad[:10]: print('  topic row not CLEAR:', b)
sys.exit(1 if miss or bad else 0)
