"""(AACHEN TWO READ 3 RE-FIRE, 7 Oct 2026: run 873 was cancelled by our own 25 s cap; read 3 fires as run 878 with 873's shot order, cap 35 s) (AACHEN COPY, 7 Oct 2026: chip ibm_aachen (eu-de instance via IBM_CRN), run numbers and order seeds only; call darkwave_disco/calls/AACHEN_CALL_20261007.txt) (BOSTON THIRD TIME SET, 5 Oct: runs 481-485 back to back -- do our own looks move TWO's pace, to read whether TWO's pace keeps falling job to job -- a hat, no call) (BOSTON COPY, call hashed first: calls/SPECIALIST_NUMBERS_BOSTON_20261004.txt; was PITTSBURGH COPY of time_wide.py, 2026-10-04: same circuits; chip, run numbers and order seeds only) THE TIME RUN, WIDE (the operator, by hand, 2026-10-04). One corner of the triangle: TIME -- the clocks on one bit, read side by side, with the ruler read as an object.
No number of ours is written for it and nothing is parked on one: the push spacing is swept wide (5 to 150 us) through the old 30 us and far past it both ways.
Every bit of the chip, blind submit path. Each read = 50 circuits x 300 shots, ONE look at the end of each circuit:
  THREE STARTS  OFF / ON / MID (one half-push), each with:
     pushes 0 / 2 back-to-back / 10 back-to-back
     10 pushes spread, a push after every SPACING us, SPACING = 5, 10, 20, 30, 45, 70, 100, 150
  THE RULER, read in the same job (circuit order is shuffled from a written seed, so its copies land at different places in the job):
     ON then a wait of 30 / 100 / 300 / 600 us, THREE copies each (a, b, c): the bit's own fading clock, read three times through the job
     OFF then a wait of 300 / 600 us: the idle OFF bit
     ECHO: half-push, wait/2, push, wait/2, half-push, total wait 30 / 100 / 300 us: the bit's phase clock
Chip: ibm_pittsburgh (the old push run's chip, three reads at 30 us spacing). Reads 1-3 per chip, one at a time.
Brake: 3.0 s overhead + sequence, cap CAP_S, stops on the first job that does not land.
  python time_wide.py --print-estimate | --freeze-all | --dry-run | --usage | --fire --chip C --read K [--confirm-submit]"""
import argparse, json, math, os, sys
import common
from common import *

CHIPS = ['ibm_aachen']; READS = [1, 2, 3]; RUN0 = 875; SHOTS_J = 300; CAP_S = 35
SPACINGS = [5, 10, 20, 30, 45, 70, 100, 150]
RULER_WAITS = [30, 100, 300, 600]; OFF_WAITS = [300, 600]; ECHO_WAITS = [30, 100, 300]
common.SHOTS = SHOTS_J
for k in READS: common.SEED_ORDER[RUN0 + k] = 202610870 + k     # read k keeps run 87k's shot order
common.code_files = lambda r: ['common.py', 'live.py', 'time_wide_aachen_r3b.py', 'analyze.py']
PREP = {'OFF': [], 'ON': ['x'], 'MID': ['sx']}


def _realize(dt, w):
    n = int(round(w * 1e-6 / dt / GRID_DT)) * GRID_DT; return n, n * dt * 1e6


common.realize_wait = _realize
common.nominal_real = lambda specs, dt=NOMINAL_DT: {sp['key']: [(_realize(dt, w)[1] if w else 0.0) for w in sp['pre_waits_us']] for sp in specs}
nominal_real = common.nominal_real


def specs():
    sp = []
    for s in ('OFF', 'ON', 'MID'):
        sp += [{'key': f'{s}|p0', 'kind': 'push', 'start': s, 'pre_waits_us': [0], 'pushes': 0, 'spread': False},
               {'key': f'{s}|p2', 'kind': 'push', 'start': s, 'pre_waits_us': [0], 'pushes': 2, 'spread': False},
               {'key': f'{s}|p10', 'kind': 'push', 'start': s, 'pre_waits_us': [0], 'pushes': 10, 'spread': False}]
        sp += [{'key': f'{s}|s10@{g}', 'kind': 'push', 'start': s, 'pre_waits_us': [10 * g], 'pushes': 10, 'spread': True} for g in SPACINGS]
    for c in 'abc':
        sp += [{'key': f'RULER|ON|n{w}|{c}', 'kind': 'wait', 'start': 'ON', 'pre_waits_us': [w], 'pushes': 0, 'spread': False} for w in RULER_WAITS]
    sp += [{'key': f'RULER|OFF|n{w}', 'kind': 'wait', 'start': 'OFF', 'pre_waits_us': [w], 'pushes': 0, 'spread': False} for w in OFF_WAITS]
    sp += [{'key': f'RULER|ECHO|{w}', 'kind': 'echo', 'start': 'MID', 'pre_waits_us': [w], 'pushes': 1, 'spread': False} for w in ECHO_WAITS]
    return sp


def _plain(sp, real=None):
    r = f' (realized {real[0]:.3f} us)' if real and real[0] else ''
    if sp['kind'] == 'echo': body = f"half-push, wait {sp['pre_waits_us'][0] / 2} us, push, wait {sp['pre_waits_us'][0] / 2} us, half-push{r}"
    elif sp['spread']: body = f"{sp['pushes']} pushes, one every {sp['pre_waits_us'][0] / sp['pushes']:g} us (total {sp['pre_waits_us'][0]} us){r}"
    elif sp['pushes']: body = f"{sp['pushes']} pushes back to back"
    elif sp['pre_waits_us'][0]: body = f"wait {sp['pre_waits_us'][0]} us{r}"
    else: body = 'nothing'
    return f"MACHINE RESET (init_qubits, the maker's own action) {MACHINE_RESET_WHEN}; START {sp['start']}; {body}; LOOK 1 [0 look(s) of ours before it (after the machine's reset)]"


