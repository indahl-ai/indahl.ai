"""StarQ carries every paragraph of the page's Interpretation section. Works on copies in a temporary folder; the live files are only read.
Usage: python3 test_starq_sync.py [path to starq_sync.py]"""
import json, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); SYNC = sys.argv[1] if len(sys.argv) > 1 else HERE + '/starq_sync.py'
REAL = os.path.expanduser('~/forge/'); PAGE = open(REAL + 'heuremen.org/findings.html', encoding='utf8').read(); STAR = open(REAL + 'heuremen.org/starq/index.html', encoding='utf8').read()
BONDS = ['<b>Matter is held together by clocks.</b> First.', 'Second, with a <a href="https://arxiv.org/abs/hep-ph/0109035">link</a>.', 'Third.', '<b>What is theirs and what is ours.</b> Last.']
bad = []
def check(name, ok): print('ok   ' if ok else 'FAIL ', name); bad.append(name) if not ok else None
def run(page, star=STAR):
    home = tempfile.mkdtemp(); b = home + '/forge/'; q = [b + 'heuremen.org/starq/index.html', b + 'cloudflare-workers/heuremen-home/public/starq/index.html']
    for f, t in [(b + 'heuremen.org/findings.html', page)] + [(x, star) for x in q]: os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'w', encoding='utf8').write(t)
    go = lambda *a: subprocess.run([sys.executable, SYNC, *a], env={**os.environ, 'HOME': home}, capture_output=True, text=True)
    r = go(); out = open(q[0], encoding='utf8').read(); again = go(); c = go('--check'); i = out.index('window.LAYERS2=') + 15
    return r, json.JSONDecoder().raw_decode(out[i:])[0]['theory'], out, again, c
cut = '<p>▼ <b>Split.</b>'; assert PAGE.count(cut) == 1
bare = PAGE if 'Matter is held together by clocks' not in PAGE else re.sub(r'<p><b>Matter is held together by clocks\..*?(?=' + re.escape(cut) + ')', '', PAGE, flags=re.S)
r, th, out, again, c = run(bare)
check('page without the passage: syncs, five pieces', r.returncode == 0 and len(th) == 5)
check('the couplers paragraph is carried, in the fifth piece', len(th) > 4 and 'Holding the couplers still would miss a field' in th[4])
check('the order in the fifth piece is the page order', len(th) > 4 and -1 < th[4].find('Nothing we have run') < th[4].find('Holding the couplers') < th[4].find('If no part of the turn flips'))
check('running it twice changes nothing, and the check passes', 'wrote 0 file' in again.stdout and c.returncode == 0)
r, th, out, again, c = run(bare.replace(cut, ''.join('<p>%s</p>\n' % x for x in BONDS) + cut))
plain = [re.sub('<[^>]+>', '', x) for x in BONDS]
check('page with the passage: a sixth piece', r.returncode == 0 and len(th) == 6)
check('the sixth piece holds every paragraph, in order, one to a line', len(th) == 6 and th[5].split('\n') == plain)
m = re.search(r'function thSpots\(\)\{.*?return \[(.*?)\]\}', out); check('the map has six spots to draw them in', bool(m) and len(re.findall(r'\bw:', m[1])) == 6)
check('it sits under Build, and moves below the old picture when that is on, where nothing hides its lines', bool(m) and "{x:-2600,y:OLD.pic?2100:-600,w:1300,word:'clockbonds'}" in m[1])
check('the drawing code starts a new line at each paragraph', "p.split('\\n')" in out)
check('twice changes nothing, and the check passes', 'wrote 0 file' in again.stdout and c.returncode == 0)
r, th, out, again, c = run(bare.replace(cut, '<ul><li>A line in a list nobody carries.</li></ul>' + cut))
check('a line StarQ does not carry is named in a note, and nothing stops', r.returncode == 0 and 'note:' in r.stdout.splitlines()[-1] and 'A line in a list nobody carries' in r.stdout and c.returncode == 0)
r, th, out, again, c = run(bare); check('no note when everything is carried', 'note:' not in r.stdout)
# 31 Dec 2026: a table inside a finding. StarQ's own text only took paragraphs, so a table would have vanished from it without a word
FIND = lambda out, n: [f for f in json.JSONDecoder().raw_decode(out[out.index('window.FINDINGS=') + 16:])[0] if f['n'] == n][0]
TAB = '<div class="t"><table class="rows"><tr><th>Black hole</th><th>Share missing</th><th>What cuts against it</th></tr><tr><td><b>GX 339-4</b>, 2003</td><td data-h="Share missing">0.85 (0.74 to&nbsp;0.93)</td><td>Four nights.</td></tr><tr><td>4U 1543-47, 2002</td><td>not measured</td><td>can’t tell</td></tr></table></div>'
i = PAGE.index('<div class="n">8.2</div>'); j = PAGE.index('</p>', i) + 4; base = run(PAGE)[2]; r, th, out, again, c = run(PAGE[:j] + TAB + PAGE[j:]); ev = FIND(out, '8.2')['evidence']; was = FIND(base, '8.2')['evidence']
rows = ['GX 339-4, 2003. Share missing: 0.85 (0.74 to 0.93). What cuts against it: Four nights.', '4U 1543-47, 2002. Share missing: not measured. What cuts against it: can’t tell.']
check('a table in a finding is carried, one row to a line, each cell with its heading', all(x in ev.split('\n') for x in rows))
first = re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', PAGE[PAGE.index('<p>', i):j])).strip()
check('the rows sit where the page has them, after the first paragraph', len(ev.split('\n')) > 2 and ev.split('\n')[0][-30:] == first[-30:] and ev.split('\n')[1:3] == rows)
check('nothing else in the finding moved', re.sub(r'\s+', ' ', ev.replace('\n'.join(rows), ' ')).strip() == was)
check('no other finding changed', all(FIND(out, n) == FIND(base, n) for n in re.findall(r'<div class="n">([\d.]+)</div>', PAGE) if n != '8.2'))
check('the panel starts a new line at each row', "f.evidence.split('\\n').map(esc).join('<br>')" in out)
check('no note, twice changes nothing, and the check passes', 'note:' not in r.stdout and r.returncode == 0 and 'wrote 0 file' in again.stdout and c.returncode == 0)
r, th, out, again, c = run(PAGE[:j] + '<ul><li>A list in a finding nobody carries.</li></ul>' + PAGE[j:])
check('words in a finding that StarQ does not carry are named with the finding, and nothing stops', r.returncode == 0 and '8.2' in r.stdout.split('note:')[-1] and 'A list in a finding nobody carries' in r.stdout and c.returncode == 0)
print('all good' if not bad else '%d failed' % len(bad)); sys.exit(bool(bad))
