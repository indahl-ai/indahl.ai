"""Known-good 1 and parser check: printed text values against HDB model values for reports that print a Model Run ID. Read-only, caches HDB replies."""
import sys, os, json, glob
sys.path.insert(0, os.path.expanduser('~/forge/water_index')); import water_24ms as W
C = os.path.expanduser('~/forge/water_index/data/cache/hdb_model'); os.makedirs(C, exist_ok=True)
def model(key, mrid, t1, t2):
    f = os.path.join(C, '%s_%s.json' % (key, mrid))
    if os.path.exists(f): return json.load(open(f))
    try: v = W.hdb_model(key, mrid, t1 + '-01T00:00', t2 + '-01T00:00')
    except Exception as e: v = {'_error': repr(e)}
    json.dump(v, open(f, 'w')); return v
files = sys.argv[1:]; tot = dict(match=0, diff=0, text_none=0, hdb_none=0); per = []
for f in files:
    r = W.read_text(f)
    if not r['mrids']: continue
    mrid = r['mrids'][0]
    for key in ('mead', 'powell'):
        tv = W.pick(r, key)
        if not tv: per.append((os.path.basename(f), key, mrid, 'no table')); continue
        ms = sorted(tv); hv = model(key, mrid, ms[0], ms[-1])
        if '_error' in hv: per.append((os.path.basename(f), key, mrid, hv['_error'][:80])); continue
        m = d = tn = hn = 0; diffs = []
        for mo in ms:
            a = tv[mo]; b = hv.get(mo)
            if a is None: tn += 1; continue
            if b is None: hn += 1; continue
            if abs(a - b) <= 0.0051: m += 1
            else: d += 1; diffs.append((mo, a, b))
        tot['match'] += m; tot['diff'] += d; tot['text_none'] += tn; tot['hdb_none'] += hn
        per.append((os.path.basename(f), key, mrid, 'months %d match %d diff %d text_none %d hdb_none %d %s' % (len(ms), m, d, tn, hn, diffs[:3])))
for p in per: print(*p)
print('TOTAL', tot)
