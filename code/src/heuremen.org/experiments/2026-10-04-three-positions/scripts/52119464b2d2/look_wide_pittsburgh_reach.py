"""(REACH MAP, PITTSBURGH, 7 Oct 2026: two sets of eight single sources, each set spread >= 6 pitches apart, looked at together (kicks add and reach ~2-3 pitches, so each clock hears its own nearest source); every clock half-way, every emitter |1>; k = 1 / 2 / 4; idle at matched times -> the kick per (source, clock, distance) pair and every clock's short-time turn (the alias check on a second chip). runs 1271-1273; call REACH_CALL_20261007.txt; was: CLOCK 81 B, KINGSTON, 7 Oct 2026: where the rest of clock 81's 1.5 rad comes from (§442: 83 alone gives ~1/7). The flipbook32's roles exactly; prep P = the flipbook32's whole chip (every emitter |1>, every clock half-way) or Q = only 81 half-way and 82 |1>; looked-at set A = all 20 face bits, B = the face without 83, C = 83 alone; k = 1 / 2 / 4; idle and laid windows per prep. runs 1261-1263; call CLOCK81B_CALL_20261007.txt; was: CLOCK 81, KINGSTON, 7 Oct 2026: one clock (81), its emitter / middle bit (82), the ONE looked-at bit it sees (83, two pitches off). Clock 81 took +1549 mrad per look in the flipbook32. Arms: the middle held |1> (M1) or |0> (M0); 83 looked at k = 1 / 2 / 4 times; idle arms at k x stated per middle state; laid windows per middle state. Does the kick come through the middle? runs 1251-1253; call CLOCK81_CALL_20261007.txt; was: WIRE PAINT, KINGSTON, 7 Oct 2026: the four state-dark flowers painted one colour each (|0> / half-way / |1>), the colours ROTATED across the flowers in three arms of one job (every colour in every place), looking and dark arms per rotation, idle arms at the same times -- enough WIRED clocks per colour to read the picture's colour on the wire vs in sight; runs 1211-1213; call WIREPAINT_CALL_20261007.txt; was: SPACED LOOKS, KINGSTON, 7 Oct 2026: the state-dark flowers with the looks SPACED 3 us apart (G arms) beside back-to-back (K/S1/SH) and dark arms matched to both total times -- does a look cost the same when the readout has time to ring down? runs 1201-1203; call SPACED_CALL_20261007.txt; was: STATE-DARK FLOWERS, KINGSTON, 7 Oct 2026: the superposition flowers PLUS dark arms per state (looked-at bits held |0> / |1> / half-way for the same time with no looks) -- is the state order the looking or the always-on ZZ pull read on a |0> ruler?; runs 1191-1193; call STATEDARK_CALL_20261007.txt; was: SUPERPOSITION FLOWERS ON IBM_KINGSTON, runs 1101-1103, call RAIN_CALL_20261007.txt; was: SUPERPOSITION FLOWERS, 7 Oct 2026: the Aachen flowers with the looked-at bits also prepared in |1> and HALF-WAY before the looks (S1 / SH arms beside K = |0>); runs 981-983, cap 45 s; call SUPERFLOWERS_CALL_20261007.txt. Was: CLUSTER, AACHEN COPY of the Fez flowers, 7 Oct 2026, runs 961-963, call FLOWERS3_CALL_20261007.txt; was: CLUSTER, FEZ, 7 Oct 2026: seed A roles but the looks laid only on far bits gathered around four clocks -- the ladder's top on IBM readout; runs 921-923, cap 35 s; call SEEDB_CLUSTER_CALL_20261007.txt) (OURS-OR-EVERYONE COPY, 6 Oct evening: look_wide_fez.py with RUN0 670 and order seeds 202610670+k ONLY. Fez: our last look 4 Oct 18:13.) (FEZ COPY, 2026-10-04 evening, calls hashed first: calls/IBM_FEZ_CALLS_20261004.txt; was PITTSBURGH COPY of look_wide.py, 2026-10-04: same circuits; chip, run numbers and order seeds only) THE LOOK, WIDE (the operator, by hand, 2026-10-04). One corner of the triangle: the OBSERVER -- one look of ours, timed from three positions in ONE job:
  the maker's stated length (the chip's static configuration, read at fire);
  the CLOCKS: every bit wired to an emitter is held half-way and left to tick (read on two hands a quarter-turn apart) while the far bits are looked at
    1 / 2 / 3 / 4 / 6 / 9 times back-to-back, and over laid windows of 0 / 10 / 20 / 30 / 60 / 120 / 240 us (the clock's own rate and curve);
  the LOOKED-AT bit's own fading: the far bits start ON and are looked at 1 / 2 / 3 / 4 / 6 / 9 times, against their plain fading over 10 / 20 / 40 us.
Built from looktime.py (same role rule, same role seed). Nothing is parked on a number of ours: the look counts and windows run through the old 3 / 9 and 0-120 and past them.
ibm_pittsburgh (the chip of the old look work: same method question, same chip), every bit plays a part. THREE reads, one at a time; each = 37 circuits x 400 shots.
Brake: 3.0 s overhead + sequence, 1.25 margin, capped at CAP_S.
  python look_wide.py --print-estimate | --freeze-all | --dry-run | --usage | --fire --read K [--confirm-submit]      (K = 1..3)"""
