import shutil
p='~/forge/indahl-ai/build_site.py'
shutil.copy(p, p + '.bak-20261110-solar2')
s=open(p).read()
def R(o, n):
    global s
    assert s.count(o) == 1, (s.count(o), o[:80]); s = s.replace(o, n, 1)
assert "'/solar'" not in s
R("'/neo': '/atlas',", "'/neo': '/atlas', '/solar': '/atlas',")
R("'water','neo',", "'water','neo','solar',")
R("('/neo', 'NEO', 'Stated asteroid close-approach distances against the later record'),", "('/neo', 'NEO', 'Stated asteroid close-approach distances against the later record'), ('/solar', 'SOLAR', 'Stated flare and storm chances against what happened'),")
anchor = "_FEED.append(('/neo', 'NEO: Stated Close-Approach Distances Against the Later Record', 'Close-approach distance ranges JPL stated from an earlier orbit solution against the latest solution, by how long before the approach they were stated.'))\n"
block = anchor + '''# 10 Nov 2026: SOLAR, under ATLAS. Plan: solar_index/PLAN.md, committed (07b57e8) before any stated chance was set beside an outcome, addenda 1 and 2 after
# the data, outside referee solar_index_referee/REFEREE.md (HOLD on the flare reader, fixed, re-check SHIP). Same pattern as NEO: the body is taken from
# solar_index/solar.html, which build_page.py renders from summary_solar.json. The headline is the live one (watch/headlines.py solar()).
_so = open(os.path.join(HERE, '..', 'solar_index', 'solar.html'), encoding='utf-8').read()
_so_main = _so[_so.index('<main class="wrap">') + len('<main class="wrap">'):_so.index('</main>')]
assert _so_main.startswith('<section id="hl-slot"'), 'SOLAR: the headline block is not where build_page.py puts it'
_SOLARBODY = _so_main[_so_main.index('</section>') + len('</section>'):]
assert '<p class="meta crumb">Division: <a href="/atlas">ATLAS</a></p>' in _SOLARBODY, 'SOLAR: the division line is not where build_page.py puts it'
_SOLARBODY = _SOLARBODY.replace('<p class="meta crumb">Division: <a href="/atlas">ATLAS</a></p>', '', 1).lstrip('\\n')
_SOLARBODY = _SOLARBODY.replace('<table class="bench">', '<table class="mtx">').replace('<div class="tw">', '<div class="tablewrap">')
PAGES['/solar'] = page('/solar', 'SOLAR | Stated Space Weather Chances Against What Happened | Heuremen LLC', 'SOLAR: the chances of solar flares and geomagnetic storms that NOAA SWPC states each day, as first published, set beside what happened, bin by bin, with a Brier score against the base rate.', _SOLARBODY, hero_slim('SOLAR &middot; Stated Space Weather Chances Against What Happened'))
_FEED.append(('/solar', 'SOLAR: Stated Space Weather Chances Against What Happened', 'NOAA SWPC stated chances of solar flares and geomagnetic storms against what happened, by bin of stated chance.'))
'''
R(anchor, block)
open(p, 'w').write(s); print('patched')
