#!/usr/bin/env python3
"""quantum_forest_sync.py [--push]: sync the public repo heuremen-org/quantum-forest (the Qubit Weather app) from the house tree, one source.
The live sites keep building from quantumqubitforecast/site; this copies the public files into public_mirror/quantum-forest, then runs every
gate on the whole mirror and refuses (exit 1, nothing committed) on any hit:
  secret scan      tokens and keys (Cloudflare-style 40-char tokens, AWS key ids, GitHub/OpenAI-style keys, private-key blocks), 32-hex ids
                   (Cloudflare account / zone / KV ids), e-mail addresses, IPv4 addresses
  house scan       field-runs/worker-clean/scan_house.py (the private word list)
  name gate        ledger/name_gate.py's own RX (the Standard's public name: no plural, no version)
  instance scan    ledger/release_pack_gate.scan_names (IBM instance names, key-file names, local absolute paths)
  infra            no wrangler.toml anywhere in the tree (the placeholder wrangler.example.toml is made by wrangler_example.py)
Never copied: qf_paths.py (house paths), FREEZE files, window internals, wrangler.toml, backups. --push commits and pushes only after all pass.
(9 Dec 2026; "public as and secure as ")"""
import ast, glob, json, os, re, shutil, subprocess, sys
B = os.path.expanduser('~/forge'); S = B + '/quantumqubitforecast/site'; M = B + '/public_mirror/quantum-forest'
FILES = ['build_weather.py', 'window_weather.py', 'build_qubit_pages.py', 'build_city_weather.py', 'weather_template.html', 'qubit_template.html',
         'city_template.html', 'worker.js', 'qf_paths.example.py']
