"""Granularity and sensitivity checks on IBM's published ibm_fez readout figures (records in force on 21 June 2026),
behind the 4,096 total used in fez_counts_check.py Test B.

Usage:  python fez_granularity_check.py ibm_fez_properties_record_2026-06-21T11-36-49Z.json [second_record.json] > output.txt

What is observed and what is inferred:
  OBSERVED  - which power-of-two steps (1/1024 ... 1/8192) each published figure falls on exactly, and the parity of the
              numerators at 1/8192. IBM's properties files do not record the calibration shot count.
  INFERRED  - the total N behind the figures. Two readings, stated as assumptions:
              (R) raw counts: every figure is k/N exactly. With granularity 1/4096 this gives N = 4096.
              (N) rounded: every figure is round(k/N * 4096)/4096 for some integer k, with ONE N shared by every qubit.
                  The smallest N that can reach every published value is reported (N_min); below it at least one value is unreachable.
  SENSITIVITY - Test B of fez_counts_check.py rerun (a) at N_min with the counts reconstructed as k = round(value * N), and
              (b) for N from 4,097 to 409,600 on the qubits rejected at 4,096, worst case: each published figure first shifted
              half a step (1/8192) toward the observed P(1), then counts reconstructed as k = round(value * N).
Test B: exact 99.9% Clopper-Pearson interval on e0 and e1, P(1) range 0.5 + (e0 - e1)/2, two-sided exact binomial test of
519/1024 at the point of that range nearest the observation. Bonferroni threshold 0.001/156.
"""
import json, sys, platform
from fractions import Fraction
import scipy
from scipy.stats import binom, beta
N_OBS, K1, ALPHA = 1024, 519, 0.001
def cp(k, n, conf=0.999):
    a = (1 - conf) / 2
    return (0.0 if k == 0 else beta.ppf(a, k, n - k + 1), 1.0 if k == n else beta.ppf(1 - a, k + 1, n - k))
def p_two(k, n, p):
    pk = binom.pmf(k, n, p); return min(1.0, sum(binom.pmf(j, n, p) for j in range(n + 1) if binom.pmf(j, n, p) <= pk * (1 + 1e-9)))
def testB(e0, e1, n):
    a0, b0 = cp(round(e0 * n), n); a1, b1 = cp(round(e1 * n), n)
    lo, hi = 0.5 + (a0 - b1) / 2, 0.5 + (b0 - a1) / 2; near = min(max(K1 / N_OBS, lo), hi)
    return p_two(K1, N_OBS, near)
def load(path):
    d = json.load(open(path)); Q = {}
    for i, qq in enumerate(d['qubits']):
        q = {p['name']: p['value'] for p in qq}; Q[i] = (q['prob_meas1_prep0'], q['prob_meas0_prep1'], q.get('readout_error'))
    return d, Q
def exact(v, step): return abs(v * step - round(v * step)) < 1e-9
print('python', platform.python_version(), '| scipy', scipy.__version__)
recs = [load(p) for p in sys.argv[1:]]
for path, (d, Q) in zip(sys.argv[1:], recs):
    vals = [v for i in Q for v in Q[i][:2]]
    print('\nrecord', path, '| last_update_date', d.get('last_update_date'), '| prep figures', len(vals))
    for step in (1024, 2048, 4096, 8192):
        print('  exact multiples of 1/%d: prob_meas1_prep0 %d of %d, prob_meas0_prep1 %d of %d (%d of %d values)' % (step, sum(exact(Q[i][0], step) for i in Q), len(Q), sum(exact(Q[i][1], step) for i in Q), len(Q), sum(exact(v, step) for v in vals), len(vals)))
    odd = sum(round(v * 8192) % 2 for v in vals); print('  numerators at 1/8192: %d odd, %d even' % (odd, len(vals) - odd))
    ro = [Q[i][2] for i in Q if Q[i][2] is not None]
    print('  readout_error exact at 1/8192: %d of %d; equals mean(e0,e1): %d of %d' % (sum(exact(v, 8192) for v in ro), len(ro), sum(abs(Q[i][2] - (Q[i][0] + Q[i][1]) / 2) < 1e-9 for i in Q), len(Q)))
d, Q = recs[0]; vals = sorted({v for i in Q for v in Q[i][:2]})
def reachable(n): return all(any(round(k * 4096 / n) == round(v * 4096) for k in (int(v * n) - 1, int(v * n), int(v * n) + 1, int(v * n) + 2) if 0 <= k <= n) for v in vals)
nmin = next(n for n in range(1, 4097) if reachable(n))
print('\nASSUMPTION (N) rounded to 1/4096, one N for all qubits: smallest N reaching every published value N_min = %d' % nmin)
bonf = ALPHA / len(Q)
rej = {}
for n in (4096, nmin):
    r = [i for i in Q if testB(Q[i][0], Q[i][1], n) < bonf]; rej[n] = r
    print('Test B at N = %d (counts k = round(value * N)): rejected %d of %d: %s' % (n, len(r), len(Q), r))
print('\nWORST CASE for N > 4096 on the qubits rejected at 4096 (each figure shifted 1/8192 toward observed P(1) = %.4f):' % (K1 / N_OBS))
print('N,' + ','.join('p_B_q%d' % i for i in rej[4096]) + ',all_rejected')
worst = 0
for n in (4097, 5000, 8192, 10000, 16384, 40960, 65536, 100000, 204800, 409600):
    ps = []
    for i in rej[4096]:
        e0, e1 = Q[i][0], Q[i][1]; obs = K1 / N_OBS; p = 0.5 + (e0 - e1) / 2; s = 1 / 8192 if obs > p else -1 / 8192
        ps.append(testB(min(1, max(0, e0 + s)), min(1, max(0, e1 - s)), n))
    worst = max(worst, max(ps)); print('%d,' % n + ','.join('%.3e' % x for x in ps) + ',%s' % all(x < bonf for x in ps))
print('largest p across the grid: %.3e | Bonferroni threshold %.3e' % (worst, bonf))
