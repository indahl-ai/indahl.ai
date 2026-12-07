#!/usr/bin/env python3
"""linkstate.py: what one listed address delivers today. Shared instrument for the LINKROT broader samples (PLAN.md Addendum 3).

Standard library only. Every request carries the User-Agent below and never an email address. One request at a time per host,
at least 1.2 seconds apart. One request at a time to the Wayback Machine, at least 1.1 seconds apart, with a 60 second back-off on
429 or 503. robots.txt is read (RFC 9309) and obeyed before any page is requested.

The stated side is the address as listed. The delivered side is what answers today. Each address gets exactly one state, decided
in this order (the first rule that applies is the state):
  NOTHING_RETURNED      our checker failed: both resolver services unreachable, the system resolver failing where DNS over HTTPS
                        answered, an IPv6-only host read from a seat with no IPv6 route, the Wayback Machine unreachable when a
                        live page needed its baseline, or an error we did not anticipate. Retried on the next run. Never rot.
  DEAD_DNS              the host name has no address: NXDOMAIN, no A or AAAA record, or SERVFAIL from both resolver services.
  PARKED_OR_FOR_SALE    the parking detector fires (park_signals below): a parking or marketplace name server, a redirect through
                        a parking or marketplace host, or a parking or sale marker in a page that answered 2xx.
  ROBOTS_DISALLOWED     the host's robots.txt disallows our reader for this path, or robots.txt answered 5xx (RFC 9309 asks
                        readers to treat that as disallow). The page is not requested.
  REDIRECTED_ELSEWHERE  the listed address answers with redirects that end on a different registered domain (ICANN section of
                        the Public Suffix List), whatever answers there.
  DEAD_CONNECT          the host name resolves but no HTTP answer comes back: connection refused, reset, closed without a
                        response, host unreachable, or a TLS handshake that fails even without certificate checks.
  TIMEOUT               no answer within 20 seconds for a step, or 45 seconds for the whole page.
  DEAD_HTTP             the host answers HTTP on its own registered domain but the final answer is not a 2xx page: a 4xx or 5xx status, a redirect loop or
                        more than 10 redirects, or any other non-2xx final status.
  LIVE_NO_BASELINE      a 2xx page on the same registered domain, and the Wayback Machine holds no 200 capture of the address.
  LIVE_SAME             a 2xx page on the same registered domain that matches the earliest 200 capture: identical bytes, or text
                        similarity at least 0.80 (similarity below).
  LIVE_CHANGED          a 2xx page on the same registered domain that does not match the earliest 200 capture.

Similarity: visible text (scripts, styles and comments removed, tags stripped, entities decoded, lower case), word tokens, the set
of consecutive 3-token shingles, Jaccard index. If either side has fewer than 20 tokens, the same measure runs on the markup
tokens instead (tags kept). Non-text content types are compared by digest only.
Years since the last change: the first capture of the newest distinct version the Wayback Machine holds (collapse on digest).
For an address that answers today, the value is given only when today's bytes equal that version; otherwise it reads
"changed since the archive's newest version". The Last-Modified header is recorded beside it when the server sends one.
"""
import os, re, ssl, json, time, gzip, zlib, socket, base64, hashlib, threading, html, ipaddress
import urllib.request, urllib.error, urllib.parse, http.client, http.cookiejar

UA = 'HeuremenLLC-linkrot/1.0 (https://indahl.ai)'
TOKEN = 'heuremenllc-linkrot'          # robots.txt product token (RFC 9309, case-insensitive)
STEP_TIMEOUT = 20
PAGE_DEADLINE = 45
MAX_BYTES = 2_000_000
MAX_HOPS = 10
ROBOTS_HOPS = 5
HOST_GAP = 1.2
ARCHIVE_GAP = 2.0
ARCHIVE_PAUSE = 600      # after a refused connection, ask the archive nothing for ten minutes
SAME_AT = 0.80
SENSITIVITY = (0.50, 0.95)
STATES = ('LIVE_SAME', 'LIVE_CHANGED', 'LIVE_NO_BASELINE', 'REDIRECTED_ELSEWHERE', 'PARKED_OR_FOR_SALE', 'ROBOTS_DISALLOWED',
          'DEAD_DNS', 'DEAD_CONNECT', 'DEAD_HTTP', 'TIMEOUT', 'NOTHING_RETURNED')
H = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(os.path.dirname(H), 'data', 'early')

# ---------------------------------------------------------------- registered domain (Public Suffix List, ICANN section only)
_PSL = None
def _psl():
    global _PSL
    if _PSL is not None: return _PSL
    p = os.path.join(DATA, 'public_suffix_list.dat')
    if not os.path.exists(p) or time.time() - os.path.getmtime(p) > 30 * 86400:
        os.makedirs(DATA, exist_ok=True)
        raw = urllib.request.urlopen(urllib.request.Request('https://publicsuffix.org/list/public_suffix_list.dat', headers={'User-Agent': UA}), timeout=60).read()
        open(p + '.tmp', 'wb').write(raw); os.replace(p + '.tmp', p)
    rules, wild, exc, on = set(), set(), set(), False
    for line in open(p, encoding='utf-8'):
        line = line.strip()
        if line.startswith('// ===BEGIN ICANN DOMAINS==='): on = True; continue
        if line.startswith('// ===END ICANN DOMAINS==='): break
        if not on or not line or line.startswith('//'): continue
        r = line.split()[0].lower().encode('idna').decode() if not line.isascii() else line.split()[0].lower()
        if r.startswith('!'): exc.add(r[1:])
        elif r.startswith('*.'): wild.add(r[2:])
        else: rules.add(r)
    _PSL = (rules, wild, exc); return _PSL

def is_ip(host):
    try: ipaddress.ip_address(host.strip('[]')); return True
    except ValueError: return False

def regdom(host):
    """Registered domain of a host name (public suffix plus one label). An IP literal is its own registered domain."""
    host = (host or '').lower().rstrip('.').split(':')[0]
    if not host or is_ip(host): return host
    try: host = host.encode('idna').decode() if not host.isascii() else host
    except Exception: pass
    rules, wild, exc = _psl(); labels = host.split('.'); best = 1
    for i in range(len(labels)):
        cand = '.'.join(labels[i:]); n = len(labels) - i
        if cand in exc: best = max(best, n - 1); break
        if cand in rules: best = max(best, n)
        if i + 1 < len(labels) and '.'.join(labels[i + 1:]) in wild: best = max(best, n)
    if best >= len(labels): return host
    return '.'.join(labels[-(best + 1):])

# ---------------------------------------------------------------- DNS over HTTPS
DOH = ('https://cloudflare-dns.com/dns-query', 'https://dns.google/resolve')
_HAS_V6 = None
def has_v6():
    global _HAS_V6
    if _HAS_V6 is None:
        try: s = socket.create_connection(('2606:4700:4700::1111', 443), timeout=5); s.close(); _HAS_V6 = True
        except OSError: _HAS_V6 = False
    return _HAS_V6

def doh(name, rtype):
    """One DNS question over HTTPS. Returns (status, answers) or None when both services fail twice."""
    for attempt in range(2):
        for base in DOH:
            try:
                q = base + '?' + urllib.parse.urlencode({'name': name, 'type': rtype})
                d = json.loads(urllib.request.urlopen(urllib.request.Request(q, headers={'accept': 'application/dns-json', 'User-Agent': UA}), timeout=10).read())
                return d.get('Status'), d.get('Answer') or []
            except Exception:
                continue
        time.sleep(1.5)
    return None

def dns_read(host):
    """('ok'|'dead'|'fail'|'v6only', detail). A=1, AAAA=28, CNAME=5."""
    if is_ip(host): return ('ok', {'ip_literal': True})
    a = doh(host, 'A')
    if a is None: return ('fail', {'why': 'resolver services unreachable'})
    st, ans = a
    if st == 2:   # SERVFAIL: ask once more after a pause, on both services
        time.sleep(2); a2 = doh(host, 'A')
        if a2 is None: return ('fail', {'why': 'resolver services unreachable'})
        st, ans = a2
    v4 = [x['data'] for x in ans if x.get('type') == 1]
    if v4: return ('ok', {'a': v4[:4]})
    if st == 3: return ('dead', {'rcode': 'NXDOMAIN'})
    if st == 2: return ('dead', {'rcode': 'SERVFAIL'})
    if st not in (0, 3):
        return ('dead', {'rcode': 'status %s' % st})
    q6 = doh(host, 'AAAA')
    if q6 is None: return ('fail', {'why': 'resolver services unreachable'})
    v6 = [x['data'] for x in q6[1] if x.get('type') == 28]
    if v6: return ('ok', {'aaaa': v6[:4]}) if has_v6() else ('v6only', {'aaaa': v6[:4]})
    return ('dead', {'rcode': 'NOERROR, no address'})

_NS = {}
def ns_names(domain):
    if domain in _NS: return _NS[domain]
    r = doh(domain, 'NS'); out = None
    if r is not None: out = sorted({x['data'].rstrip('.').lower() for x in r[1] if x.get('type') == 2})
    _NS[domain] = out; return out

# ---------------------------------------------------------------- parking and sale detector (fixed before any link was checked)
PARK_NS = ('sedoparking.com', 'parkingcrew.net', 'bodis.com', 'above.com', 'afternic.com', 'dan.com', 'uniregistrymarket.link',
           'parklogic.com', 'fabulous.com', 'voodoo.com', 'rookdns.com', 'dsredirection.com', 'smartname.com', 'namefind.com',
           'hugedomains.com', 'undeveloped.com', 'dns-parking.com', 'cashparking.com', 'ztomy.com', 'internettraffic.com',
           'trafficz.com', 'pendingrenewaldeletion.com', 'renewyourname.net')
PARK_HOSTS = ('sedo.com', 'sedoparking.com', 'afternic.com', 'dan.com', 'hugedomains.com', 'undeveloped.com', 'buydomains.com',
              'brandbucket.com', 'atom.com', 'squadhelp.com', 'domainmarket.com', 'efty.com', 'uniregistry.com',
              'uniregistrymarket.link', 'parkingcrew.net', 'bodis.com', 'above.com', 'parklogic.com', 'domainnamesales.com',
              'perfectdomain.com', 'saw.com', 'domainagents.com', 'namefind.com', 'smartname.com', 'voodoo.com', 'dsredirection.com',
              'rookdns.com', 'fabulous.com', 'ztomy.com', 'internettraffic.com', 'trafficz.com', 'dns-parking.com',
              'pendingrenewaldeletion.com', 'renewyourname.net', 'cashparking.com')
PARK_PATH_HOSTS = {'godaddy.com': ('/domainsearch', 'forsale', '/domain-value', 'domainfind', '/domains/searchresults'),
                   'namecheap.com': ('/domains/marketplace', '/market/'), 'dynadot.com': ('/market',), 'porkbun.com': ('/market',),
                   'sav.com': ('/domain',), 'epik.com': ('/domain',), 'spaceship.com': ('/domain',), 'flippa.com': ('/domain',)}
PARK_PHRASES = ('this domain is for sale', 'this domain may be for sale', 'domain name is for sale', 'domain is for sale',
                'buy this domain', 'make an offer on this domain', 'inquire about this domain', 'this domain is available for sale',
                'is available for purchase', 'purchase this domain', 'get this domain', 'own this domain', 'acquire this domain',
                'this domain is parked', 'this domain has been parked', 'parked free, courtesy of godaddy', 'parked courtesy of',
                'this web page is parked', 'this webpage is parked', 'this page is parked', 'domain parking', 'parked domain',
                'is parked with', 'this domain has expired', 'domain has expired', 'this domain name has expired', 'expired domain',
                'renew this domain', 'pending renewal', 'pending deletion', 'future home of something quite cool',
                'this domain is registered at', 'this domain was registered at', 'is registered at namecheap',
                'this domain is registered, but may still be available', 'registered with gandi', 'registered at gandi')
PARK_PHRASE_MAX_WORDS = 1000
PARK_ASSET_CTX = re.compile(r'(?:src|href|action|location(?:\.href)?)\s*=\s*["\']?[^"\'>\s]{0,200}?(?<![\w-])(sedoparking\.com|parkingcrew\.net|bodis\.com|'
                            r'parklogic\.com|dns-parking\.com|afternic\.com|dan\.com|hugedomains\.com|undeveloped\.com|uniregistry\.com|above\.com)', re.I)

def park_signals(listed_host, ns, hop_urls, final_status, body_lower, words):
    """Names of the detector signals that fire. Any signal makes the state PARKED_OR_FOR_SALE."""
    sig = []
    rd = regdom(listed_host)
    for n in ns or []:
        for s in PARK_NS:
            if n == s or n.endswith('.' + s): sig.append('ns:' + s)
    for u in hop_urls:
        p = urllib.parse.urlsplit(u); h = (p.hostname or '').lower(); hr = regdom(h); path = (p.path or '') + ('?' + p.query if p.query else '')
        if hr in PARK_HOSTS and hr != rd: sig.append('host:' + hr)
        if hr in PARK_PATH_HOSTS and hr != rd and any(k in path.lower() for k in PARK_PATH_HOSTS[hr]): sig.append('host:' + hr + path[:40])
        if rd and re.match(r'^ww\d+\.' + re.escape(rd) + r'$', h): sig.append('ww-redirect')
        if hr == rd and p.path.rstrip('/').lower() == '/lander': sig.append('lander-path')
    if body_lower is not None and final_status and 200 <= final_status < 300:
        if words < PARK_PHRASE_MAX_WORDS:
            for ph in PARK_PHRASES:
                if ph in body_lower: sig.append('text:' + ph)
        if 'adsense/domains/caf.js' in body_lower: sig.append('asset:caf.js')
        for m in PARK_ASSET_CTX.finditer(body_lower[:400000]):
            if regdom(m.group(1)) != rd: sig.append('asset:' + m.group(1).lower())
    return sorted(set(sig))

# ---------------------------------------------------------------- HTTP with a recorded redirect chain
_hostlocks = {}; _hostlast = {}; _hl = threading.Lock()
def _hostlock(h):
    with _hl:
        if h not in _hostlocks: _hostlocks[h] = threading.Lock()
        return _hostlocks[h]

def _ctx(strict):
    if strict: return ssl.create_default_context()
    c = ssl.create_default_context(); c.check_hostname = False; c.verify_mode = ssl.CERT_NONE
    try: c.set_ciphers('DEFAULT:@SECLEVEL=0')
    except ssl.SSLError: pass
    try: c.minimum_version = ssl.TLSVersion.TLSv1
    except (ValueError, AttributeError): pass
    return c

class _Rec(urllib.request.HTTPRedirectHandler):
    max_redirections = MAX_HOPS
    def __init__(self, chain, hops): super().__init__(); self.chain = chain; self.max_redirections = hops
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        self.chain.append([req.full_url, code, newurl])
        return super().redirect_request(req, fp, code, msg, headers, newurl)

def _decode_body(raw, enc):
    enc = (enc or '').lower()
    try:
        if 'gzip' in enc: return zlib.decompressobj(16 + zlib.MAX_WBITS).decompress(raw, MAX_BYTES)
        if 'deflate' in enc:
            try: return zlib.decompressobj().decompress(raw, MAX_BYTES)
            except zlib.error: return zlib.decompressobj(-zlib.MAX_WBITS).decompress(raw, MAX_BYTES)
    except Exception: return raw
    return raw

def fetch(url, hops=MAX_HOPS, max_bytes=MAX_BYTES, accept='text/html,text/plain;q=0.9,*/*;q=0.8'):
    """One GET with redirects recorded. Returns dict(kind, status, final, chain, headers, body, truncated, tls_invalid, err).
    kind: 'http' (an HTTP answer came back), 'connect', 'timeout', 'resolver', 'loop', 'other'."""
    host = (urllib.parse.urlsplit(url).hostname or '').lower()
    out = dict(kind=None, status=None, final=url, chain=[], headers={}, body=b'', truncated=False, tls_invalid=False, err=None)
    with _hostlock(host):
        wait = HOST_GAP - (time.time() - _hostlast.get(host, 0))
        if wait > 0: time.sleep(wait)
        try:
            for strict in (True, False):
                chain = []
                op = urllib.request.build_opener(_Rec(chain, hops), urllib.request.HTTPSHandler(context=_ctx(strict)), urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
                req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': accept, 'Accept-Encoding': 'gzip, deflate'})
                t0 = time.time()
                try:
                    try: r = op.open(req, timeout=STEP_TIMEOUT)
                    except urllib.error.HTTPError as e: r = e
                    status = getattr(r, 'status', None) or getattr(r, 'code', None)
                    hdr = dict((k.lower(), v) for k, v in (r.headers.items() if r.headers else []))
                    buf = bytearray()
                    try:
                        while len(buf) <= max_bytes:
                            if time.time() - t0 > PAGE_DEADLINE: out['truncated'] = True; out['err'] = 'page deadline'; break
                            ch = r.read(65536)
                            if not ch: break
                            buf += ch
                        if len(buf) > max_bytes: out['truncated'] = True; buf = buf[:max_bytes]
                    except (http.client.IncompleteRead, ConnectionResetError, socket.timeout, TimeoutError, ssl.SSLError, OSError) as e:
                        out['truncated'] = True; out['err'] = 'body: ' + type(e).__name__
                    out.update(kind='http', status=status, final=r.geturl(), chain=chain, headers=hdr,
                               body=_decode_body(bytes(buf), hdr.get('content-encoding')), tls_invalid=not strict)
                    if 300 <= (status or 0) < 400: out['kind'] = 'loop'; out['err'] = 'final status %s' % status
                    return out
                except urllib.error.HTTPError as e:   # urllib raises redirect loops and refused redirect targets as HTTPError
                    out.update(kind='loop', status=e.code, final=e.geturl() or url, chain=chain, err=str(e)[:120]); return out
                except urllib.error.URLError as e:
                    rsn = e.reason
                    if isinstance(rsn, ssl.SSLError) and strict: continue      # certificate or handshake: once more without checks
                    if isinstance(rsn, socket.gaierror): out.update(kind='resolver', err='system resolver: %s' % rsn, chain=chain); return out
                    if isinstance(rsn, (socket.timeout, TimeoutError)) or 'timed out' in str(rsn): out.update(kind='timeout', err=str(rsn)[:120], chain=chain); return out
                    if isinstance(rsn, ssl.SSLError): out.update(kind='connect', err='tls: ' + str(rsn)[:100], chain=chain); return out
                    if isinstance(rsn, (ConnectionRefusedError, ConnectionResetError, ConnectionAbortedError, BrokenPipeError)) or isinstance(rsn, OSError):
                        out.update(kind='connect', err=type(rsn).__name__ + ': ' + str(rsn)[:100], chain=chain); return out
                    out.update(kind='other', err='urlerror: ' + str(rsn)[:120], chain=chain); return out
                except ssl.SSLError as e:
                    if strict: continue
                    out.update(kind='connect', err='tls: ' + str(e)[:100], chain=chain); return out
                except (socket.timeout, TimeoutError) as e:
                    out.update(kind='timeout', err='timeout', chain=chain); return out
                except (http.client.RemoteDisconnected, http.client.BadStatusLine, ConnectionResetError, ConnectionRefusedError, ConnectionAbortedError, BrokenPipeError) as e:
                    out.update(kind='connect', err=type(e).__name__, chain=chain); return out
                except (http.client.InvalidURL, ValueError, UnicodeError) as e:
                    out.update(kind='loop', err='redirect to an address we cannot request: ' + type(e).__name__, chain=chain); return out
            out.update(kind='connect', err='tls handshake failed with and without checks'); return out
        except Exception as e:
            out.update(kind='other', err='unexpected: ' + type(e).__name__ + ': ' + str(e)[:100]); return out
        finally:
            _hostlast[host] = time.time()

# ---------------------------------------------------------------- robots.txt (RFC 9309, own parser: Python's robotparser lacks * and $)
def parse_robots(text):
    groups, agents, rules = [], [], None
    for raw in text.splitlines():
        line = raw.split('#', 1)[0].strip()
        if ':' not in line: continue
        k, v = line.split(':', 1); k = k.strip().lower(); v = v.strip()
        if k in ('user-agent', 'useragent'):
            if rules is not None: groups.append((agents, rules)); agents, rules = [], None
            agents.append(v.split('/')[0].strip().lower())
        elif k in ('allow', 'disallow'):
            if not agents: continue
            if rules is None: rules = []
            if v: rules.append((k == 'allow', v))
    if agents: groups.append((agents, rules or []))
    return groups

def _pat(p):
    anchored = p.endswith('$'); p = p[:-1] if anchored else p
    return re.compile(''.join('.*' if c == '*' else re.escape(c) for c in p) + (r'\Z' if anchored else ''))

def robots_allows(groups, path):
    if path == '/robots.txt': return True
    mine = [r for a, r in groups if TOKEN in a]
    if not mine: mine = [r for a, r in groups if '*' in a]
    best = None
    for allow, pat in (x for r in mine for x in r):
        try: hit = _pat(pat).match(path)
        except re.error: continue
        if hit:
            L = len(pat)
            if best is None or L > best[0] or (L == best[0] and allow): best = (L, allow)
    return True if best is None else best[1]

_robots = {}; _rl = threading.Lock()
def robots_for(scheme, netloc):
    """Cached per scheme, host and port for one run. Returns dict(kind, allow_fn or None, status, chain, err, disallow_all_5xx)."""
    key = (scheme, netloc.lower())
    with _rl:
        if key in _robots: return _robots[key]
    f = fetch('%s://%s/robots.txt' % key, hops=ROBOTS_HOPS, max_bytes=500_000, accept='text/plain,*/*;q=0.5')
    res = dict(kind=f['kind'], status=f['status'], chain=[c[0] for c in f['chain']] + [f['final']], err=f['err'], groups=None, five=False)
    if f['kind'] == 'http' and f['status'] and 200 <= f['status'] < 300:
        try: res['groups'] = parse_robots(f['body'].decode('utf-8', 'replace'))
        except Exception: res['groups'] = []
    elif f['kind'] == 'http' and f['status'] and f['status'] >= 500: res['five'] = True
    elif f['kind'] == 'loop': res['kind'] = 'http'      # RFC 9309: past the redirect limit, robots.txt counts as unavailable (allow)
    with _rl: _robots[key] = res
    return res

# ---------------------------------------------------------------- Wayback Machine
class ArchiveError(Exception):
    def __init__(self, msg, code=None): super().__init__(msg); self.code = code
_al = threading.Lock(); _alast = [0.0]; _adown = [0.0]; _aconn = [None]
def archive_down(): return time.time() < _adown[0]

def _keepalive_get(url, max_bytes, timeout):
    """GET on one persistent connection to web.archive.org (fewer new connections), following redirects inside the archive."""
    for hop in range(6):
        p = urllib.parse.urlsplit(url)
        if p.hostname != 'web.archive.org':
            r = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=timeout)
            return r.status, r.read(max_bytes + 1), dict((k.lower(), v) for k, v in r.headers.items())
        for attempt in range(2):
            if _aconn[0] is None: _aconn[0] = http.client.HTTPSConnection('web.archive.org', timeout=timeout)
            try:
                _aconn[0].request('GET', (p.path or '/') + ('?' + p.query if p.query else ''), headers={'User-Agent': UA, 'Connection': 'keep-alive'})
                r = _aconn[0].getresponse(); body = r.read(); hdr = dict((k.lower(), v) for k, v in r.getheaders()); break
            except (http.client.RemoteDisconnected, http.client.CannotSendRequest, http.client.ResponseNotReady, BrokenPipeError, ConnectionResetError, ssl.SSLError):
                try: _aconn[0].close()
                except Exception: pass
                _aconn[0] = None
                if attempt: raise
        else: raise ArchiveError('archive connection lost')
        if r.status in (301, 302, 303, 307, 308) and hdr.get('location'):
            url = urllib.parse.urljoin(url, hdr['location']); continue
        return r.status, body[:max_bytes + 1], hdr
    raise ArchiveError('too many redirects inside the archive')
