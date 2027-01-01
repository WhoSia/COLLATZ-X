#!/usr/bin/env python3
"""E114: exact modular dynamic programme for arXiv:2612.47507v1 Table 6 (Sec 9).

Survivor words of length r with state (K_r, C_r mod m) are counted exactly
(C_{j+1} = 3 C_j + 2^{K_j}); weights 2^{-K} give
P_{mu_r}(m | d_w) = sum_{K: 3^r = 2^K (m)} P(K_r=K, C_r=0) / Z_r as a Fraction.
Checks the printed Table 6 entries (m=5,7,17,49; r=100..201), the exact odd-r
zeros (selection rule, Prop 9.3) and the partial sums over prime powers m<=100.
"""
import sys
from fractions import Fraction as F
from math import log


def kmax(j):
    return (3 ** j).bit_length() - 1


def counts_mod(r, m):
    """dp[K-r][c] = count of survivor words of length r, sum K, C = c (mod m)."""
    dp = [[0] * m]
    dp[0][0] = 1
    j = 0
    while j < r:
        jn, Km = j + 1, kmax(j + 1)
        diff = [[0] * m for _ in range(Km + 2 - jn)]
        for idx, row in enumerate(dp):
            K = j + idx
            p2 = pow(2, K, m)
            a, b = K + 1 - jn, Km + 1 - jn
            for c, v in enumerate(row):
                if v:
                    c2 = (3 * c + p2) % m
                    diff[a][c2] += v
                    diff[b][c2] -= v
        run, ndp = [0] * m, []
        for i in range(Km - jn + 1):
            run = [run[c] + diff[i][c] for c in range(m)]
            ndp.append(run)
        dp, j = ndp, jn
    return dp


def prob_exact(r, m):
    """P_{mu_r}(m | d_w) as an exact Fraction."""
    dp, Km, base = counts_mod(r, m), kmax(r), pow(3, r, m)
    num = den = 0
    for idx, row in enumerate(dp):
        K = r + idx
        shift = Km - K
        den += sum(row) << shift
        if pow(2, K, m) == base:
            num += row[0] << shift
    return F(num, den)


def prime_powers(n):
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            for k in range(i * i, n + 1, i):
                sieve[k] = False
    out = []
    for p in range(2, n + 1):
        if sieve[p] and p not in (2, 3):
            pk = p
            while pk <= n:
                out.append((pk, p))
                pk *= p
    return out


def selection_excludes(m, rmax=2000):
    """Prop 9.3: for odd r, 3^r must not lie in <2>_m (z=2^K in <2>_m)."""
    sub, x = set(), 1
    while x not in sub:
        sub.add(x)
        x = (2 * x) % m
    return all(pow(3, r, m) not in sub for r in range(1, rmax + 1, 2))


TABLE6 = {
    5: (0.0511, 0.0519, 0.0435, 0.0509, 0.0541, 0.0452),
    7: (0.0478, 0, 0.0443, 0, 0.0504, 0),
    17: (0.0067, 0, 0.0077, 0, 0.0085, 0),
    49: (0.0003, 0, 0.0028, 0, 0.0025, 0),
}
RS = (100, 101, 102, 103, 200, 201)


def report():
    print('--- Table 6: exact P_{mu_r}(m | d_w) ---')
    for m, printed in TABLE6.items():
        for i, r in enumerate(RS):
            p = prob_exact(r, m)
            if printed[i] == 0:
                assert p == 0, (m, r, p)
                print(f'm={m} r={r} exact 0 PASS')
            else:
