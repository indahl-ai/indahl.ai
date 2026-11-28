"""(THE FLOOR, 7 Oct 2026: looked-at bits in one corner; looks by measure and measure_2 and DARK arms of the same stated time as plain delay; ibm_aachen runs 1091-1093; call FLOOR_CALL_20261007.txt + FLOOR2_CALL_20261007.txt) (P2-I, 6 Oct 2026: TWO STATED LENGTHS ON ONE CHIP IN ONE JOB -- measure and measure_2 looked at by the same clocks; runs 611-613 on ibm_pittsburgh) (BOSTON COPY, 2026-10-04 evening, call hashed first: calls/GOD_TAX_CALL_BOSTON_20261004.txt; was PITTSBURGH COPY of look_wide.py, 2026-10-04: same circuits; chip, run numbers and order seeds only) THE LOOK, WIDE (the operator, by hand, 2026-10-04). One corner of the triangle: the OBSERVER -- one look of ours, timed from three positions in ONE job:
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

CHIP = 'ibm_aachen'; READS = [1, 2, 3]; RUN0 = 1090; SHOTS_J = 400; CAP_S = 45; SEED_ROLES = 20261810     # THE FLOOR (7 Oct): looked-at bits in one corner; DARK arms beside
WINDOWS = [0, 10, 20, 30, 60, 120, 240]; LOOKS = [1, 2, 3, 4, 6, 9]; OWN_WAITS = [10, 20, 40]; STATED_US = 2.18
common.SHOTS = SHOTS_J
for k in READS: common.SEED_ORDER[RUN0 + k] = 202611090 + k
common.code_files = lambda r: ['common.py', 'live.py', os.path.basename(__file__), 'analyze.py']   # §270 fix: the fired file hashes ITSELF
common.ISA_OPS = set(common.ISA_OPS) | {'rz', 'barrier', 'measure_2'}
ROLES = {}


def _realize(dt, w):
    n = int(round(w * 1e-6 / dt / GRID_DT)) * GRID_DT; return n, n * dt * 1e6


common.realize_wait = _realize
common.nominal_real = lambda specs, dt=NOMINAL_DT: {sp['key']: [(_realize(dt, w)[1] if w else 0.0) for w in sp['pre_waits_us']] for sp in specs}
nominal_real = common.nominal_real


def set_roles(n, edges, source):
    """the stopwatch's rule, same seed: emitters in a written-seed order, each at least 3 links from every earlier one; witnesses = bits wired to an emitter;
    far = the rest (here: the looked-at bits)."""
    nb = {q: set() for q in range(n)}
    for a, b in edges:
        if a < n and b < n: nb[a].add(b); nb[b].add(a)
    def near(s):
        d = {s: 0}; qd = deque([s])
        while qd:
            u = qd.popleft()
            if d[u] == 2: continue
            for v in nb[u]:
                if v not in d: d[v] = d[u] + 1; qd.append(v)
        return set(d)
    em, blocked = [], set()
    for q in np.random.default_rng(SEED_ROLES).permutation(n):
        q = int(q)
        if q in blocked or not nb[q]: continue
        em.append(q); blocked |= near(q)
    wit = {w: e for e in em for w in nb[e]}
    ROLES.clear(); ROLES.update({'n': n, 'source': source, 'emitters': sorted(em), 'witness_of': {int(k): int(v) for k, v in wit.items()},
                                 'far': sorted(set(range(n)) - set(em) - set(wit)), 'edges': sorted([sorted(e) for e in {tuple(sorted(e)) for e in edges}])})
    # THE FLOOR (7 Oct): the looked-at bits packed in ONE CORNER (plan x <= 4, y <= 3); clocks re-picked from the rest by the same rule, so most clocks sit 3-8 pitches
    # away with nothing in sight; bits that are neither idle in |0>.
    xy = {}
    for r in range(8):
        for i in range(16): xy[20 * r + i] = (float(i), 2.0 * r)
    E2 = {tuple(sorted(e)) for e in edges if e[0] < n and e[1] < n}
    for q in range(n):
        if q not in xy:
            lo = min(x for e in E2 if q in e for x in e if x != q); xy[q] = (xy[lo][0], xy[lo][1] + 1.0)
    look = sorted(q for q in range(n) if xy[q][0] <= 4 and xy[q][1] <= 3)
    em = [e for e in ROLES['emitters'] if e not in look]
    wit = {w: e for w, e in ROLES['witness_of'].items() if w not in look and e not in look}
    ROLES.update({'emitters': sorted(em), 'witness_of': wit, 'far': look, 'far_idle': sorted(set(range(n)) - set(em) - set(wit) - set(look))})
    return ROLES


def _family_edges():
    return json.load(open(os.path.join(HERE, 'data', 'reads', 'layout_156_family.json')))['edges']


def specs():
    sp = [{'key': f'T{t}|{h}', 'start': 'MID', 'pre_waits_us': [t], 'hand': h, 'looks_far': 0} for t in WINDOWS for h in ('X', 'Y')]
    sp += [{'key': f'K{k}|{h}', 'start': 'MID', 'pre_waits_us': [0] * (k + 1), 'hand': h, 'looks_far': k} for k in LOOKS for h in ('X', 'Y')]
    sp += [{'key': f'K2{k}|{h}', 'start': 'MID', 'pre_waits_us': [0] * (k + 1), 'hand': h, 'looks_far': k, 'meas2': True} for k in LOOKS for h in ('X', 'Y')]
    # THE DARK ARMS (7 Oct): the SAME stated time laid as plain delay, no measurement -- k x the maker's stated measure length (2.18 us on Pittsburgh)
    sp += [{'key': f'D{k}|{h}', 'start': 'MID', 'pre_waits_us': [round(k * STATED_US, 4)], 'hand': h, 'looks_far': 0} for k in LOOKS for h in ('X', 'Y')]
    sp += [{'key': f'A2{k}', 'start': 'ON', 'pre_waits_us': [0] * (k + 1), 'hand': None, 'looks_far': k, 'own': True, 'meas2': True} for k in LOOKS]
    sp += [{'key': f'A{k}', 'start': 'ON', 'pre_waits_us': [0] * (k + 1), 'hand': None, 'looks_far': k, 'own': True} for k in LOOKS]
    sp += [{'key': f'AW{t}', 'start': 'ON', 'pre_waits_us': [t], 'hand': None, 'looks_far': 0, 'own': True} for t in OWN_WAITS]
    return sp + [{'key': 'F0', 'start': 'OFF', 'pre_waits_us': [0], 'hand': None, 'looks_far': 0}, {'key': 'F1', 'start': 'ON', 'pre_waits_us': [0], 'hand': None, 'looks_far': 0}]


DRY = False


def _look(qc, q, clbit, sp):
    if sp.get('meas2') and not DRY:                     # the simulator (dry run only) has no measure_2: it gets a plain measure
        from qiskit_ibm_runtime.circuit import MidCircuitMeasure
        qc.append(MidCircuitMeasure(), [q], [clbit])
    else:
        qc.measure(q, clbit)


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
                for q in Fr: _look(qc, q, regs[i][qs.index(q)], sp)
        qc.barrier(qs)
    elif sp['key'] != 'F0':
        if E: qc.x(E)
        if Wt: qc.sx(Wt)
        qc.barrier(qs)
        if sp['looks_far'] == 0:
            t = sp['pre_waits_us'][0]
            if t:
                n, us = _realize(dt, t); qc.delay(n, qs, unit='dt'); real = [us]
        else:
            for i in range(sp['looks_far']):
                for q in Fr: _look(qc, q, regs[i][qs.index(q)], sp)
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
            if i.operation.name in ('measure', 'measure_2'): per[qc.find_bit(i.clbits[0]).registers[0][0].name].add(qc.find_bit(i.qubits[0]).index)
        if len(per[regs[-1]]) != nq: raise RuntimeError(f"{c['key']}: final look reads {len(per[regs[-1]])} bits, want {nq}")
        mids = [per[r] for r in regs[:-1]]
        if len(mids) != s['looks_far'] or any(m != mids[0] for m in mids) or (mids and not mids[0] <= far):
            raise RuntimeError(f"{c['key']}: mid-window looks are not the same far bits every time")


_orig_cfg = common.chip_config


def _cfg(be):
    c = be.configuration(); set_roles(int(c.n_qubits), [list(e) for e in c.coupling_map], f'{CHIP} static configuration, read at fire')
    json.dump(ROLES, open(os.path.join(HERE, 'data', 'reads', f'floor_roles_{CHIP}.json'), 'w'))
    timing = {}
    for k in ('dt', 'dtm', 'rep_delay_range', 'default_rep_delay', 'meas_map', 'timing_constraints', 'measure_esp_enabled', 'dynamic_reprate_enabled', 'meas_levels', 'acquisition_latency', 'conditional_latency', 'parametric_pulses', 'processor_type', 'supported_instructions'):
        try:
            v = getattr(c, k, None); json.dumps(v, default=str); timing[k] = v
        except Exception as ex: timing[k] = f'unreadable: {ex}'
    json.dump({'chip': CHIP, 'read_at': now_iso(), 'what': "the maker's published timing numbers in the static configuration (read with the chip's size at the instant of firing; no extra request)", 'fields': timing},
              open(os.path.join(HERE, 'data', 'reads', f'{CHIP}_config_timing_twolengths.json'), 'w'), indent=1, default=str)
    try:                                                       # the maker's stated lengths of both looks, read at the instant of firing
        import statistics as _S
        t = be.target; L = {}
        for n in ('measure', 'measure_2'):
            d = [t[n][q].duration for q in t[n] if t[n][q] is not None and t[n][q].duration]
            L[n] = _S.median(d) * 1e6 if d else None
        json.dump(L, open(os.path.join(HERE, 'data', 'reads', f'{CHIP}_stated_lengths_twolengths.json'), 'w'))
    except Exception as ex:
        print('stated lengths unreadable at fire:', ex)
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
JOB_TAG = 'p2i-two-lengths'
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
    elif a.dry_run:
        DRY = True; dry_run(RUN0 + 1, sp, 'ibm_drylook', 'blank', 60, None, 0.95, None, None)
    elif a.fire:
        common.blind_groups = _all_bits
        fire(RUN0 + a.read, sp, CHIP, 'blank', None, a.confirm_submit)
    else: ap.print_help()