def _archive_get(url, max_bytes=MAX_BYTES, timeout=60):
    """One request at a time, ARCHIVE_GAP apart. A refused connection or a 429 opens the breaker: nothing is asked for ARCHIVE_PAUSE
    seconds and every call in that time fails at once as our own failure, so a rate block is never hammered and never read as data."""
    for attempt in range(2):
        with _al:
            if archive_down(): raise ArchiveError('archive paused after a refused connection')
            wait = ARCHIVE_GAP - (time.time() - _alast[0])
            if wait > 0: time.sleep(wait)
            _alast[0] = time.time()
            try:
                status, buf, hdr = _keepalive_get(url, max_bytes, timeout)
            except ArchiveError: raise
            except urllib.error.HTTPError as e:
                status, buf, hdr = e.code, b'', {}
            except (ConnectionRefusedError, ConnectionResetError) as e:
                _adown[0] = time.time() + ARCHIVE_PAUSE; _aconn[0] = None; raise ArchiveError('archive refused the connection, paused')
            except urllib.error.URLError as e:
                if isinstance(e.reason, (ConnectionRefusedError, ConnectionResetError)) or 'refused' in str(e.reason).lower():
                    _adown[0] = time.time() + ARCHIVE_PAUSE; raise ArchiveError('archive refused the connection, paused')
                time.sleep(5); continue
            except OSError as e:
                if 'refused' in str(e).lower(): _adown[0] = time.time() + ARCHIVE_PAUSE; _aconn[0] = None; raise ArchiveError('archive refused the connection, paused')
                _aconn[0] = None; time.sleep(5); continue
            except Exception as e:
                _aconn[0] = None; time.sleep(5); continue
            if 200 <= status < 300: return buf[:max_bytes], len(buf) > max_bytes, hdr
            if status == 429: _adown[0] = time.time() + ARCHIVE_PAUSE; raise ArchiveError('archive 429, paused', 429)
            if status in (502, 503, 504): time.sleep(20); continue
            raise ArchiveError('http %s' % status, status)
    raise ArchiveError('archive unreachable after 2 tries')

