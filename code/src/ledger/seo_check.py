"""16 Dec 2026, the owner.
That day quantum-forest.org blocked every crawler (robots 'Disallow: /' plus an x-robots-tag noindex left from its internal-map days)
and the four kit domains carried noindex. Nobody saw it, because nothing checked. Hourly (watch/alerts_check.py, flag seo:hidden):
every public home page must be indexable for search engines and its robots.txt must not shut out all crawlers."""
import urllib.request, re
PUBLIC = ['heuremen.com', 'quantumplaykit.com', 'cosmicplaykit.com', 'periodicplaykit.com', 'newtonianplaykit.com', 'genomeplaykit.com',
          'heuremen.org', 'indahl.ai', 'quantumidleaudit.com', 'quantum-forest.org', 'quantumqubitforecast.com']
def _get(u):
    r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 heuremen-seo-check'}), timeout=30)
    return r.read().decode('utf-8', 'replace'), {k.lower(): v for k, v in r.headers.items()}
def star_blocked(robots):
    # True when the "User-agent: *" group says "Disallow: /" (the whole site), which hides it from every search engine
    grp, out = False, False
    for line in robots.splitlines():
        l = line.split('#')[0].strip()
        if not l: continue
        if l.lower().startswith('user-agent:'): grp = l.split(':', 1)[1].strip() == '*'
        elif grp and re.fullmatch(r'disallow:\s*/', l, re.I): out = True
    return out
def scan():
    bad, unread = [], []
    for s in PUBLIC:
        try:
            body, hd = _get(f'https://{s}/')
            if 'noindex' in hd.get('x-robots-tag', '').lower(): bad.append(f'{s}: noindex header')
            if re.search(r'<meta[^>]+name=["\']robots["\'][^>]+noindex', body, re.I): bad.append(f'{s}: noindex meta')
            rb, _ = _get(f'https://{s}/robots.txt')
            if star_blocked(rb): bad.append(f'{s}: robots.txt blocks all crawlers')
        except Exception: unread.append(s)
    return bad, unread
if __name__ == '__main__':
    b, u = scan(); print('\n'.join(b) or 'all public homes indexable'); print('unread:', u)
