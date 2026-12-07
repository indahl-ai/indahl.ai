"""Which 24-Month Study reports carry Reclamation's 80 percent elevation sentence. Read-only on the report files."""
import os, sys, re, json
H = os.path.expanduser('~/forge/water_index'); sys.path.insert(0, H); os.chdir(H)
import water_24ms as W, pymupdf
pat = re.compile(r'approximately\s+an?\s+80\s*%\s+probability\s+th\s*at\s+a\s+future\s+elevation', re.I | re.S)
out = {}
for r in [r for r in W.catalog(refresh=False) if r.get('parsed')]:
    doc = pymupdf.open('data/raw/24ms/' + r['file']); hit = None
    for i in range(min(4, doc.page_count)):
        t = re.sub(r'\s+', ' ', doc[i].get_text())
        m = pat.search(t)
        if m: hit = dict(page=i + 1, text=t[max(0, m.start() - 20): m.end() + 160]); break
    out[r['file']] = dict(issue=r['issue'], scenario=r['scenario'], variant=r['variant'], hit=hit)
json.dump(out, open('data/scan80.json', 'w'), indent=0)
import collections as C
mm = [v for v in out.values() if v['scenario'] in ('MIN', 'MAX')]
print('MIN/MAX reports', len(mm), 'with sentence', sum(1 for v in mm if v['hit']))
print('MP reports with sentence', sum(1 for v in out.values() if v['scenario'] == 'MP' and v['hit']))
first = min((v['issue'] for v in mm if v['hit']), default=None); print('first issue with sentence', first)
by = C.defaultdict(dict)
for v in out.values():
    if v['scenario'] in ('MIN', 'MAX'): by[v['issue']][v['scenario']] = bool(v['hit'])
band = {k: d for k, d in by.items() if 'MIN' in d and 'MAX' in d}
both = sorted(k for k, d in band.items() if d['MIN'] and d['MAX']); neither = sorted(k for k, d in band.items() if not (d['MIN'] and d['MAX']))
print('band months', len(band), 'both carry it', len(both), 'not both', neither)
missing_since_2010 = sorted(f for f, v in out.items() if v['scenario'] in ('MIN', 'MAX') and not v['hit'] and v['issue'] >= '2010-01')
print('MIN/MAX since 2010 without it:', missing_since_2010)
ex = next(v['hit']['text'] for f, v in out.items() if f == 'OCT26_MAX_508.pdf' and v['hit']); print('OCT26_MAX:', ex)
