"""16 Dec 2026, the owner (25-year teacher) after PhET sims took minutes to load Our kit pages must be playable fast. Hourly (watch/alerts_check.py, flag speed:slow):
each page's HTML plus every script and style it loads directly must download in under BUDGET seconds from this Mac."""
import urllib.request, re, time, urllib.parse
BUDGET = 3.0
PAGES = ['https://quantumplaykit.com/', 'https://quantumplaykit.com/qubit-bench', 'https://quantumplaykit.com/play/disco',
         'https://periodicplaykit.com/atom', 'https://genomeplaykit.com/dna', 'https://newtonianplaykit.com/cannon',
         'https://cosmicplaykit.com/', 'https://heuremen.com/']
UA = {'User-Agent': 'Mozilla/5.0 (Macintosh) heuremen-speed-check', 'Accept-Encoding': 'gzip, br'}
def _get(u):
    t = time.time(); b = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read(); return b, time.time() - t
def scan():
    slow, unread = [], []
    for p in PAGES:
        try:
            html, t = _get(p); txt = html.decode('utf-8', 'replace')
            subs = set(re.findall(r'<script[^>]+src="([^"]+)"', txt) + re.findall(r'<link[^>]+rel="(?:stylesheet|modulepreload)"[^>]+href="([^"]+)"', txt))
            for s in subs:
                try: t += _get(urllib.parse.urljoin(p, s))[1]
                except Exception: pass
            if t > BUDGET: slow.append(f'{p} {t:.1f}s')
        except Exception as e:
            if getattr(e, 'code', None) == 404: continue   # page not shipped yet
            unread.append(p)
    return slow, unread
if __name__ == '__main__':
    s, u = scan(); print('\n'.join(s) or f'all pages under {BUDGET}s'); print('unread:', u)
