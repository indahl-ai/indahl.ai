"""ban_live.py (19-20 Dec 2026): BAN LIVE CHECK. Reads EVERY page of the live QIA list rows (not page 1 only) and the list/topic pages,
and refuses if any banned id (qia_leads/BANNED_IDS.txt, via banned.hit) appears anywhere in the text of any row: link, anchor, version, id, basis.
Cause fixed: the old check read page 1 of the rows only and matched link ids, so two rows listed under a concept DOI (ban named the version DOI) stayed live."""
import sys, subprocess, json, re, time
sys.path.insert(0, '~/forge/qia_leads'); import banned
def get(p):
    r = subprocess.run(['curl', '-s', '-m', '40', '-H', 'User-Agent: heuremen-sitecheck', '-w', '\n%{http_code}', 'https://indahl.ai' + p + ('&' if '?' in p else '?') + 'x=%d' % time.time()], capture_output=True, text=True)
    b, _, c = r.stdout.rpartition('\n'); return int(c or 0), b
bad = []; tot = None; n = 0
page = 0   # the pager is 0-based (listrows.js: page = max(0, ...)); starting at 1 skipped the first 50 rows
while True:
    c, b = get('/qia/list/rows?page=%d' % page)
    if c != 200: bad.append(('rows page', page, c)); break
    try: d = json.loads(b)
    except Exception: bad.append(('rows page unreadable', page)); break
    tot = d.get('total'); rows = d.get('rows', [])
    if d.get('page') != page: break   # the server clamps past the last page
    n += len(rows)
    if banned.hit(b): bad.append(('banned id in rows page', page))
    if not rows or page * d.get('per', 50) >= (tot or 0): break
    page += 1
tp = ['/qia/list', '/qia/list/topics', '/qia', '/qia/studies/research', '/qia/studies/corporate']
c, b = get('/qia/list/topics')
tp += sorted(set(re.findall(r'/qia/list/topics/([a-z]\d+)', b)) and ['/qia/list/topics/' + t for t in set(re.findall(r'/qia/list/topics/([a-z]\d+)', b))])
for p in tp:
    c, b = get(p)
    if c != 200: bad.append((p, c))
    if banned.hit(b): bad.append((p, 'banned id'))
for i in banned.ids():
    if re.fullmatch(r'\d{4}\.\d{4,5}', i):
        c, _ = get('/qia/study/' + i)
        if c == 200: bad.append(('study page still served', i))
if tot is not None and n != tot: bad.append('rows read %d of total %d: a page was skipped or the pager changed' % (n, tot))
note = ''
print('BAN LIVE CHECK:', 'CLEAN' if not bad else bad, '| list total', tot, '| rows read', n, '| pages', len(tp), note)
sys.exit(1 if bad else 0)
