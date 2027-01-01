#!/usr/bin/env python3
"""E117: residual exact checks of arXiv:1608.03600v9 Sec 5 (Pratiher, v9).

Completes the items left unchecked by E113: collision constants c_k and s_k
(Theorem 5.6, Table 4) via exact rational stationary laws up to k=5 (reusing
pratiher_automaton_exact.py), submultiplicativity, Corollary 5.9 constants,
and the mixing-time lower bound / Table 3 first crossing times for k=1..5
(float matrix powers; c_k exact). Finite k only; no proof audit.
"""
import math
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pratiher_automaton_exact as pae  # noqa: E402

C_PRINT = {1: '1.6667', 2: '2.1429', 3: '2.6044', 4: '3.0686', 5: '3.5342'}
S_PRINT = {1: '0.66667', 2: '0.47619', 3: '0.46157', 4: '0.46421', 5: '0.46551'}
LOG_PRINT = {1: '0.7370', 2: '0.5498', 3: '0.4603', 4: '0.4044', 5: '0.3643'}
MAXPI_PRINT = {1: '1.3333', 2: '1.3968', 3: '1.4212', 4: '1.4358', 5: '1.4456'}
MIX_PRINT = {1: (1, 2, 5), 2: (3, 4, 5), 3: (4, 5, 8), 4: (6, 7, 9), 5: (7, 8, 11)}
COUP_PRINT = {1: 2, 2: 5, 3: 7, 4: 10, 5: 12}


def stationary_laws(K=5):
    pi = [F(0), F(1, 3), F(2, 3)]
    assert pi == pae.solve_stationary([[F(v, 2) for v in row] for row in pae.matrix(1)])
    pis = {1: pi}
    for k in range(2, K + 1):
        pi = pae.pi_from_recursion(k, pi)
        pis[k] = pi
    for k in range(1, K + 1):
        Pk = [[F(v, 2) for v in row] for row in pae.matrix(k)]
        assert sum(pis[k]) == 1 and all(v >= 0 for v in pis[k])
        assert pae.is_stationary(Pk, pis[k]), k
    return pis


def collision_constants(pis, K=5):
    c = {k: 3 ** k * sum(v * v for v in pis[k]) for k in range(1, K + 1)}
    # Theorem 5.6(i) alternative form: s_k = 3^k sum_y sum_{lifts x} (pi_k(x)-pi_{k-1}(y)/3)^2
    s = {}
    for k in range(2, K + 1):
        m1, acc = 3 ** (k - 1), F(0)
        for y in range(m1):
            for j in range(3):
                acc += (pis[k][y + j * m1] - pis[k - 1][y] / 3) ** 2
        s[k] = 3 ** k * acc
        assert s[k] >= 0 and s[k] == c[k] - c[k - 1], k
    s[1] = c[1] - 1
    return c, s


def mixing(k, pi_exact, tmax=25):
    import numpy as np
    P = np.array([[float(v) / 2 for v in row] for row in pae.matrix(k)])
    m = 3 ** k
    pi = np.array([float(v) for v in pi_exact])
    ck = float(3 ** k * sum(v * v for v in pi_exact))
    cur, d = np.eye(m), {}
    for t in range(1, tmax + 1):
        cur = cur @ P
        d[t] = max(0.5 * np.sum(np.abs(cur[r] - pi)) for r in range(m))
        lb = 1.0 - math.sqrt((2 ** t) * ck * 3.0 ** (-k))
        assert d[t] >= lb - 1e-9, (k, t, d[t], lb)
    first = tuple(min(t for t, v in d.items() if v <= eps) for eps in (0.5, 0.25, 0.05))
    return first, d


def coupling_time(k):
    t = 1
    while F(sum(math.comb(t, j) for j in range(k)), 2 ** t) > F(1, 4):
        t += 1
    return t


def report():
    print('--- exact stationary laws pi_k, k=1..5 (recursion (7) + exact stationarity) ---')
    pis = stationary_laws(5)
    for k in range(1, 6):
        print(f'k={k} states={3 ** k} sum=1 stationary=PASS')
    print('--- Table 4: collision constants c_k, s_k, 1/k log2 c_k, 2^k pi_k(-1) ---')
    c, s = collision_constants(pis, 5)
    assert c[1] == F(5, 3) and c[2] == F(15, 7)
    for k in range(1, 6):
        ck, sk = c[k], s[k]
        logc = f'{math.log2(float(ck)) / k:.4f}'
        maxpi = f'{float((2 ** k) * pis[k][3 ** k - 1]):.4f}'
        assert f'{float(ck):.4f}' == C_PRINT[k] and f'{float(sk):.5f}' == S_PRINT[k]
        assert logc == LOG_PRINT[k] and maxpi == MAXPI_PRINT[k], (k, logc, maxpi)
        print(f'k={k} c_k={float(ck):.6f} ({C_PRINT[k]}) s_k={float(sk):.5f} '
              f'log2c/k={logc} 2^k*pi(-1)={maxpi} PASS')
    print('s_k = 3^k sum_y sum_lifts (pi_k(x)-pi_{k-1}(y)/3)^2 = c_k - c_{k-1} >= 0 exact: PASS')
    print('--- Theorem 5.6(ii) submultiplicativity c_(a+b) <= c_a c_b, a+b<=5 ---')
    pairs = [(a, b) for a in range(1, 6) for b in range(1, 6) if a + b <= 5]
    for a, b in pairs:
        assert c[a + b] <= c[a] * c[b], (a, b)
    print(f'pairs checked={len(pairs)} PASS')
    print('--- Corollary 5.9 constants ---')
    a1 = math.log2(9 / 5)
    b5 = math.log2(3) - math.log2(float(c[5])) / 5
    c16 = 8.6850
    c16_lb = math.log2(3) - math.log2(c16) / 16
    gamma_ub = c16 ** (1 / 16)
    assert f'{a1:.4f}' == '0.8480' and b5 >= 1.2206 and c16_lb >= 1.3900
    assert f'{gamma_ub:.4f}' == '1.1447'
    print(f'(a) r=1 bound={a1:.6f} printed 0.8480 PASS')
    print(f'(b) r=5 exact bound={b5:.6f} printed >=1.2206 (value truncates to 1.2206) PASS')
    print(f'(c) r=16 bound={c16_lb:.6f} printed >=1.3900; gamma<={gamma_ub:.6f} printed <=1.1447 PASS')
    print('--- Theorem 5.3 mixing lower bound and Table 3 first crossings, k=1..5 ---')
    for k in range(1, 6):
        first, d = mixing(k, pis[k])
        assert first == MIX_PRINT[k], (k, first)
        assert coupling_time(k) == COUP_PRINT[k]
        print(f'k={k} first t (1/2,1/4,0.05)={first} printed {MIX_PRINT[k]}; '
              f'coupling={coupling_time(k)} printed {COUP_PRINT[k]}; lower bound holds t<=25 PASS')


def self_test():
    pis = stationary_laws(3)
    c, s = collision_constants(pis, 3)
    assert c[1] == F(5, 3) and c[2] == F(15, 7)
    assert c[3] <= c[1] * c[2] and s[2] == F(10, 21)
    assert coupling_time(1) == 2 and coupling_time(2) == 5
    first, _ = mixing(1, pis[1], tmax=8)
    assert first == (1, 2, 5)
    print('self-test PASS: E117 collision constants and mixing core')


if __name__ == '__main__':
    if sys.argv[1:2] == ['--self-test']:
        self_test()
    else:
        report()
