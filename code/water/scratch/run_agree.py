"""Per run: how printed values and HDB values disagree (stated side only)."""
import os, sys, json, hashlib, collections as C
H = os.path.expanduser('~/forge/water_index'); sys.path.insert(0, H); os.chdir(H)
import water_24ms as W
PARSER = hashlib.sha256(open('water_24ms.py', 'rb').read()).hexdigest()[:12]
def kind(a, b):
    if abs(a - b) <= 0.0151: return 'equal'
    sa, sb = '%.2f' % a, '%.2f' % b
    if len(sa) == len(sb):
        pos = [i for i, (x, y) in enumerate(zip(sa, sb)) if x != y]
        if len(pos) == 1: return 'one_int' if pos[0] < sa.index('.') else 'one_dec'
        if len(pos) == 2: return 'two'
    return 'other'
rows = []
for r in [r for r in W.catalog(refresh=False) if r.get('parsed')]:
    c = os.path.join('data/cache/parsed', r['file'] + '.json'); p = json.load(open(c))
    if p.get('parser') != PARSER or not p.get('mrids'): continue
    for key in ('mead', 'powell'):
        f = os.path.join('data/cache/hdb_model', '%s_%s.json' % (key, p['mrids'][0]))
        if not os.path.exists(f): continue
        hv = json.load(open(f)); tv = W.pick(p, key)
        if '_error' in hv or not tv: continue
        both = [mo for mo in sorted(tv) if tv[mo] is not None and mo in hv]
        k = C.Counter(kind(tv[mo], hv[mo]) for mo in both)
        if sum(v for kk, v in k.items() if kk != 'equal'): rows.append((r['file'], key, len(both), dict(k), [(mo, tv[mo], round(hv[mo], 2)) for mo in both if kind(tv[mo], hv[mo]) != 'equal'][:4]))
for x in rows: print(x)
print(len(rows))
