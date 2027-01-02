#!/usr/bin/env python3
"""Tests for paid_pages_gate.py in a pretend folder (1 Jan 2027)."""
import os, subprocess, sys, tempfile
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'paid_pages_gate.py'); n = bad = 0
def t(name, ok, note=''):
    global n, bad
    n += 1; bad += not ok; print(('ok   ' if ok else 'FAIL ') + name + ('' if ok else ' :: ' + str(note)[:300]))
def put(p, s): os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w').write(s)
def git(d, *a): subprocess.run(['git', '-C', d, '-c', 'user.name=t', '-c', 'user.email=t@example.com', *a], check=True, capture_output=True)
def new():
    T = tempfile.mkdtemp(); W = T + '/cloudflare-workers/'
    put(W + 'kit-paid/cosmic/orbit/index.html', 'the paid page ' * 20); put(W + 'kit-paid/cosmic/orbit/page.js', 'the paid code ' * 20); put(W + 'kit-paid/cosmic/orbit/kit.js', 'shared helper ' * 20); put(W + 'kit-paid/worker.js', 'the door ' * 20)
    put(W + 'kit-demos/public/moon/kit.js', 'shared helper ' * 20); put(W + 'kit-demos/public/moon/index.html', 'a free page ' * 20); put(W + 'quantumplaykit/public/kits/cosmic/moon/kit.js', 'shared helper ' * 20)
    for d in ('public_mirror/indahl.ai', 'heuremen.org', 'cloudflare-workers/heuremen-door/public', 'cloudflare-workers/heuremen-home'): put(T + '/' + d + '/index.html', 'an open page ' * 20)
    for d in ('public_mirror', 'heuremen.org'): git(T + '/' + d, 'init', '-q'); git(T + '/' + d, 'add', '-A'); git(T + '/' + d, 'commit', '-qm', 'x')
    return T
def run(T, *a): r = subprocess.run([sys.executable, G, '--root', T, *a], capture_output=True, text=True); return r.returncode, r.stdout + r.stderr
T = new(); c, o = run(T, '--history'); t('nothing paid in public: clean, and a helper shared with a free page is fine', c == 0 and '2 paid files (1 pages)' in o, o)
for where in ('public_mirror/indahl.ai/code/x/index.html', 'heuremen.org/papers/renamed.txt', 'cloudflare-workers/heuremen-door/public/a/b.html', 'cloudflare-workers/quantumplaykit/public/kits/cosmic/orbit/index.html', 'cloudflare-workers/heuremen-home/p.html'):
    T = new(); put(T + '/' + where, 'the paid page ' * 20); c, o = run(T); t('a paid page under any name is caught in ' + where.split('/')[0 if where[0] in 'ph' else 1], c == 1 and where in o, o)
T = new(); put(T + '/heuremen.org/x.js', 'the paid code ' * 20); git(T + '/heuremen.org', 'add', '-A'); git(T + '/heuremen.org', 'commit', '-qm', 'y'); git(T + '/heuremen.org', 'rm', '-q', 'x.js'); git(T + '/heuremen.org', 'commit', '-qm', 'z')
c, o = run(T); c2, o2 = run(T, '--history'); t('one that was posted and taken down again still shows in the history', c == 0 and c2 == 1 and 'page.js' in o2, (c, o2))
T = new(); os.rename(T + '/cloudflare-workers/kit-paid', T + '/gone'); c, o = run(T); t('no paid folder to compare with is not a pass', c == 2, (c, o))
print('PAID PAGES GATE TESTS ' + ('FAIL %d of %d' % (bad, n) if bad else 'OK %d' % n)); sys.exit(1 if bad else 0)
