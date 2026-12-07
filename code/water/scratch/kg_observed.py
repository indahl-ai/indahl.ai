"""Known-good 3 and the measured-side cross-checks. Read-only on data/raw."""
import json, re, html, calendar, sys
obs = json.load(open(sys.argv[1]))
t = open(sys.argv[2], encoding='utf-8', errors='replace').read()
txt = html.unescape(re.sub('<[^>]+>', ' ', re.sub(r'<script.*?</script>', '', t, flags=re.S)))
lc = {}
for m in re.finditer(r'\n\s*((?:19|20)\d\d)((?:\s+(?:-{3}|\d{3,4}\.\d{1,2}))+)', txt):
    y = int(m.group(1)); vals = m.group(2).split()
    if len(vals) != 12: continue
    for i, v in enumerate(vals):
        if v != '---': lc['%d-%02d' % (y, i + 1)] = float(v)
usgs = json.load(open(sys.argv[3]))
ud = {}
for ts in usgs['value']['timeSeries']:
    if ts['variable']['variableCode'][0]['value'] != '62614': continue
    for x in ts['values'][0]['value']:
        if float(x['value']) != -999999.0: ud[x['dateTime'][:10]] = float(x['value'])
def last_day(mo):
    y, m = int(mo[:4]), int(mo[5:]); return '%04d-%02d-%02d' % (y, m, calendar.monthrange(y, m)[1])
KG = ['2010-06', '2018-12', '2025-09']
ok = True
for mo in KG:
    for key in ('mead', 'powell'):
        mv = obs[key]['monthly'].get(mo); dv = obs[key]['daily'].get(last_day(mo))
        good = mv is not None and dv is not None and abs(mv - dv) <= 0.0051; ok &= good
        print('KG3', key, mo, 'monthly', mv, 'daily last day', dv, 'OK' if good else 'FAIL')
    lv = lc.get(mo); mv = obs['mead']['monthly'].get(mo); good = lv is not None and abs(lv - mv) <= 0.0051; ok &= good
    print('KG3 mead', mo, 'LC table', lv, 'HDB', mv, 'OK' if good else 'FAIL')
    if mo >= '2019-05':
        uv = ud.get(last_day(mo)); pv = obs['powell']['monthly'].get(mo); good = uv is not None and abs(uv - pv) <= 1.0; ok &= good
        print('KG3 powell', mo, 'USGS daily mean', uv, 'HDB', pv, 'OK' if good else 'FAIL')
    else:
        print('KG3 powell', mo, 'USGS series starts April 2019, month not covered')
print('KNOWN-GOOD 3', 'PASSED' if ok else 'FAILED')
# cross-checks over every month, counted
for key in ('mead', 'powell'):
    n = d = 0; big = []
    for mo, mv in obs[key]['monthly'].items():
        dv = obs[key]['daily'].get(last_day(mo))
        if dv is None: continue
        n += 1
        if abs(mv - dv) > 0.0051: d += 1; big.append((mo, mv, dv))
    print('cross-check', key, 'HDB monthly vs daily last day: months', n, 'differ', d, big[:8])
n = d = 0; big = []
for mo, lv in lc.items():
    mv = obs['mead']['monthly'].get(mo)
    if mv is None: continue
    n += 1
    if abs(mv - lv) > 0.0051: d += 1; big.append((mo, mv, lv))
print('cross-check mead HDB monthly vs LC end-of-month table: months', n, 'differ', d, 'first', big[:10])
diffs = sorted(obs['powell']['monthly'][mo] - ud[last_day(mo)] for mo in obs['powell']['monthly'] if last_day(mo) in ud)
print('cross-check powell HDB monthly minus USGS last-day mean: months', len(diffs), 'min %.2f median %.2f max %.2f' % (diffs[0], diffs[len(diffs) // 2], diffs[-1]) if diffs else '')
json.dump(lc, open(sys.argv[4], 'w'))