DATA = ['dist/weather.json'] + [os.path.relpath(f, S) for f in sorted(glob.glob(S + '/dist/cities/*.json'))]
README = """# Quantum Forest: Qubit Weather

The Qubit Weather app served at https://quantum-forest.org and https://quantumqubitforecast.com/weather. Labels only for now.

A project of heuremen.org, the non-profit branch: any proceeds are donated.

## Files
- `build_weather.py`: builds `dist/weather.json` and the page from the readout rounds and the Cepheus forecast window's public export, then the qubit pages and the cities.
- `window_weather.py`: reads the window's public export (`PUBLIC/weather_window.json`) and turns each completed fire into a round.
- `build_qubit_pages.py`: one page per qubit (`/q/<n>`).
- `build_city_weather.py`: one JSON per chip ("city"): IBM's published calibration now, the change since yesterday, and the frozen forecast slot.
- `weather_template.html`, `qubit_template.html`, `city_template.html`: the pages.
- `worker.js`: the Cloudflare worker that serves them. `wrangler.example.toml`: its config with placeholders.
- `qf_paths.example.py`: copy to `qf_paths.py` and point it at your copy of the data.
- `data/`: the published data the pages show (`weather.json`, `cities/*.json`).

## Where the data comes from
- Rigetti Cepheus-1-108Q readout: our own measurements on Amazon Braket.
- IBM chips: IBM's published calibration, as published, not our measurement.
- Forecast slot: a daily frozen forecast of IBM's next published value.

## License
See LICENSE.txt.
"""
SECRET = [(re.compile(r'\bAKIA[0-9A-Z]{16}\b'), 'AWS key id'), (re.compile(r'\b(?:ghp|gho|ghs|ghu|github_pat)_[A-Za-z0-9_]{20,}'), 'GitHub token'),
          (re.compile(r'\bsk-[A-Za-z0-9_-]{20,}'), 'API key'), (re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY-----'), 'private key'),
          (re.compile(r'(?<![A-Za-z0-9_-])[A-Za-z0-9_-]{40}(?![A-Za-z0-9_-])'), 'possible 40-char token'),
          (re.compile(r'(?<![0-9a-f])[0-9a-f]{32}(?![0-9a-f])'), '32-hex id'), (re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'), 'e-mail'),
          (re.compile(r'\b(?:\d{1,3}\.){3}\d{1,3}\b'), 'IPv4')]
OK40 = re.compile(r'^[0-9a-f]{40}$|^[A-Za-z_]+$')   # git shas and plain identifiers are not tokens

def build():
    os.makedirs(M, exist_ok=True)
    for f in os.listdir(M):
        if f != '.git': shutil.rmtree(os.path.join(M, f)) if os.path.isdir(os.path.join(M, f)) else os.remove(os.path.join(M, f))
    for f in FILES: shutil.copy2(os.path.join(S, f), os.path.join(M, f))
    for f in DATA:
        d = os.path.join(M, 'data', os.path.relpath(f, 'dist')); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copy2(os.path.join(S, f), d)
    r = subprocess.run([sys.executable, B + '/ledger/wrangler_example.py', S + '/wrangler.toml', M + '/wrangler.example.toml'], capture_output=True, text=True)
    if r.returncode: sys.exit('REFUSED: wrangler_example.py: ' + (r.stdout + r.stderr)[-300:])
    open(M + '/README.md', 'w').write(README); shutil.copy2(B + '/public_mirror/indahl.ai/LICENSE.txt', M + '/LICENSE.txt')
    open(M + '/.gitignore', 'w').write('qf_paths.py\nwrangler.toml\n__pycache__/\n*.bak*\ndist/\n')

def gates():
    hits = []; text = {}
    for dp, dn, fn in os.walk(M):
        if '.git' in dp.split(os.sep): continue
        for f in fn:
            p = os.path.join(dp, f); rel = os.path.relpath(p, M)
            if f == 'wrangler.toml': hits.append(f'infra: {rel} must never be in the public repo')
            try: text[rel] = open(p, encoding='utf-8').read()
            except UnicodeDecodeError: hits.append(f'binary file {rel}')
    for rel, t in text.items():
        for rx, kind in SECRET:
            for m in rx.finditer(t):
                v = m.group(0)
                if kind == 'possible 40-char token' and OK40.match(v): continue
                if kind == 'IPv4' and v.startswith(('0.', '127.', '1.0.')): continue
                hits.append(f'secret scan: {kind} in {rel}: {v[:6]}...')
    sys.path.insert(0, B + '/ledger'); import release_pack_gate as G
    hits += ['instance scan: ' + x for x in G.scan_names(M)]
    tree = ast.parse(open(B + '/ledger/name_gate.py').read())
    rx = eval(compile(ast.Expression([n.value for n in tree.body if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'RX'][0]), 'RX', 'eval'), {'re': re})
    for rel, t in text.items():
        for r in rx:
            for m in r.finditer(t): hits.append(f'name gate: {rel}: {m.group(0)}')
    r = subprocess.run([sys.executable, B + '/field-runs/worker-clean/scan_house.py'] + [os.path.join(M, x) for x in text], capture_output=True, text=True)
    if r.returncode: hits += ['house scan: ' + l for l in r.stdout.splitlines() if l and not l.startswith('house scan:')]
    return hits, len(text)

if __name__ == '__main__':
    build(); hits, n = gates()
    for h in hits[:40]: print('REFUSED', h)
    print(f'quantum_forest_sync: {n} files, {len(hits)} gate hits')
    if hits: sys.exit(1)
    if '--push' in sys.argv:
        # identities (the owner, 9 Dec 2026): the first commit is by the operator; every later commit is by heuremen.org, the non-profit branch.
        # Set per repo (git config in the repo, never global); noreply addresses only, never a personal one.
        FIRST = ('the operator's, '<email>'); LATER = ('heuremen.org', 'noreply@heuremen.org')
        g = lambda *a: subprocess.run(['git', '-C', M] + list(a), capture_output=True, text=True)
        if not os.path.isdir(M + '/.git'): g('init', '-q', '-b', 'main'); g('remote', 'add', 'origin', 'https://github.com/heuremen-org/quantum-forest.git')
        first = g('rev-parse', '-q', '--verify', 'HEAD').returncode != 0
        who = FIRST if first else LATER
        g('config', 'user.name', who[0]); g('config', 'user.email', who[1])
        g('add', '-A'); c = g('commit', '-q', '-m', ('first commit: the Qubit Weather app (heuremen.org)' if first else 'sync from the house tree (all gates passed)') + '\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>')
        if 'nothing to commit' in (c.stdout + c.stderr): print('nothing to commit'); sys.exit(0)
        # pre-push identity check: the root commit is the operator (author and committer); every other commit is heuremen.org (author and committer)
        log = g('log', '--format=%H|%P|%an|%ae|%cn|%ce').stdout.strip().splitlines(); bad = []
        for line in log:
            h, parents, an, ae, cn, ce = line.split('|')
            want = FIRST if not parents else LATER
            if (an, ae) != want or (cn, ce) != want: bad.append(f'{h[:8]} author {an} <{ae}> committer {cn} <{ce}> (want {want[0]} <{want[1]}>)')
        if bad:
            for b in bad: print('REFUSED identity', b)
            sys.exit('REFUSED: commit identities break the heuremen.org rule; nothing pushed')
        p = g('push', '-q', '-u', 'origin', 'main')
        if p.returncode: sys.exit('push failed: ' + p.stderr[-300:])
        print('pushed', g('rev-parse', '--short', 'HEAD').stdout.strip(), '| first commit:', g('log', '--reverse', '--format=%an <%ae> | committer %cn <%ce>').stdout.splitlines()[0])