import argparse, json, math, os, sys
from collections import deque
import numpy as np
import common
from common import *

CHIP = 'ibm_pittsburgh'; READS = [1, 2, 3]; RUN0 = 1270; SHOTS_J = 400; CAP_S = 45; SEED_ROLES = 20261810     # seed A roles, then CLUSTERED looking (below)
WINDOWS = [0, 10, 20, 30]; LOOKS = [1, 2, 4]; OWN_WAITS = [10, 20, 40]; STATED_US = 2.18
common.SHOTS = SHOTS_J
for k in READS: common.SEED_ORDER[RUN0 + k] = 202611270 + k
common.code_files = lambda r: ['common.py', 'live.py', 'look_wide_pittsburgh_reach.py', 'analyze.py']
common.ISA_OPS = set(common.ISA_OPS) | {'rz', 'barrier'}
ROLES = {}


def _realize(dt, w):
    n = int(round(w * 1e-6 / dt / GRID_DT)) * GRID_DT; return n, n * dt * 1e6


common.realize_wait = _realize
common.nominal_real = lambda specs, dt=NOMINAL_DT: {sp['key']: [(_realize(dt, w)[1] if w else 0.0) for w in sp['pre_waits_us']] for sp in specs}
nominal_real = common.nominal_real


def set_roles(n, edges, source):
    """REACH: the chip's own seed-A roles (lookwide_roles_ibm_pittsburgh.json: emitters, clocks, far bits); two SOURCE SETS of eight far bits, each >= 6 plan pitches apart,
    drawn by a written seed. Only the sources are ever looked at."""
    R = json.load(open(os.path.join(HERE, 'data', 'reads', 'lookwide_roles_ibm_pittsburgh.json')))
    if R['n'] != n: raise RuntimeError('roles do not fit')
    xy = {}
    for r in range(8):
        for i in range(16): xy[20 * r + i] = (float(i), 2.0 * r)
    E2 = {tuple(sorted(e)) for e in edges if e[0] < n and e[1] < n}
    for q in range(n):
        if q not in xy: lo = min(x for e in E2 if q in e for x in e if x != q); xy[q] = (xy[lo][0], xy[lo][1] + 1.0)
    d = lambda a, b: ((xy[a][0] - xy[b][0]) ** 2 + (xy[a][1] - xy[b][1]) ** 2) ** 0.5
    rng = np.random.default_rng(20261271); sets = []
    for _ in range(2):
        used = {q for s_ in sets for q in s_}; S = []
        for f in rng.permutation(R['far']):
            f = int(f)
            if f not in used and all(d(f, g) >= 6.0 for g in S): S.append(f)
            if len(S) == 8: break
        sets.append(sorted(S))
    ROLES.clear(); ROLES.update(R); ROLES['witness_of'] = {int(k): int(v) for k, v in R['witness_of'].items()}; ROLES['source_sets'] = sets; ROLES['source'] = source + ' | seed-A roles + two source sets'
    return ROLES


def _family_edges():
    return json.load(open(os.path.join(HERE, 'data', 'reads', 'layout_156_family.json')))['edges']