CDX = 'https://web.archive.org/cdx/search/cdx?'
def _cdx(params):
    raw, _, _ = _archive_get(CDX + urllib.parse.urlencode(params), max_bytes=20_000_000, timeout=90)
    txt = raw.decode('utf-8', 'replace').strip()
    if not txt: return []
    try: rows = json.loads(txt)
    except ValueError: raise ArchiveError('cdx answer not json')
    return rows[1:] if rows else []

def earliest_capture(url):
    rows = _cdx({'url': url, 'output': 'json', 'fl': 'timestamp,original,mimetype,digest', 'filter': 'statuscode:200', 'limit': '1'})
    if not rows: return None
    ts, orig, mt, dg = rows[0]; return dict(ts=ts, original=orig, mimetype=mt, digest=dg)

def profile(url):
    """One query: (earliest 200 capture, change points). The first row of a digest-collapsed listing is the earliest 200 capture."""
    rows = _cdx({'url': url, 'output': 'json', 'fl': 'timestamp,original,mimetype,digest', 'filter': 'statuscode:200', 'collapse': 'digest'})
    if not rows: return None, []
    ts, orig, mt, dg = rows[0]
    return dict(ts=ts, original=orig, mimetype=mt, digest=dg), [[r[0], r[3]] for r in rows]

def change_points(url):
    """First capture of each run of identical content (200 captures only), oldest first: [[ts, digest], ...]."""
    return [[r[0], r[1]] for r in _cdx({'url': url, 'output': 'json', 'fl': 'timestamp,digest', 'filter': 'statuscode:200', 'collapse': 'digest'})]

def memento(ts, original):
    raw, trunc, hdr = _archive_get('https://web.archive.org/web/%sid_/%s' % (ts, original))
    return _decode_body(raw, hdr.get('content-encoding')), trunc, hdr.get('content-type', '')

def wb_digest(b): return base64.b32encode(hashlib.sha1(b).digest()).decode()

# ---------------------------------------------------------------- text and similarity
_SCRIPT = re.compile(r'<(script|style|noscript|template)\b.*?</\1\s*>', re.I | re.S)
_COMMENT = re.compile(r'<!--.*?-->', re.S); _TAG = re.compile(r'<[^>]{0,2000}>', re.S); _WS = re.compile(r'\s+')
def charset_of(ctype, raw):
    m = re.search(r'charset=["\']?([\w.:-]+)', ctype or '', re.I) or re.search(rb'<meta[^>]{0,200}charset=["\']?([\w.:-]+)', raw[:4000], re.I)
    if m:
        cs = m.group(1).decode() if isinstance(m.group(1), bytes) else m.group(1)
        try: ''.encode(cs); return cs
        except LookupError: pass
    return 'utf-8'

def to_text(raw, ctype=''):
    s = raw.decode(charset_of(ctype, raw), 'replace')
    t = _TAG.sub(' ', _COMMENT.sub(' ', _SCRIPT.sub(' ', s)))
    return _WS.sub(' ', html.unescape(t)).strip(), s

def title_of(decoded):
    m = re.search(r'<title[^>]*>(.*?)</title>', decoded, re.I | re.S)
    return _WS.sub(' ', html.unescape(m.group(1))).strip()[:200] if m else ''

def _toks(s): return re.findall(r'\w+', s.lower())
def _sh(t): return {' '.join(t[i:i + 3]) for i in range(max(0, len(t) - 2))} if len(t) >= 3 else ({' '.join(t)} if t else set())
def similarity(a_raw, a_ct, b_raw, b_ct):
    """(score, basis). Jaccard of 3-token shingles on visible text, or on markup tokens when either side has under 20 tokens."""
    at, ad = to_text(a_raw, a_ct); bt, bd = to_text(b_raw, b_ct)
    ta, tb = _toks(at), _toks(bt); basis = 'text'
    if len(ta) < 20 or len(tb) < 20:
        ta, tb = _toks(_SCRIPT.sub(' ', ad)), _toks(_SCRIPT.sub(' ', bd)); basis = 'markup'
    A, B = _sh(ta), _sh(tb)
    if not A and not B: return 1.0, basis
    return len(A & B) / len(A | B), basis

