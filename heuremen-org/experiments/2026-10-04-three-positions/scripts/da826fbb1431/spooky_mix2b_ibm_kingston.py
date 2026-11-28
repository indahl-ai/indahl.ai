"""(SPOOKY MIX BRACKETED, READS 4-6 (runs 1161-1163, same circuits and pairs as 1151-1153; call SPOOKY_MIX2_CALL + MORE_CALL_20261007.txt) (was: SPOOKY MIX BRACKETED, 7 Oct 2026: ENT1 / PROD2 / FLIP2 / ENT3 in ONE job -- MIX (PROD2+FLIP2, 2 CZs) bracketed by tied arms at 1 and 3 CZs; looks 0 / 4 / 6 / 9; runs 1151-1153; call SPOOKY_MIX2_CALL_20261007.txt) (was: SPOOKY MIX ON IBM, KINGSTON, 7 Oct 2026: ENT1 / PROD2 / FLIP2 -- FLIP2 is PROD2 with P in the opposite superposition; the average of PROD2 and FLIP2 is P locally MIXED with no tie; runs 1141-1143; call SPOOKY_MIX_CALL_20261007.txt) (was: SPOOKY ON IBM, KINGSTON, 7 Oct 2026: six pairs on CZ couplers; ENT1 / PROD2 / ENT3 = 1 / 2 / 3 CZs; L looked at k = 0 / 2 / 4 / 6 / 9 times, P never; every other bit a free clock; CHECK arms read <Y_L Z_P>; runs 1131-1133; call SPOOKY_IBM_CALL_20261007.txt) (was: FLOWERS, COUNT WIDE, KINGSTON, 7 Oct 2026: the four flowers' 25 bits looked at up to 32 times; the 37 flower-idle bits held in |0>; every other bit a free clock -- THREE's depth for blind clocks with 0 / 1 / 2 idle neighbours; runs 941-943, cap 35 s; call FLOWERS_COUNT_CALL_20261007.txt) (DAY-2 COPY 7 Oct: count_wide_kingston.py with RUN0 760, order seeds 202610760+k ONLY -- THREE's look row on its second low-side chip, day 2; scored as §329 / §333 / §338: measured look, fitted fade.) (KINGSTON COPY of count_wide.py, 2026-10-04: same circuits, chip and run numbers changed only) THE WITNESS, WIDE (the operator, by hand, 2026-10-04). One corner of the triangle: the WITNESS -- clocks inside the chip, running FREE (nothing driven beside them),
read through a dense count of looks at other bits, and through laid time. Each clock's distance (links) to the nearest looked-at bit is read from the wiring
afterwards (1 / 2 / 3+): the witness at three distances.
  count arms:  every bit that is not looked at is held half-way and left to tick, read on two hands a quarter-turn apart, while the far bits are looked at
               1 / 2 / 3 / 4 / 6 / 8 / 12 / 16 / 24 / 32 times back-to-back (dense, through the old 3 / 9 and past them; capped at 32 so the payload stays
               inside the local machine's memory);
  window arms: the same clocks over laid windows of 0 / 10 / 20 / 30 / 60 / 120 us (their own free curve);
  frame:       everyone OFF / everyone ON.
Built from look_wide.py (same role rule and seed: the far bits are the looked-at bits). ibm_kingston. THREE reads, one at a time; each = 34 circuits x 300 shots.
No number of ours is written for it.
  python count_wide.py --print-estimate | --freeze-all | --dry-run | --usage | --fire --read K [--confirm-submit]      (K = 1..3)"""
import argparse, json, math, os, sys
from collections import deque
import numpy as np
import common
from common import *