def specs():
    sp = [{'key': f'T{t}|{h}', 'start': 'MID', 'pre_waits_us': [t], 'hand': h, 'looks_far': 0} for t in WINDOWS for h in ('X', 'Y')]
    sp += [{'key': f'D{k}|{h}', 'start': 'MID', 'pre_waits_us': [round(k * STATED_US, 4)], 'hand': h, 'looks_far': 0} for k in LOOKS for h in ('X', 'Y')]
    for si in (0, 1):
        sp += [{'key': f'S{si}L{k}|{h}', 'start': 'MID', 'pre_waits_us': [0] * (k + 1), 'hand': h, 'looks_far': k, 'sset': si} for k in LOOKS for h in ('X', 'Y')]
    return sp + [{'key': 'F0', 'start': 'OFF', 'pre_waits_us': [0], 'hand': None, 'looks_far': 0}, {'key': 'F1', 'start': 'ON', 'pre_waits_us': [0], 'hand': None, 'looks_far': 0}]


def _build_circuit(n_qubits, dt, all_q, sp):
    from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
    if not ROLES or ROLES.get('n') != n_qubits: set_roles(n_qubits, _family_edges(), 'family layout (local snapshot)')
    qs = list(all_q); E = [q for q in qs if q in set(ROLES['emitters'])]; Wt = [q for q in qs if q in ROLES['witness_of']]; Fr = [q for q in qs if q in set(ROLES['far'])]
    nreg = len(sp['pre_waits_us']); regs = [ClassicalRegister(len(qs), f'L{i + 1}') for i in range(nreg)]
    qc = QuantumCircuit(QuantumRegister(n_qubits, 'q'), name=sp['key'])
    for r in regs: qc.add_register(r)
    real = [0.0] * nreg
    if sp['key'] == 'F1': qc.x(qs)
    elif sp.get('own'):                                                   # the looked-at bits' own clock: far bits ON, everyone else left OFF
        if Fr: qc.x(Fr)
        qc.barrier(qs)
        if sp['looks_far'] == 0:
            n, us = _realize(dt, sp['pre_waits_us'][0]); qc.delay(n, qs, unit='dt'); real = [us]
        else:
            for i in range(sp['looks_far']):
                for q in Fr: qc.measure(q, regs[i][qs.index(q)])
        qc.barrier(qs)
    elif sp['key'] != 'F0':
        if E: qc.x(E)
        if Wt: qc.sx(Wt)
        if 'sset' in sp: Fr = [q for q in Fr if q in set(ROLES['source_sets'][sp['sset']])]      # REACH: only this set's eight sources are looked at
        if Fr and sp.get('far_prep') == '1': qc.x(Fr)
        if Fr and sp.get('far_prep') == 'H': qc.sx(Fr)
        if Fr and str(sp.get('far_prep', '')).startswith('ROT'):                # WIRE PAINT: each flower its own colour, rotated by the arm
            r = int(sp['far_prep'][3:]); fo = ROLES['flower_of']
            ones = [q for q in Fr if PAINT[(fo[q] + r) % 3] == '1']; halves = [q for q in Fr if PAINT[(fo[q] + r) % 3] == 'H']
            if ones: qc.x(ones)
            if halves: qc.sx(halves)
        qc.barrier(qs)
        if sp['looks_far'] == 0:
            t = sp['pre_waits_us'][0]
            if t:
                n, us = _realize(dt, t); qc.delay(n, qs, unit='dt'); real = [us]
        else:
            for i in range(sp['looks_far']):
                for q in Fr: qc.measure(q, regs[i][qs.index(q)])
                if sp.get('gap_us') and i < sp['looks_far'] - 1:          # SPACED: plain delay on every bit between consecutive looks
                    qc.barrier(qs); n, us = _realize(dt, sp['gap_us']); qc.delay(n, qs, unit='dt'); real[i + 1] = us; qc.barrier(qs)
        qc.barrier(qs)
        if Wt:
            if sp['hand'] == 'Y': qc.rz(math.pi / 2, Wt)
            qc.sx(Wt)
        qc.barrier(qs)
    for j, q in enumerate(qs): qc.measure(q, regs[-1][j])
    return qc, real


