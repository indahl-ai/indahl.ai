#!/usr/bin/env python3
"""test_one_per_job.py (22 Dec 2026, Mason; the Seat's order): no reader of our calibration result files counts a job twice.
24 jobs of 30 Oct have two files, res_<job>.json and its Note 3 correction res_<job>n3.json. checks_loader.py has deduped them since 17 Dec,
but nothing made a reader use it (--consumers only printed). This fails on a repeated job id and on a reader that lists the files itself.
  python3 -I ~/forge/qia_cal/test_one_per_job.py"""
import ast, glob, json, os, re, shutil, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__)); B = os.path.dirname(H)
sys.path.insert(0, H)
import checks_loader as CL

LISTS = re.compile(r"res_[\w*{}%\[\]]*\*[\w*]*\.json|res_\*|startswith\(['\"]res_|['\"]res_['\"]")
USES = re.compile(r"\bone_per_job\(|\bload_checks\b")
SKIP = {'node_modules', '.git', 'venv', 'qvenv', '.venv', '__pycache__', 'site-packages', 'hf_stage', 'sink_sorted', 'public_mirror',
        '_site_backups', 'worktrees', 'archive_private', 'open_data_unpacked', 'llama.cpp', 'iris_index'}
ASIS = {}   # path -> why it keeps listing the files itself
fails = []


def code_only(src):
    """The file without comments and docstrings: naming the pattern in prose lists nothing."""
    try: tree = ast.parse(src)
    except SyntaxError: return src
    for node in ast.walk(tree):
        body = getattr(node, 'body', None)
        if isinstance(body, list):
            node.body = [n for n in body if not (isinstance(n, ast.Expr) and isinstance(n.value, ast.Constant) and isinstance(n.value.value, str))] or [ast.Pass()]
    return ast.unparse(tree)


def check(name, fn):
    try: ok, extra = fn(), ''
    except (Exception, SystemExit) as e: ok, extra = False, '%s: %s' % (type(e).__name__, str(e)[:120])
    print(('PASS ' if ok else 'FAIL ') + name + ('  [%s]' % extra if extra else ''))
    if not ok: fails.append(name)


t = tempfile.mkdtemp(prefix='one_per_job_')


def w(name, jid, corr=False):
    p = os.path.join(t, name)
    d = dict(job_id=jid)
    if corr: d['corrects_results'] = 'x'
    with open(p, 'w') as f: json.dump(d, f)
    return p


a, b, an3 = w('res_a.json', 'a'), w('res_b.json', 'b'), w('res_an3.json', 'a', True)
copy1, copy3 = w('res_a_copy.json', 'a'), w('res_an3_copy.json', 'a', True)


def refused(paths):
    try: CL.one_per_job(paths)
    except SystemExit: return True
    return False


check('a corrected job is kept once, as its correction, in the caller\'s order', lambda: CL.one_per_job([b, a, an3]) == [b, an3])
check('the order of the pair does not matter', lambda: CL.one_per_job([an3, a, b]) == [an3, b])
check('two first readings of one job stop the run', lambda: refused([a, copy1]))
check('two corrections of one job stop the run', lambda: refused([an3, copy3]))
shutil.rmtree(t)


def live():
    ids = [json.load(open(p))['job_id'] for p in CL.one_per_job(sorted(glob.glob(os.path.join(H, 'data', 'res_*.json'))))]
    return len(ids) == len(set(ids)) and len(ids) >= 2885


check('live folder: one file per job id', live)

bare = []
for root, ds, fs in os.walk(B):
    ds[:] = [d for d in ds if d not in SKIP]
    for f in fs:
        if not f.endswith('.py') or '.bak' in f or f in ('checks_loader.py', 'test_one_per_job.py'): continue
        rel = os.path.relpath(os.path.join(root, f), B)
        with open(os.path.join(root, f), errors='ignore') as fh: s = fh.read()
        if not LISTS.search(s) or not (rel.startswith('qia_cal/') or 'qia_cal' in s): continue
        code = code_only(s)
        if LISTS.search(code) and not USES.search(code) and rel not in ASIS: bare.append(rel)
if bare: print('\n'.join('     lists the result files without deduping: ' + r for r in sorted(bare)))
check('every reader that lists the result files dedupes by job id', lambda: not bare)
check('the as-is list names only files that exist', lambda: all(os.path.exists(os.path.join(B, r)) for r in ASIS))
print('%d FAIL' % len(fails) if fails else 'all checks passed')
sys.exit(1 if fails else 0)
