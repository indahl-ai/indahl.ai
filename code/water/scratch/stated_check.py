"""Stated side only, before any comparison: parse every downloaded report (cached like water_tick), check printed MRIDs against HDB, run known-good 1 and 2."""
import os, sys, json, hashlib, collections as C
H = os.path.expanduser('~/forge/water_index'); sys.path.insert(0, H); os.chdir(H)
import water_24ms as W
PARSER = hashlib.sha256(open('water_24ms.py', 'rb').read()).hexdigest()[:12]
reports = [r for r in W.catalog(refresh=False) if r.get('parsed')]
def parsed(r):
    f = os.path.join('data/raw/24ms', r['file']); c = os.path.join('data/cache/parsed', r['file'] + '.json')
    if not os.path.exists(f): return None
    sz = os.path.getsize(f)
    if os.path.exists(c):
        v = json.load(open(c))
        if v.get('size') == sz and v.get('parser') == PARSER: return v
    try: v = W.read_text(f)
    except Exception as e: v = {'error': repr(e)[:200], 'mrids': [], 'pages': {}, 'mead': {}, 'powell': {}}
    v['size'] = sz; v['parser'] = PARSER; v['sha256'] = hashlib.sha256(open(f, 'rb').read()).hexdigest(); json.dump(v, open(c, 'w')); return v
def model(key, mrid, t1, t2):
    c = os.path.join('data/cache/hdb_model', '%s_%s.json' % (key, mrid))
    if os.path.exists(c): return json.load(open(c))
    try: v = W.hdb_model(key, mrid, t1 + '-01T00:00', t2 + '-01T00:00')
    except Exception as e: return {'_error': repr(e)[:160]}
    json.dump(v, open(c, 'w')); return v
kinds = C.Counter(); onedig = []
st = C.Counter(); notab = []; hdbdiff = []; unread = C.Counter(); perfile = {}
for r in reports:
    p = parsed(r)
    if p is None: st['missing'] += 1; continue
    mrid = p['mrids'][0] if p.get('mrids') else None; st['with_mrid' if mrid else 'no_mrid'] += 1
    for key in ('mead', 'powell'):
        tv = W.pick(p, key)
        if not tv: notab.append((r['file'], key)); continue
        n_none = sum(1 for v in tv.values() if v is None); src = 'text'
        if mrid:
            ms = sorted(tv); hv = model(key, mrid, ms[0], ms[-1])
            if '_error' not in hv:
                both = [mo for mo in ms if tv[mo] is not None and mo in hv]; diff = [mo for mo in both if abs(tv[mo] - hv[mo]) > 0.0051]
                for mo in both:
                    a = '%.2f' % tv[mo]; b = '%.2f' % hv[mo]
                    if abs(tv[mo] - hv[mo]) <= 0.0151: kinds['equal_or_rounding'] += 1
                    elif len(a) == len(b) and sum(x != y for x, y in zip(a, b)) == 1: kinds['one_digit'] += 1; onedig.append((r['file'], key, mo, a, b))
                    else: kinds['other'] += 1
                if both and not diff: src = 'hdb'
                elif diff: hdbdiff.append((r['file'], key, mrid, len(both), len(diff), [(mo, tv[mo], hv[mo]) for mo in diff[:2]]))
                else: hdbdiff.append((r['file'], key, mrid, 0, 0, 'no common months'))
            else: hdbdiff.append((r['file'], key, mrid, 'error', hv['_error'][:60]))
        st['%s_%s' % (key, src)] += 1
        # unreadable values that matter: lead >= 0 and the source is text
        if src == 'text': unread[key] += sum(1 for mo, v in tv.items() if v is None and mo >= r['issue'])
print(dict(st)); print('no table:', notab[:20], len(notab)); print('unreadable lead>=0 values on the text path:', dict(unread))
print('HDB runs not used:', len(hdbdiff))
for h in hdbdiff[:40]: print('  ', h)

print('text vs HDB per month:', dict(kinds)); print('one-digit examples:', onedig[:25])
