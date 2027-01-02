#!/usr/bin/env python3
"""Does a page that sells still show an offer past its end date? (1 Jan 2027: /buy kept "Through Dec. 31: a second kit" after the offer ended, and nothing noticed.)
python3 offer_dates.py     opens the selling pages, prints OFFER DATES OK, or one line per old offer. A note for the alert board. It never stops a ship.
/terms is left out on purpose: it has to keep telling December buyers what they were promised."""
import datetime, html, re, subprocess, sys
from zoneinfo import ZoneInfo
ET = ZoneInfo('America/New_York')
PAGES = ['https://quantumplaykit.com' + p for p in ('/', '/buy', '/about', '/refunds', '/contact', '/educator', '/kits', '/buy?kit=calculus')] + ['https://scienceplaykit.com/', 'https://calculusplaykit.com/']   # one kit home and one buy page stand for the 29 that share them
MON = {m: i + 1 for i, m in enumerate('jan feb mar apr may jun jul aug sep oct nov dec'.split())}
PAT = re.compile(r'\b(?:through|until|till|ends?(?: on)?|expires?(?: on)?|before|good (?:through|until))\s+(jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|sept?(?:ember)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)\.?\s+(\d{1,2})(?!\d)(?:st|nd|rd|th)?(?:,?\s+(20\d\d))?', re.I)


def past(page, now):
    """every offer on this page whose last day is over, with the words around it"""
    t = re.sub(r'<(script|style)\b.*?</\1>', ' ', page, flags=re.S | re.I); t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t))); out = []
    for m in PAT.finditer(t):
        mon, day, near = MON[m[1][:3].lower()], int(m[2]), t[max(0, m.start() - 20):m.end() + 70].strip()
        try: ends = [datetime.datetime(y, mon, day, tzinfo=ET) + datetime.timedelta(days=1) for y in ([int(m[3])] if m[3] else [now.year - 1, now.year, now.year + 1])]
        except ValueError: out.append('no such date: ' + near); continue
        if min(ends, key=lambda e: abs(e - now)) <= now: out.append(near)
    return out


if __name__ == '__main__':
    now, bad, quiet = datetime.datetime.now(ET), [], []
    for u in PAGES:
        r = subprocess.run(['curl', '-sL', '-m', '20', '-A', 'site-check/1.0', '-w', '\n%{http_code}', u], capture_output=True, text=True, errors='replace'); body, _, code = r.stdout.rpartition('\n')
        if code != '200': quiet.append(u + ' (' + (code or 'no answer') + ')'); continue
        bad += [u + ': ' + x for x in past(body, now)]
    for x in bad: print('OLD OFFER STILL SHOWING', x)
    if quiet: print('NOTE not read:', ', '.join(quiet))
    print('OFFER DATES', 'FAIL %d' % len(bad) if bad else 'OK', len(PAGES) - len(quiet), 'pages read'); sys.exit(1 if bad else 0)
