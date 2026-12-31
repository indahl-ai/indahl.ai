"""ENTRIES.json holds the words of a table inside a finding, so the number checks read them. Works on copies; the live files are only read.
Usage: python3 test_entries_table.py [path to entries.py]"""
import json, os, re, subprocess, sys, tempfile
REAL = os.path.expanduser('~/forge/'); RUN = sys.argv[1] if len(sys.argv) > 1 else REAL + 'papers/findings/entries.py'; bad = []
PAGE = open(REAL + 'heuremen.org/findings.html', encoding='utf8').read(); ENT = open(REAL + 'papers/findings/ENTRIES.json', encoding='utf8').read()
def check(name, ok): print('ok   ' if ok else 'FAIL ', name); bad.append(name) if not ok else None
def run(page):
    home = tempfile.mkdtemp(); b = home + '/forge/'
    for f, t in ((b + 'heuremen.org/findings.html', page), (b + 'papers/findings/ENTRIES.json', ENT)): os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'w', encoding='utf8').write(t)
    os.symlink(REAL + 'ledger', b + 'ledger'); r = subprocess.run([sys.executable, RUN, '--write'], env={**os.environ, 'HOME': home}, capture_output=True, text=True); return r, {e['n']: e for e in json.load(open(b + 'papers/findings/ENTRIES.json', encoding='utf8'))}
i = PAGE.index('<div class="n">8.2</div>'); j = PAGE.index('</p>', i) + 4
TAB = '<div class="t"><table class="rows"><tr><th>Black hole</th><th>Share missing</th></tr><tr><td>GX 339-4, 2003</td><td>0.8512 (0.74 to 0.93)</td></tr></table></div>'
r0, was = run(PAGE); r, now = run(PAGE[:j] + TAB + PAGE[j:])
check('today\'s page reads as before', r0.returncode == 0 and was == {e['n']: e for e in json.loads(ENT)})
check('the row is in the evidence, with its heading', r.returncode == 0 and 'GX 339-4, 2003. Share missing: 0.8512 (0.74 to 0.93).' in now['8.2']['evidence'])
check('no other finding changed', all(now[n] == was[n] for n in was if n != '8.2'))
print('all good' if not bad else '%d failed' % len(bad)); sys.exit(bool(bad))
