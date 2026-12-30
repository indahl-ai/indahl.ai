#!/usr/bin/env python3
"""readcheck.py: the check block a reading carries before it enters a results file, a paper, a page or a public ledger.
Heuremen LLC, 30 Oct 2026. Spec: SPEC.md beside this file. Standard library only.
  readcheck.py new <folder> --packs Q,L,P,O --what "<the reading>"   append a dated template entry to <folder>/CHECKS.md
  readcheck.py check <CHECKS.md> [--mine "<words of your title>"]    exit 0 only if no entry since 22 Dec holds TODO and every entry of
                                                                       the newest date is complete; --mine judges your own entry and lists others' open ones
  readcheck.py check-staged <CHECKS.md>                                exit 0 only if the staged diff adds a complete entry (used by the hook)
A field is answered when its text starts with holds:, fixed:, caught:, n/a: or cannot tell: and carries at least 12 more characters.
Packs: Q quantum hardware, L language-model evaluations, P public copy, O live operations. The core fields are always required."""
import sys, os, re, datetime, subprocess
CORE = [('I', 'the none built first, like for like; what the gate drops, by arm'), ('II', 'gap: item flips counted against the repeat floor before any net'),
        ('III', 'sign: do the cells agree in sign; product or sum'), ('V', 'ruler named, two side by side where they can disagree'),
        ('VI', 'four outcomes, both alternatives (zero and the size that matters) tested'), ('R', 'counts, dates, versions read from the record; post hoc labelled'),
        ('X', 'the cause: if this corrects/replaces/withdraws an earlier reading, why it was wrong, why unseen, and the new gate/check/alert shipped with it; else "holds: no earlier reading"')]
# 21 Nov 2026: X (THE CAUSE) joined the core. Entries dated before X_FROM are checked without it, so committed blocks stay valid.
# The automated writers (desk make_rows.py, fidelity ledger_rows.py, ledger/downloads.py, ledger/zenodo_sync.py) carry an X line from the same change.
X_FROM = '2026-11-21 18:15'
# 22 Dec 2026 (house rule: two corners side by side as house practice; nothing drops as noise): every block written by new() carries CN and ND,
# and a block that carries them must answer them. Automated writers that never print them are unchanged, so their committed blocks stay valid.
NEW_CORE = [('CN', "corners: the two quantities each number's ruler is built from (light and time, energy and matter, an angle and a baseline); the check is a ruler on a different pair; rulers sharing a corner count once"),
            ('ND', 'nothing dropped as noise: faint, unreadable or below-mark rows kept beside the cut reading and read as data; a cut near the measured thing planted')]
PACKS = {'S': [('S1', 'the Standard checklist, parts A and B: tallies of yes / no / cannot tell / n/a')],
         'Q': [('QA', "vendor's number is the same quantity; record the job ran under; rebuttal tested"), ('QB', 'idle/none like for like, same job'),
               ('QC', 'known-good, floor, ceiling, synth plants every alternative'), ('QD', 'four outcomes, copies by gap, chips by value, units'),
               ('QE', 'more than two answers; post hoc labelled; no mechanism named'), ('QF', 'history and times from the job record; plans before jobs'),
               ('QG', 'referees got raw files; flags acted on; paper, site and bill agree')],
         'L': [('L1', 'parser read in full before any rate'), ('L2', 'no rate seen before the parser read'), ('L3', 'setup/harness/extraction named on both sides'),
               ('L4', 'repeat floor per machine; run-time server settings recorded'), ('L5', 'recount from released files, keys matched'),
               ('L6', 'unread/dropped counted by reason, per arm'), ('L7', 'gold not built from the labeller it scores'), ('L8', 'paired; seed width; position copy floor; batch'),
               ('L9', 'prompt does not contain the answer'), ('L10', 'pinned name is not pinned behaviour'), ('L11', 'aged datasets/tools substituted with counts and an addendum'),
               ('L12', 'same-family referee or labeller disclosed')],
         'P': [('P1', 'quotes verbatim'), ('P2', 'every figure says where it lives and which version'), ('P3', 'setting labels match the source'),
               ('P4', 'no cause where only a rule-out was measured'), ('P5', 'every interval says what it is'), ('P6', 'summary no stronger than the reading'),
               ('P7', 'ledger first, one release path, verified live'), ('P8', 'rendered page checked, scripts served'), ('P9', 'house style rules'), ('P10', 'post hoc labelled')],
         'O': [('O1', 'new job registered with the scheduler and the watch'), ('O2', 'failures called failures'), ('O3', 'GPU budget set before sharing a GPU'), ('O4', 'liveness by completed work'),
               ('O5', 'paths absolute, PATH set'), ('O6', 'one GPU job per machine')],
         # 22 Dec 2026: /cosmic asks for its pack and the tool could not require it; lines written by hand were never checked for.
         'PC': [('PC', 'cosmic guards C1-C24: raw observables, sealed functions called, intervals proven, Seat rerun before telling')]}