common.plain_words = _plain


def _build_circuit(n_qubits, dt, all_q, sp):
    from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
    qc = QuantumCircuit(QuantumRegister(n_qubits, 'q'), name=sp['key']); reg = ClassicalRegister(len(all_q), 'L1'); qc.add_register(reg); qs = list(all_q)
    for g in PREP[sp['start']]: getattr(qc, g)(qs)
    w = sp['pre_waits_us'][0]
    if sp['kind'] == 'echo':
        half, us = _realize(dt, w / 2); qc.delay(half, qs, unit='dt'); qc.x(qs); qc.delay(half, qs, unit='dt'); qc.sx(qs); real = [2 * us]
    elif sp['spread']:
        seg, us = _realize(dt, w / sp['pushes'])
        for _ in range(sp['pushes']): qc.delay(seg, qs, unit='dt'); qc.x(qs)
        real = [us * sp['pushes']]
    else:
        for _ in range(sp['pushes']): qc.x(qs)
        if w: n, us = _realize(dt, w); qc.delay(n, qs, unit='dt'); real = [us]
        else: real = [0.0]
    for j, q in enumerate(qs): qc.measure(q, reg[j])
    return qc, real


def _want(s, nq):
    if s['kind'] == 'echo': return {'x': nq, 'sx': 2 * nq, 'delay': 2 * nq}
    return {'x': nq * (s['pushes'] + (1 if s['start'] == 'ON' else 0)), 'sx': nq * (1 if s['start'] == 'MID' else 0),
            'delay': nq * (s['pushes'] if s['spread'] else (1 if s['pre_waits_us'][0] else 0))}


def _check_ledger(T, ledger, nq):
    if set(T) != {c['key'] for c in ledger['circuits']}: raise RuntimeError('circuit set differs from the ledger')
    by = {s['key']: s for s in specs()}
    for c in ledger['circuits']:
        qc = T[c['key']]; want = _want(by[c['key']], nq); cnt = lambda n: sum(1 for i in qc.data if i.operation.name == n)
        got = {g: cnt(g) for g in want}
        if cnt('measure') != nq or got != want or [r.name for r in qc.cregs] != ['L1']:
            raise RuntimeError(f"ledger mismatch in {c['key']}: measure {cnt('measure')} got {got} want {want}")


common.build_circuit = _build_circuit
common.check_ledger_vs_circuits = _check_ledger


def _all_bits(n):
    g = [list(range(i, min(i + 3, n))) for i in range(0, n, 3)]
    return {'groups': g, 'all_q': list(range(n)), 'seed': None, 'how': 'EVERY bit of the chip (no draw, no usability check)'}


def _check(chip, box):
    if chip not in CHIPS + ['ibm_drytime'] or box != 'blank': sys.exit(f'REFUSED: the time run fires on {CHIPS} only, blind path.')


def _est():
    sp = specs(); return estimate(sp, nominal_real(sp), SHOTS_J)


def _cap(remaining, this_worst_s, later_est_sum, this_est_s=None):
    cap = int(min(CAP_S, math.floor(remaining))); parts = {'worst_case_s': this_worst_s, 'remaining_minus_later_s': math.floor(remaining), 'binding': f'fixed cap {CAP_S} s'}
    if this_est_s is not None and cap < this_est_s + 1: parts['too_small'] = True
    return cap, parts


common.check_chip_box = _check
common.earlier_unlanded = lambda chip, run, fire_dir=None: []
common.jobs_to_come = lambda chip, run, fire_dir=None, dt=NOMINAL_DT: (_est()['per_job_total_s'], [])
common.exec_cap = _cap

if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    for f in ('print-estimate', 'freeze-all', 'dry-run', 'usage', 'fire', 'confirm-submit'): ap.add_argument('--' + f, action='store_true')
    ap.add_argument('--read', type=int, choices=READS); ap.add_argument('--chip', choices=CHIPS)
    a = ap.parse_args(); sp = specs()
    if a.usage:
        import live
        live.install_guard(set(), allow_submit=False); svc, tok = live.open_service(); print({k: v for k, v in svc.usage().items() if k.startswith('usage')})
        live.log_read('TIME RUN: account-level usage read; no chip named')
    elif a.print_estimate:
        e = _est(); print_est('time read', e); print('circuits', len(sp), '| guard needs', round(common.SAFETY * e['per_job_total_s'], 1), 's per read | cap', CAP_S)
    elif a.freeze_all:
        for chip in CHIPS:
            for k in READS:
                p = freeze_path(RUN0 + k, chip)
                if os.path.exists(p): sys.exit(f'{p} exists')
                info = freeze_info(RUN0 + k, sp, chip, 'blank'); info.update({'source': 'none (BLIND: code only; no account contact)', 'frozen_at': now_iso(), 'read': k, 'shots_per_circuit': SHOTS_J})
                json.dump(info, open(p, 'w'), indent=1)
        print('FROZEN time reads 1-3 on', CHIPS, info['frozen_at'])
    elif a.dry_run: dry_run(RUN0 + 1, sp, 'ibm_drytime', 'blank', 60, None, 0.95, None, None)
    elif a.fire:
        if not a.chip or not a.read: sys.exit('--fire needs --chip and --read')
        common.blind_groups = _all_bits
        fire(RUN0 + a.read, sp, a.chip, 'blank', None, a.confirm_submit)
    else: ap.print_help()