def _check_ledger(T, ledger, nq):
    """final register: every bit looked at once. look arms: each mid register holds the SAME set of bits, and every one of them is a far bit."""
    if set(T) != {c['key'] for c in ledger['circuits']}: raise RuntimeError('circuit set differs from the ledger')
    by = {s['key']: s for s in specs()}; far = set(ROLES['far'])
    for c in ledger['circuits']:
        qc = T[c['key']]; s = by[c['key']]; regs = [r.name for r in qc.cregs]
        if regs != [f'L{k + 1}' for k in range(c['n_looks'])]: raise RuntimeError(f"{c['key']}: registers {regs}")
        per = {r: set() for r in regs}
        for i in qc.data:
            if i.operation.name == 'measure': per[qc.find_bit(i.clbits[0]).registers[0][0].name].add(qc.find_bit(i.qubits[0]).index)
        if len(per[regs[-1]]) != nq: raise RuntimeError(f"{c['key']}: final look reads {len(per[regs[-1]])} bits, want {nq}")
        mids = [per[r] for r in regs[:-1]]
        if len(mids) != s['looks_far'] or any(m != mids[0] for m in mids) or (mids and not mids[0] <= far):
            raise RuntimeError(f"{c['key']}: mid-window looks are not the same far bits every time")


_orig_cfg = common.chip_config


def _cfg(be):
    c = be.configuration(); set_roles(int(c.n_qubits), [list(e) for e in c.coupling_map], f'{CHIP} static configuration, read at fire')
    json.dump(ROLES, open(os.path.join(HERE, 'data', 'reads', f'lookwide_roles_reach_{CHIP}.json'), 'w'))
    timing = {}
    for k in ('dt', 'dtm', 'rep_delay_range', 'default_rep_delay', 'meas_map', 'timing_constraints', 'measure_esp_enabled', 'dynamic_reprate_enabled', 'meas_levels', 'acquisition_latency', 'conditional_latency', 'parametric_pulses', 'processor_type', 'supported_instructions'):
        try:
            v = getattr(c, k, None); json.dumps(v, default=str); timing[k] = v
        except Exception as ex: timing[k] = f'unreadable: {ex}'
    json.dump({'chip': CHIP, 'read_at': now_iso(), 'what': "the maker's published timing numbers in the static configuration (read with the chip's size at the instant of firing; no extra request)", 'fields': timing},
              open(os.path.join(HERE, 'data', 'reads', f'{CHIP}_config_timing_lookwide.json'), 'w'), indent=1, default=str)
    return _orig_cfg(be)


common.build_circuit = _build_circuit
common.check_ledger_vs_circuits = _check_ledger
common.chip_config = _cfg


def _all_bits(n):
    g = [list(range(i, min(i + 3, n))) for i in range(0, n, 3)]
    return {'groups': g, 'all_q': list(range(n)), 'seed': None, 'how': 'EVERY bit of the chip (roles by written seed from the wiring; no usability check)'}


def _check(chip, box):
    if chip not in (CHIP, 'ibm_drylook') or box != 'blank': sys.exit(f'REFUSED: the wide look run fires on {CHIP} only, blind path.')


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
    ap.add_argument('--read', type=int, choices=READS)
    a = ap.parse_args(); sp = specs()
    if a.usage:
        import live
        live.install_guard(set(), allow_submit=False); svc, tok = live.open_service(); print({k: v for k, v in svc.usage().items() if k.startswith('usage')})
        live.log_read('WIDE LOOK RUN: account-level usage read; no chip named')
    elif a.print_estimate: print_est('wide look read', _est()); print('circuits', len(sp)); print('guard needs', common.SAFETY * _est()['per_job_total_s'], 's per read')
    elif a.freeze_all:
        for k in READS:
            p = freeze_path(RUN0 + k, CHIP)
            if os.path.exists(p): sys.exit(f'{p} exists')
            info = freeze_info(RUN0 + k, sp, CHIP, 'blank'); info.update({'source': 'none (BLIND: code only; no account contact)', 'frozen_at': now_iso(), 'read': k, 'shots_per_circuit': SHOTS_J})
            json.dump(info, open(p, 'w'), indent=1)
        print('FROZEN wide look reads 1-3 on', CHIP, info['frozen_at'])
    elif a.dry_run: dry_run(RUN0 + 1, sp, 'ibm_drylook', 'blank', 60, None, 0.95, None, None)
    elif a.fire:
        common.blind_groups = _all_bits
        fire(RUN0 + a.read, sp, CHIP, 'blank', None, a.confirm_submit)
    else: ap.print_help()