CHIP = 'ibm_kingston'; READS = [1, 2, 3]; RUN0 = 1160; SHOTS_J = 400; CAP_S = 45; SEED_ROLES = 20261810     # SPOOKY MIX (7 Oct): + a P-flipped untied arm; PROD2 + FLIP2 averaged = P locally mixed, no tie
WINDOWS = [0, 10, 20, 30, 60, 120]; LOOKS = [1, 2, 3, 4, 6, 8, 12, 16, 24, 32]
common.SHOTS = SHOTS_J
for k in READS: common.SEED_ORDER[RUN0 + k] = 202611160 + k
common.ISA_OPS = set(common.ISA_OPS) | {'rz', 'barrier', 'cz'}
common.code_files = lambda r: ['common.py', 'live.py', 'spooky_mix2b_ibm_kingston.py', 'analyze.py']
common.ISA_OPS = set(common.ISA_OPS) | {'rz', 'barrier'}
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
    xy = {}
    for r in range(8):
        for i in range(16): xy[20 * r + i] = (float(i), 2.0 * r)
    E2 = sorted({tuple(sorted(e)) for e in edges if e[0] < n and e[1] < n})
    for q in range(n):
        if q not in xy:
            lo = min(x for e in E2 if q in e for x in e if x != q); xy[q] = (xy[lo][0], xy[lo][1] + 1.0)
    dist = lambda a, b: ((xy[a][0] - xy[b][0]) ** 2 + (xy[a][1] - xy[b][1]) ** 2) ** 0.5
    pairs = []
    for i in np.random.default_rng(SEED_ROLES + 3).permutation(len(E2)):
        a, b = E2[int(i)]
        if 2 <= xy[a][1] <= 12 and 2 <= xy[a][0] <= 13 and all(min(dist(a, x), dist(b, x)) >= 5.0 for pp in pairs for x in pp): pairs.append((a, b))
        if len(pairs) == 6: break
    ROLES.update({'far': sorted(a for a, b in pairs), 'partner': sorted(b for a, b in pairs), 'pairs': pairs, 'idle': []})
    return ROLES


def _family_edges():
    return json.load(open(os.path.join(HERE, 'data', 'reads', 'layout_156_family.json')))['edges']


def specs():
    sp = [{'key': f'T{t}|{h}', 'start': 'MID', 'pre_waits_us': [t], 'hand': h, 'looks_far': 0} for t in WINDOWS for h in ('X', 'Y')]
    sp += [{'key': f'{a}_{k}|{h}', 'start': 'MID', 'pre_waits_us': [0] * (k + 1), 'hand': h, 'looks_far': k, 'cz': n} for a, n in ARMS for k in SK for h in ('X', 'Y')]
    sp += [{'key': f'CHK_{a}', 'start': 'MID', 'pre_waits_us': [0], 'hand': None, 'looks_far': 0, 'cz': n, 'check': True} for a, n in ARMS]
    return sp + [{'key': 'F0', 'start': 'OFF', 'pre_waits_us': [0], 'hand': None, 'looks_far': 0}, {'key': 'F1', 'start': 'ON', 'pre_waits_us': [0], 'hand': None, 'looks_far': 0}]


ARMS = [('ENT1', 1), ('PROD2', 2), ('FLIP2', 2), ('ENT3', 3)]; SK = [0, 4, 6, 9]