def is_textual(ct): ct = (ct or '').lower(); return (not ct) or ct.startswith('text/') or 'html' in ct or 'xml' in ct

# ---------------------------------------------------------------- one address, one state
def _baseline_cache(url): return os.path.join(DATA, 'baseline_cache', hashlib.sha1(url.encode()).hexdigest() + '.json.gz')

def check(url, first='live', history='live', keep_evidence=True, baseline=None):
    """Read one listed address. first: 'all' looks up the first 200 capture for every state, 'live' only where the state needs it.
    history: 'all', 'live' or 'none' for the digest change history. baseline: reuse a stored earliest capture (repeat reads).
    Returns a record with 'state' (one of STATES) and the evidence behind it."""
    t = time.time(); p = urllib.parse.urlsplit(url); host = (p.hostname or '').lower(); rd = regdom(host) if host else ''
    rec = dict(url=url, t=round(t), state=None, why='', host=host, regdom=rd)
    def done(state, why=''):
        rec['state'] = state; rec['why'] = why[:300]; rec['secs'] = round(time.time() - t, 1); return rec
    def dead(state, why=''):   # a state decided without the baseline; archive fields are descriptive here and never change it
        if first == 'all' or history == 'all': _archive_fields(rec, url, history == 'all', None, baseline)
        return done(state, why)
    if p.scheme not in ('http', 'https') or not host: return done('NOTHING_RETURNED', 'not an http address')
    try:
        dk, dd = dns_read(host); rec['dns'] = dk; rec['dns_detail'] = dd
        if dk == 'fail': return done('NOTHING_RETURNED', 'resolver services unreachable')
        if dk == 'v6only': return done('NOTHING_RETURNED', 'IPv6-only host, no IPv6 route from this seat')
        if dk == 'dead': return dead('DEAD_DNS', dd.get('rcode', ''))
        ns = ns_names(rd) if rd and not is_ip(host) else []
        rec['ns'] = ns
        rb = robots_for(p.scheme, p.netloc)
        rec['robots'] = dict(kind=rb['kind'], status=rb['status'], err=rb['err'])
        if rb['kind'] in ('resolver', 'other'): return done('NOTHING_RETURNED', 'robots.txt: ' + (rb['err'] or ''))
        sig = park_signals(host, ns, rb['chain'], None, None, 0); rec['park_signals'] = sig
        if rb['kind'] in ('connect', 'timeout'):
            if sig: return dead('PARKED_OR_FOR_SALE', 'robots.txt step: ' + ', '.join(sig))
            return dead('DEAD_CONNECT' if rb['kind'] == 'connect' else 'TIMEOUT', 'robots.txt: ' + (rb['err'] or ''))
        path = (p.path or '/') + ('?' + p.query if p.query else '')
        if rb['five'] or (rb['groups'] is not None and not robots_allows(rb['groups'], path)):
            if sig: return dead('PARKED_OR_FOR_SALE', ', '.join(sig))
            return dead('ROBOTS_DISALLOWED', ('robots.txt answered %s' % rb['status']) if rb['five'] else 'robots.txt disallows this path')
        f = fetch(url)
        target = f['chain'][-1][2] if f['chain'] else (f['final'] if f['kind'] == 'http' else url)
        target = urllib.parse.urljoin(url, target)
        hop_urls = [url] + [urllib.parse.urljoin(url, c[2]) for c in f['chain']]
        trd = regdom(urllib.parse.urlsplit(target).hostname or '')
        rec.update(status=f['status'], final=target, chain=[[c[0], c[1]] for c in f['chain']][:12], tls_invalid=f['tls_invalid'], fetch_err=f['err'], truncated=f['truncated'])
        body = f['body'] if f['kind'] == 'http' else None
        ct = (f['headers'] or {}).get('content-type', '')
        low, words = None, 0
        if body is not None and is_textual(ct):
            text, decoded = to_text(body, ct); words = len(_toks(text)); low = decoded.lower()
            if keep_evidence: rec['title'] = title_of(decoded); rec['snippet'] = text[:300]
        rec['words'] = words; rec['ctype'] = ct[:80]
        if f['kind'] in ('resolver', 'other') and trd == rd: return done('NOTHING_RETURNED', f['err'] or '')
        sig = park_signals(host, ns, rb['chain'] + hop_urls, f['status'], low, words); rec['park_signals'] = sig
        if sig: return dead('PARKED_OR_FOR_SALE', ', '.join(sig))
        if trd != rd: return dead('REDIRECTED_ELSEWHERE', 'ends on %s (%s)' % (trd, f['status'] if f['kind'] == 'http' else f['kind']))
        if f['kind'] == 'connect': return dead('DEAD_CONNECT', f['err'] or '')
        if f['kind'] == 'timeout': return dead('TIMEOUT', f['err'] or '')
        if f['kind'] == 'loop' or not f['status'] or not (200 <= f['status'] < 300):
            return dead('DEAD_HTTP', f['err'] or 'status %s' % f['status'])
        lm = (f['headers'] or {}).get('last-modified')
        if lm: rec['last_modified'] = lm[:60]
        today_dg = None if f['truncated'] else wb_digest(body)
        rec['digest'] = today_dg
        cp = None
        try:
            if baseline is not None: base = baseline
            elif history in ('live', 'all'):
                try: base, cp = profile(url)
                except ArchiveError as e:
                    if e.code in (403, 451): raise
                    rec['archive_err'] = 'history: %s' % e; base = earliest_capture(url)
            else: base = earliest_capture(url)
        except ArchiveError as e:
            if e.code in (403, 451): base = None; rec['archive_note'] = 'archive refuses this address'
            else: return done('NOTHING_RETURNED', 'archive: %s' % e)
        if base and base.get('ts') is None: base = None   # a stored "no capture" baseline
        rec['first_capture'] = base['ts'] if base else None
        if cp:
            rec['last_change'] = cp[-1][0]; rec['versions'] = len(cp)
            if today_dg is not None: rec['unchanged_since'] = cp[-1][0] if cp[-1][1] == today_dg else None
        if not base: return done('LIVE_NO_BASELINE', 'no 200 capture in the Wayback Machine')
        rec['baseline'] = dict(ts=base['ts'], original=base.get('original'), mimetype=base.get('mimetype'), digest=base.get('digest'))
        if today_dg and today_dg == base.get('digest'):
            rec['similarity'] = 1.0; rec['basis'] = 'digest'; return done('LIVE_SAME', 'bytes equal the earliest capture')
        if not (is_textual(base.get('mimetype')) and is_textual(ct)):
            rec['similarity'] = 0.0; rec['basis'] = 'digest'; return done('LIVE_CHANGED', 'non-text content, digest differs')
        try:
            braw, bct = _load_baseline(url, base)
        except ArchiveError as e:
            if e.code in (403, 404, 410, 451):
                rec['archive_note'] = 'capture listed but not served (%s)' % e.code
                return done('LIVE_NO_BASELINE', 'the earliest capture is listed but the archive does not serve it')
            return done('NOTHING_RETURNED', 'archive memento: %s' % e)
        s, basis = similarity(braw, bct or base.get('mimetype', ''), body, ct)
        rec['similarity'] = round(s, 4); rec['basis'] = basis
        return done('LIVE_SAME' if s >= SAME_AT else 'LIVE_CHANGED', 'similarity %.3f on %s' % (s, basis))
    except Exception as e:
        return done('NOTHING_RETURNED', 'unexpected: %s: %s' % (type(e).__name__, str(e)[:120]))