ANS = re.compile(r'^\s*-?\s*([A-Z]+\d*)\s*[:|]\s*(holds|fixed|caught|n/a|cannot tell)\s*:\s*(.{12,})$', re.I)
def entries(text):
    parts = re.split(r'(?m)^## (?=\d{4}-\d{2}-\d{2})', text); return [p for p in parts[1:]]
def missing(entry):
    m = re.search(r'(?m)^packs:\s*([A-Z,\s]*)$', entry); packs = [x.strip() for x in (m.group(1) if m else '').split(',') if x.strip()]
    dated = re.match(r'\s*(\d{4}-\d{2}-\d{2}(?: \d{2}:\d{2})?)', entry); old = bool(dated) and dated.group(1) < X_FROM
    need = [k for k, _ in CORE if not (old and k == 'X')] +[k for p in packs for k, _ in PACKS.get(p, [])] + [k for k, _ in NEW_CORE if re.search(r'(?m)^\s*-?\s*' + k + r'\s*[:|]', entry)]
    got = {m.group(1).upper() for m in (ANS.match(l) for l in entry.splitlines()) if m}
    return [k for k in need if k.upper() not in got], packs
def new(folder, packs, what):
    # 22 Dec 2026: an unfilled block titled "probe" sat in DISCO/holes/CHECKS.md and refused every entry of the day.
    # A block names the reading it checks; tests of this tool go to a scratch folder, never a results folder.
    if len(what.strip()) < 12 or what.strip().lower() in ('probe', 'test', 'tmp', 'x', 'todo'):
        sys.exit('refused: --what must name the reading (12+ characters); test this tool in a scratch folder, not ' + folder)
    p = os.path.join(folder, 'CHECKS.md'); d = datetime.datetime.now().strftime('%Y-%m-%d %H:%M')
    L = [f'## {d} {what}', f'packs: {",".join(packs)}', '(answer each line: holds:/fixed:/caught:/n/a:/cannot tell: followed by what was checked)']
    L += [f'- {k}: TODO ({desc})' for k, desc in CORE + NEW_CORE] + [f'- {k}: TODO ({desc})' for pk in packs for k, desc in PACKS[pk]]
    import fcntl      # 23 Dec (Lamp's ask): the same lock gate_then_save.py holds, so no writer works from a copy another has since changed
    with open(p + '.lock', 'w') as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        with open(p, 'a') as f: f.write(('\n' if os.path.getsize(p) else '# Check blocks (watch/readcheck.py). One entry per reading, appended, never edited after commit.\n\n') + '\n'.join(L) + '\n')
    print('appended a template entry to', p); print('fill it, then judge your own entry with: readcheck.py check', p, '--mine', repr(what.strip()[:40]))
