"""Largest 1, 2 and 7 day rises of Lake Mead in the last 60 days, from each Reclamation source we hold. Read-only on data/raw."""
import json, datetime as D, sys
def hdb(f):
    d = json.load(open(f)); out = []
    for x in d['Series'][0]['Data']:
        if x['v'] == '': continue
        out.append((D.datetime.strptime(x['t'], '%m/%d/%Y %I:%M:%S %p'), float(x['v'])))
    return out
def rise_pairs(series, span_h):
    """Largest e[j]-e[i] with i before j and t[j]-t[i] <= span (any two readings inside the span)."""
    best = (-1e9, None, None); n = len(series); i0 = 0
    for j in range(n):
        tj, ej = series[j]
        while series[i0][0] < tj - D.timedelta(hours=span_h): i0 += 1
        for i in range(i0, j):
            r = ej - series[i][1]
            if r > best[0]: best = (r, series[i], series[j])
    return best
def rise_fixed(series, span_h):
    """Largest e(t+span)-e(t) with readings exactly span apart."""
    m = dict(series); best = (-1e9, None, None)
    for t, e in series:
        u = t + D.timedelta(hours=span_h)
        if u in m and m[u] - e > best[0]: best = (m[u] - e, (t, e), (u, m[u]))
    return best
def fmt(b):
    r, a, z = b
    return '%+.2f ft  %s %.2f -> %s %.2f' % (r, a[0].strftime('%Y-%m-%d %H:%M'), a[1], z[0].strftime('%Y-%m-%d %H:%M'), z[1])
if __name__ == '__main__':
    end = D.datetime(2026, 11, 9, 23); start = end - D.timedelta(days=60)
    hr = [x for x in hdb(sys.argv[1]) if start <= x[0] <= end]
    dy = [x for x in hdb(sys.argv[2]) if start - D.timedelta(days=1) <= x[0] <= end]
    print('hourly readings in window', len(hr), hr[0], hr[-1]); print('daily readings in window', len(dy), dy[0], dy[-1])
    for lab, h in (('1 day', 24), ('2 days', 48), ('7 days', 168)):
        print('DAILY end-of-day  %-6s fixed: %s' % (lab, fmt(rise_fixed(dy, h))))
        print('HOURLY any pair   %-6s within: %s' % (lab, fmt(rise_pairs(hr, h))))
        print('HOURLY fixed span %-6s exact:  %s' % (lab, fmt(rise_fixed(hr, h))))
    # hour-to-hour jitter
    steps = [b[1] - a[1] for a, b in zip(hr, hr[1:]) if (b[0] - a[0]) == D.timedelta(hours=1)]
    steps.sort(); print('hour-to-hour steps: n', len(steps), 'min %+.2f max %+.2f' % (steps[0], steps[-1]), 'p1 %+.2f p99 %+.2f' % (steps[len(steps)//100], steps[-len(steps)//100]))
    big = [(a, b) for a, b in zip(hr, hr[1:]) if abs(b[1] - a[1]) >= 0.15]
    for a, b in big: print('  big hourly step', a, b, '%+.2f' % (b[1] - a[1]))
    print('window min', min(hr, key=lambda x: x[1]), 'max', max(hr, key=lambda x: x[1]))
    gaps = [(a[0], b[0]) for a, b in zip(hr, hr[1:]) if b[0] - a[0] > D.timedelta(hours=1)]
    print('hourly gaps >1h:', len(gaps), gaps[:12])
