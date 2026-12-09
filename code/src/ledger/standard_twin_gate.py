#!/usr/bin/env python3
"""standard_twin_gate.py: the Standard must say the same thing on indahl.ai/standard and quantumidleaudit.com/standard (Downloader, 9 Dec 2026;
The owner via the Executive Seat). One Standard source, two skins.
Compares the BODY text of the two built pages: <main> only (header, site nav, footer and styles excluded), contents navs removed, tags
stripped, entities decoded, whitespace normalised, split into lines at block ends. Exit 1 and print each line that is on one site only.
ledger/standard_twin_allow.json lists differences accepted while the owner rules on them (each with why and since); an allowed line that
no longer differs is reported as STALE so the list cannot rot. Used by ship.sh before deploy."""
import html, json, os, re, sys
B = os.path.expanduser('~/forge')
PAGES = {'indahl.ai': B + '/indahl-ai/standard.html', 'quantumidleaudit.com': B + '/cloudflare-workers/qia-site/public/_qiasite/standard.html'}
ALLOW = B + '/ledger/standard_twin_allow.json'

def body(p):
    s = open(p, encoding='utf-8').read()
    m = re.search(r'(?s)<main\b[^>]*>(.*?)</main>', s)
    if not m:
        sys.exit('REFUSED: no <main> in %s' % p)
    s = m.group(1)
    s = re.sub(r'(?s)<(script|style)\b.*?</\1>', '', s)
    s = re.sub(r'(?s)<nav\b.*?</nav>', '', s)
    # the page title is skin (one site prints it in the hero, the other inside main)
    s = re.sub(r'(?s)<h1\b.*?</h1>', '', s)
    # each site's own lane link ('The Standard applied: How we work') is skin
    s = re.sub(r'(?s)<p class="stdhow">.*?</p>', '', s)
    s = re.sub(r'(?i)</(p|li|h[1-6]|tr|summary|div|section|details|dt|dd|blockquote|pre)>|<br\s*/?>', '\n', s)
    s = html.unescape(re.sub(r'<[^>]+>', ' ', s)).replace(' ', ' ').replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
    return [l for l in (re.sub(r'\s+', ' ', x).strip() for x in s.split('\n')) if l]

if __name__ == '__main__':
    a, b = [body(PAGES[k]) for k in PAGES]
    allow = json.load(open(ALLOW)) if os.path.exists(ALLOW) else []
    ok_lines = {x['line'] for x in allow}
    only = [(k, l) for k, mine, other in (('indahl.ai', a, b), ('quantumidleaudit.com', b, a)) for l in mine if l not in set(other)]
    bad = [(k, l) for k, l in only if l not in ok_lines]
    stale = [x['line'] for x in allow if x['line'] not in {l for _, l in only}]
    print('standard twin gate: %d body lines on indahl.ai, %d on quantumidleaudit.com; %d differ (%d allowed pending a ruling)' % (len(a), len(b), len(only), len(only) - len(bad)))
    for k, l in bad:
        print('  ONLY ON %s: %s' % (k, l[:200]))
    for l in stale:
        print('  STALE ALLOW (no longer differs; remove it): %s' % l[:200])
    sys.exit(1 if bad or stale else 0)