def _build_circuit(n_qubits, dt, all_q, sp):
    from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
    if not ROLES or ROLES.get('n') != n_qubits: set_roles(n_qubits, _family_edges(), 'family layout (local snapshot)')
    qs = list(all_q); E = [q for q in qs if q in set(ROLES['emitters'])]; Wt = [q for q in qs if q in ROLES['witness_of']]; Fr = [q for q in qs if q in set(ROLES['far'])]
    nreg = len(sp['pre_waits_us']); regs = [ClassicalRegister(len(qs), f'L{i + 1}') for i in range(nreg)]
    qc = QuantumCircuit(QuantumRegister(n_qubits, 'q'), name=sp['key'])
    for r in regs: qc.add_register(r)
    real = [0.0] * nreg
    if sp['key'] == 'F1': qc.x(qs)
    elif sp['key'] != 'F0':
        Ls = [q for q in qs if q in set(ROLES['far'])]; Ps = [q for q in qs if q in set(ROLES['partner'])]
        PR = [(a, b) for a, b in ROLES['pairs'] if a in set(qs) and b in set(qs)]
        Wt = [q for q in qs if q not in set(Ls) and q not in set(Ps)] if not sp.get('check') else []   # FREE clocks: every bit outside the pairs, half-way
        if Wt: qc.sx(Wt)
        if sp.get('cz') is not None:
            if Ls + Ps: qc.sx(Ls + Ps)                                         # both of each pair half-way
            if sp['key'].startswith(('FLIP2', 'CHK_FLIP2')) and Ps: qc.rz(math.pi, Ps)    # FLIP2: P in the OPPOSITE superposition (-Y -> +Y); averaged with PROD2 = P mixed
            for _ in range(sp['cz']):
                for a, b in PR: qc.cz(a, b)                                    # 1 CZ ties them, 2 untie, 3 tie again
            if sp.get('check') and Ls: qc.sx(Ls)                                      # CHECK: L read in its Y basis, P in Z: <Y_L Z_P> -> +-1 tied, 0 untied
        qc.barrier(qs)
        if sp['looks_far'] == 0:
            t = sp['pre_waits_us'][0]
            if t:
                n, us = _realize(dt, t); qc.delay(n, qs, unit='dt'); real = [us]
        else:
            for i in range(sp['looks_far']):
                for q in Fr: qc.measure(q, regs[i][qs.index(q)])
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
    json.dump(ROLES, open(os.path.join(HERE, 'data', 'reads', f'spooky_mix2_roles_{CHIP}.json'), 'w'))
    timing = {}
    for k in ('dt', 'dtm', 'rep_delay_range', 'default_rep_delay', 'meas_map', 'timing_constraints', 'measure_esp_enabled', 'dynamic_reprate_enabled', 'meas_levels', 'acquisition_latency', 'conditional_latency', 'parametric_pulses', 'processor_type', 'supported_instructions'):
        try:
            v = getattr(c, k, None); json.dumps(v, default=str); timing[k] = v
        except Exception as ex: timing[k] = f'unreadable: {ex}'
    json.dump({'chip': CHIP, 'read_at': now_iso(), 'what': "the maker's published timing numbers in the static configuration (read with the chip's size at the instant of firing; no extra request)", 'fields': timing},
              open(os.path.join(HERE, 'data', 'reads', f'{CHIP}_config_timing_countwide.json'), 'w'), indent=1, default=str)
    return _orig_cfg(be)


common.build_circuit = _build_circuit
common.check_ledger_vs_circuits = _check_ledger
common.chip_config = _cfg


def _all_bits(n):
    g = [list(range(i, min(i + 3, n))) for i in range(0, n, 3)]
    return {'groups': g, 'all_q': list(range(n)), 'seed': None, 'how': 'EVERY bit of the chip (roles by written seed from the wiring; no usability check)'}


def _check(chip, box):
    if chip not in (CHIP, 'ibm_drycount') or box != 'blank': sys.exit(f'REFUSED: the wide witness run fires on {CHIP} only, blind path.')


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
        live.log_read('WIDE WITNESS RUN: account-level usage read; no chip named')
    elif a.print_estimate: print_est('wide witness read', _est()); print('circuits', len(sp)); print('guard needs', common.SAFETY * _est()['per_job_total_s'], 's per read')
    elif a.freeze_all:
        for k in READS:
            p = freeze_path(RUN0 + k, CHIP)
            if os.path.exists(p): sys.exit(f'{p} exists')
            info = freeze_info(RUN0 + k, sp, CHIP, 'blank'); info.update({'source': 'none (BLIND: code only; no account contact)', 'frozen_at': now_iso(), 'read': k, 'shots_per_circuit': SHOTS_J})
            json.dump(info, open(p, 'w'), indent=1)
        print('FROZEN wide witness reads 1-3 on', CHIP, info['frozen_at'])
    elif a.dry_run: dry_run(RUN0 + 1, sp, 'ibm_drycount', 'blank', 60, None, 0.95, None, None)
    elif a.fire:
        common.blind_groups = _all_bits
        fire(RUN0 + a.read, sp, CHIP, 'blank', None, a.confirm_submit)
    else: ap.print_help()
