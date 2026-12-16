"""16 Dec 2026, the owner
Our superseded Zenodo versions and the version that replaces each. Every live page we own is scanned hourly
(watch/alerts_check.py, flag doi:superseded); an old DOI on any of them raises an alert naming page, old and new.
When a new Zenodo version is published, add its predecessor here the same day."""
import urllib.request
SUPERSEDED = {
    '23843468': '24879355',   # kick paper (A Readout's Kick Is a Turn): v1 had a placeholder description and no PDF; v2 has both
}
PAGES = ['https://heuremen.com', 'https://heuremen.org', 'https://heuremen.org/darkwave', 'https://indahl.ai', 'https://indahl.ai/darkwave',
         'https://quantumidleaudit.com', 'https://quantumplaykit.com', 'https://quantumplaykit.com/about',
         'https://quantumplaykit.com/faq', 'https://quantum-forest.org']
def scan():
    hits, unread = [], []
    for u in PAGES:
        try: t = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'heuremen-doi-check'}), timeout=30).read().decode('utf-8', 'replace')
        except Exception as e: unread.append(u); continue
        hits += ['%s carries zenodo.%s (use %s)' % (u, old, new) for old, new in SUPERSEDED.items() if 'zenodo.' + old in t]
    return hits, unread
if __name__ == '__main__':
    h, u = scan(); print('\n'.join(h) or 'no superseded DOIs on live pages'); print('unread:', u)