def _load_baseline(url, base):
    pth = _baseline_cache(url)
    if os.path.exists(pth):
        d = json.loads(gzip.open(pth).read())
        if d.get('ts') == base['ts']: return base64.b64decode(d['raw']), d.get('ct', '')
    raw, trunc, ct = memento(base['ts'], base.get('original') or url)
    os.makedirs(os.path.dirname(pth), exist_ok=True)
    with gzip.open(pth + '.tmp', 'wb') as fh: fh.write(json.dumps(dict(ts=base['ts'], ct=ct, raw=base64.b64encode(raw).decode())).encode())
    os.replace(pth + '.tmp', pth)
    return raw, ct

def _archive_fields(rec, url, want_history, today_dg, baseline=None, skip_first=False):
    """First 200 capture and, if asked, the change history. Recorded only: an archive failure here never changes a decided state."""
    try:
        if not skip_first and want_history and baseline is None:
            try: b, cp = profile(url)
            except ArchiveError as e:
                if e.code in (403, 451): rec['archive_note'] = 'archive refuses this address'; rec['first_capture'] = None; return
                raise
            rec['first_capture'] = b['ts'] if b else None
            if cp:
                rec['last_change'] = cp[-1][0]; rec['versions'] = len(cp)
                if today_dg is not None: rec['unchanged_since'] = cp[-1][0] if cp[-1][1] == today_dg else None
            return
        if not skip_first:
            if baseline is not None: rec['first_capture'] = baseline.get('ts')
            else:
                try: b = earliest_capture(url)
                except ArchiveError as e:
                    if e.code in (403, 451): b = None; rec['archive_note'] = 'archive refuses this address'
                    else: raise
                rec['first_capture'] = b['ts'] if b else None
        if want_history and rec.get('first_capture'):
            cp = change_points(url)
            if cp:
                rec['last_change'] = cp[-1][0]; rec['versions'] = len(cp)
                if today_dg is not None: rec['unchanged_since'] = cp[-1][0] if cp[-1][1] == today_dg else None
    except ArchiveError as e:
        rec['archive_err'] = str(e)

def years_since(ts, now=None):
    if not ts: return None
    now = now or time.time()
    try: t = time.mktime(time.strptime(ts[:8], '%Y%m%d'))
    except ValueError: return None
    return round((now - t) / (365.2425 * 86400), 2)

if __name__ == '__main__':
    import sys
    for u in sys.argv[1:]:
        r = check(u, first='all', history='all')
        r.pop('snippet', None); print(json.dumps(r, indent=1)[:3000])
