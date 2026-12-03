"""Compare 519 ones in 1,024 Hadamard-and-measure shots (job d8ruu4mgbcrc73f513r0, ibm_fez, created 2026-06-21 14:02:58 UTC)
with IBM's published readout figures for every qubit of ibm_fez.

Usage:  python fez_counts_check.py ibm_fez_properties_record_2026-06-21T11-36-49Z.json [second_record.json] > output.txt

Input: IBM's backend properties JSON as published (backend.properties().to_dict() form). Each readout entry keeps IBM's own date.
Method:
  e0 = prob_meas1_prep0, e1 = prob_meas0_prep1;  predicted P(1) = 0.5 + (e0 - e1)/2  (Hadamard gate error ignored).
  TEST A (point estimate): exact two-sided binomial test of 519/1024 against the predicted P(1).
  TEST B (calibration uncertainty included): IBM's figures are counts out of 4,096 shots. Each gets an exact 99.9% Clopper-Pearson
          interval, giving a range of P(1). The test is run against the point of that range nearest to 519/1024 (the most favourable
          value IBM's own uncertainty allows), so a rejection under B holds for every P(1) in the range.
  Family of 156 qubits, alpha 0.001, Bonferroni threshold alpha/156.
"""
import json, sys, math, platform
import scipy
from scipy.stats import binom, beta
N, K1, IBM_SHOTS, ALPHA = 1024, 519, 4096, 0.001
def cp(k, n, conf=0.999):
    a = (1 - conf) / 2
    return (0.0 if k == 0 else beta.ppf(a, k, n - k + 1), 1.0 if k == n else beta.ppf(1 - a, k + 1, n - k))
def p_two_sided(k, n, p):
    pk = binom.pmf(k, n, p); return min(1.0, sum(binom.pmf(j, n, p) for j in range(n + 1) if binom.pmf(j, n, p) <= pk * (1 + 1e-9)))
def readout(path):
    d = json.load(open(path)); Q = {}
    for i, qq in enumerate(d['qubits']):
        q = {p['name']: p for p in qq}
        Q[i] = (q['prob_meas1_prep0']['value'], q['prob_meas0_prep1']['value'], q['prob_meas1_prep0'].get('date'), q['prob_meas0_prep1'].get('date'))
    return d, Q
print('python', platform.python_version(), '| scipy', scipy.__version__)
d, Q = readout(sys.argv[1]); print('properties file:', sys.argv[1], '| last_update_date:', d.get('last_update_date'))
if len(sys.argv) > 2:
    d2, Q2 = readout(sys.argv[2]); same = all(Q[i][:2] == Q2[i][:2] for i in Q)
    print('second file:', sys.argv[2], '| last_update_date:', d2.get('last_update_date'), '| readout figures identical:', same)
bonf = ALPHA / len(Q); obs = K1 / N
print('observed P(1) = %d/%d = %.4f | Bonferroni threshold %.3e (alpha %.3g over %d qubits)' % (K1, N, obs, bonf, ALPHA, len(Q)))
print('qubit,e0,e1,e0_date,e1_date,P1_point,P1_lo,P1_hi,expected_ones,p_A_point,p_B_nearest_in_range,reject_A,reject_B')
nA = nB = 0
for i in sorted(Q):
    e0, e1, d0, d1 = Q[i]; p = 0.5 + (e0 - e1) / 2
    a0, b0 = cp(round(e0 * IBM_SHOTS), IBM_SHOTS); a1, b1 = cp(round(e1 * IBM_SHOTS), IBM_SHOTS)
    lo, hi = 0.5 + (a0 - b1) / 2, 0.5 + (b0 - a1) / 2; near = min(max(obs, lo), hi)
    pA, pB = p_two_sided(K1, N, p), p_two_sided(K1, N, near); rA, rB = pA < bonf, pB < bonf; nA += rA; nB += rB
    print('%d,%.6f,%.6f,%s,%s,%.4f,%.4f,%.4f,%.1f,%.3e,%.3e,%s,%s' % (i, e0, e1, d0, d1, p, lo, hi, N * p, pA, pB, rA, rB))
print('rejected at Bonferroni: test A %d of %d, test B %d of %d' % (nA, len(Q), nB, len(Q)))
