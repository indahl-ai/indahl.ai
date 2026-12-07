"""Lake Powell: largest 1, 2, 7 day rises in the last 60 days, Reclamation HDB (hourly, daily) against USGS 09379900 (15 minute, daily). Read-only."""
import json, datetime as D, sys
sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0]); from mead_rises import hdb, rise_pairs, rise_fixed, fmt
def usgs(f, code):
    d = json.load(open(f)); out = []
    for t in d['value']['timeSeries']:
        if t['variable']['variableCode'][0]['value'] != code: continue
        for x in t['values'][0]['value']:
            v = float(x['value'])
            if v == -999999.0: continue
            s = x['dateTime'][:19]; out.append((D.datetime.fromisoformat(s), v))
    return sorted(out)
end = D.datetime(2026, 11, 9, 23); start = end - D.timedelta(days=60)
rh = [x for x in hdb('data/raw/hdb_uc_1928_HR_20260901_20261110.json') if start <= x[0] <= end]
rd = [x for x in hdb('data/raw/hdb_uc_1928_DY_20250101_20261110.json') if start - D.timedelta(days=1) <= x[0] <= end]
ui = [x for x in usgs('data/raw/usgs_09379900_iv_62614_20260901_20261110.json', '62614') if start <= x[0] <= end]
ud = [x for x in usgs('data/raw/usgs_09379900_dv_20250101_20261110.json', '62614') if start - D.timedelta(days=1) <= x[0] <= end]
print('Reclamation hourly', len(rh), rh[0], rh[-1]); print('Reclamation daily', len(rd), rd[0], rd[-1]); print('USGS 15-min (NGVD29)', len(ui), ui[0], ui[-1]); print('USGS daily mean (NGVD29)', len(ud), ud[0], ud[-1])
for lab, h in (('1 day', 24), ('2 days', 48), ('7 days', 168)):
    print('%-6s  Reclamation daily  %s' % (lab, fmt(rise_fixed(rd, h))))
    print('%-6s  Reclamation hourly %s' % (lab, fmt(rise_pairs(rh, h))))
    print('%-6s  USGS daily mean    %s' % (lab, fmt(rise_fixed(ud, h))))
    ui_h = [x for x in ui if x[0].minute == 0]
    print('%-6s  USGS on the hour   %s' % (lab, fmt(rise_pairs(ui_h, h))))
print('Reclamation window min', min(rh, key=lambda x: x[1]), 'max', max(rh, key=lambda x: x[1]))
print('USGS window min', min(ui, key=lambda x: x[1]), 'max', max(ui, key=lambda x: x[1]))
# same-hour difference Reclamation minus USGS (USGS timestamps are local standard time -07:00; HDB UC is MST as well per its own label? check)
m = dict((x[0], x[1]) for x in ui)
diffs = [(t, e - m[t]) for t, e in rh if t in m]
ds = sorted(d for _, d in diffs); print('same timestamp Reclamation minus USGS NGVD29: n', len(ds), 'min %.2f median %.2f max %.2f' % (ds[0], ds[len(ds)//2], ds[-1]))