def check_text(text, src, mine=None):
    es = entries(text)
    if not es: print(f'REFUSED {src}: no dated entry'); return 1
    # 23 Dec 2026 (the Seat): one seat's open block (AH51, 00:16) refused every other seat's check of its own finished block
    # (Clock's 00:31). With --mine a seat's own entry is judged and the others' open entries are listed, not counted against it;
    # the whole-file check below stays strict, as the sentinel's view, so an open block is still never passed unseen.
    if mine:
        own = [e for e in es if mine.lower() in e.splitlines()[0].lower()]
        if not own: print(f'REFUSED {src}: no entry titled with "{mine}"'); return 1
        e = own[-1]; t = e.splitlines()[0][:60]
        if 'TODO' in e: print(f'REFUSED {src}: your entry "{t}" still has TODO lines'); return 1
        miss, packs = missing(e)
        if miss: print(f'REFUSED {src}: your entry "{t}" leaves unanswered: ' + ', '.join(miss)); return 1
        for i, x in enumerate(es):
            if x is not e and 'TODO' in x and x[:10] >= '2026-12-22':
                print(f'note {src}: open elsewhere, not yours: "{x.splitlines()[0][:60]}" ({len(es) - 1 - i} entries filed after it); its owner fills it, and the whole-file check refuses until then')
        print(f'ok {src}: your entry "{t}" complete (core + packs {",".join(packs) or "none"})'); return 0
    # 22 Dec 2026 (Mason): only the last entry was checked, so an unfilled block above it passed unseen. Every entry of the
    # newest date is checked now, and any entry still holding a TODO line is refused wherever it sits.
    day = es[-1][:10]
    for e in es:
        if 'TODO' in e and (e[:10] == day or e[:10] >= '2026-12-22'):
            print(f'REFUSED {src}: entry "{e.splitlines()[0][:60]}" still has TODO lines'); return 1
    for e in [x for x in es if x[:10] == day]:
        miss, packs = missing(e)
        if miss: print(f'REFUSED {src}: entry "{e.splitlines()[0][:60]}" leaves unanswered: ' + ', '.join(miss)); return 1
    miss, packs = missing(es[-1])
    print(f'ok {src}: every entry of {day} complete (last: core + packs {",".join(packs) or "none"})'); return 0
if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == 'new':
        packs = a[a.index('--packs') + 1].split(',') if '--packs' in a else []; what = a[a.index('--what') + 1] if '--what' in a else ''
        bad = [p for p in packs if p not in PACKS]
        if bad: sys.exit('unknown pack: ' + ','.join(bad))
        new(a[1], packs, what)
    elif a and a[0] == 'check':
        rc = check_text(open(a[1]).read(), a[1], a[a.index('--mine') + 1] if '--mine' in a else None); g = os.path.join(os.path.dirname(os.path.abspath(a[1])), 'drill_gate.py') if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(a[1])), 'drill_gate.py')) else os.path.join(os.path.dirname(os.path.abspath(a[1])), 'chance_gate.py')   # 22 Dec: chance is never a verdict alone (folder opts in); renamed drill_gate
        if os.path.exists(g): rc = rc or subprocess.run([sys.executable, g]).returncode
        # 22 Dec (the Seat): the relativity script rule also holds in folders with no gate of their own (brigade, parallax, sagar).
        rf = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'DISCO', 'holes', 'rel_fields.py')
        if os.path.exists(rf): rc = rc or subprocess.run([sys.executable, '-I', rf, '--filing', os.path.dirname(os.path.abspath(a[1]))]).returncode
        sys.exit(rc)
    elif a and a[0] == 'check-staged':
        f = a[1]; added = subprocess.run(['git', 'diff', '--cached', '-U0', '--diff-algorithm=patience', '--', f], capture_output=True, text=True).stdout  # 11 Dec: identical lines in a repeated entry were matched to the old entry and read as unanswered; patience keeps the appended block whole
        text = '\n'.join(l[1:] for l in added.splitlines() if l.startswith('+') and not l.startswith('+++'))
        sys.exit(check_text(text, f + ' (staged additions)'))
    else: print(__doc__); sys.exit(2)
