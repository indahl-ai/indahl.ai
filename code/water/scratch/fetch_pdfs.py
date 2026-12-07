"""Download every 24-Month Study report that RISE lists (keyless public files), 4 at a time, skipping files already present."""
import os, sys, urllib.request, concurrent.futures as F, time
D = os.path.expanduser('~/forge/water_index/data/raw/24ms'); os.makedirs(D, exist_ok=True)
UA = 'heuremen-water/0.1 (+https://indahl.ai/water)'
urls = [u.strip() for u in open(os.path.expanduser('~/forge/water_index/scratch/pdf_urls.txt')) if u.strip()]
def get(u):
    f = os.path.join(D, os.path.basename(u))
    if os.path.exists(f) and os.path.getsize(f) > 0: return (u, 'kept', os.path.getsize(f))
    for a in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA}), timeout=300) as r: b = r.read()
            open(f + '.part', 'wb').write(b); os.replace(f + '.part', f); return (u, 'got', len(b))
        except Exception as e:
            err = repr(e); time.sleep(3 * (a + 1))
    return (u, 'FAILED ' + err, 0)
with F.ThreadPoolExecutor(4) as ex:
    res = list(ex.map(get, urls))
bad = [r for r in res if r[1].startswith('FAILED')]
print('files', len(res), 'got', sum(1 for r in res if r[1] == 'got'), 'kept', sum(1 for r in res if r[1] == 'kept'), 'failed', len(bad), 'bytes', sum(r[2] for r in res))
for r in bad: print(r)
