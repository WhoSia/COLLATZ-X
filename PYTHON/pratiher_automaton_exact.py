#!/usr/bin/env python3
"""E113: exact recheck of arXiv:1608.03600v9 (Pratiher, 17 Dec 2026) Secs 4-5.

P_k: r -> r/2 or (3r+1)/2 mod 3^k, probability 1/2 each; M_k = 2 P_k (integer).
Checks (i) Theorem 4.1 Markov counts over complete residue systems mod 2^j 3^k,
(ii) Proposition 4.2 stationary law pi_k (exact Fractions; k=1,2 by independent
solver, k=2,3,4 by the paper recursion (7) and direct stationarity),
(iii) Theorem 5.1 factorisation det(yI-M_k) = (y-2) prod_{i<k}(y^(2*3^i)-1)
by exact Bareiss determinants at 3^k+1 points for k=1,2,3.
"""
import sys
from fractions import Fraction as F

def tstep(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2

def matrix(k):
    m = 3 ** k
    inv2 = pow(2, -1, m)
    M, r = [[0] * m for _ in range(m)], 0
    while r < m:
        M[r][(r * inv2) % m] += 1
        M[r][((3 * r + 1) * inv2) % m] += 1
        r += 1
    return M

def markov_counts(k, j):
    """Tally (T^0..T^j mod 3^k) over 1..2^j 3^k; return max |count - prod M|."""
    m, mod = 3 ** k, (2 ** j) * (3 ** k)
    M = matrix(k)
    tally, worst = {}, 0
    for start in range(1, mod + 1):
        x, seq = start, []
        for _ in range(j + 1):
            seq.append(x % m)
            x = tstep(x)
        tally[tuple(seq)] = tally.get(tuple(seq), 0) + 1
    assert sum(tally.values()) == mod
    for seq, c in tally.items():
        prod = 1
        for a, b in zip(seq, seq[1:]):
            prod *= M[a][b]
        worst = max(worst, abs(c - prod))
    return worst, len(tally), mod

def solve_stationary(P):
    """Exact pi with pi P = pi, sum pi = 1; returns list of Fractions or None."""
    n = len(P)
    A = [[P[c][r] - (1 if c == r else 0) for c in range(n)] for r in range(n)]
    A[-1] = [F(1)] * n
    b = [F(0)] * (n - 1) + [F(1)]
    for col in range(n):
        piv = next((r for r in range(col, n) if A[r][col] != 0), None)
        if piv is None:
            return None
        A[col], A[piv] = A[piv], A[col]; b[col], b[piv] = b[piv], b[col]
        d = A[col][col]
        A[col] = [v / d for v in A[col]]; b[col] /= d
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                A[r] = [x - f * y for x, y in zip(A[r], A[col])]; b[r] -= f * b[col]
    return b

def pi_from_recursion(k, prev):
    """Paper eq. (7), summed exactly over g with period ord_{3^k}(2)=2*3^(k-1)."""
    m, m1 = 3 ** k, 3 ** (k - 1)
    pi, p = [F(0)] * m, 2 * m1
    for x in range(m):
        if x % 3 == 0:
            continue
        g0 = 2 if x % 3 == 1 else 1
        acc = F(0)
        for i in range(m1):
            g = g0 + 2 * i
            res = ((pow(2, g, m) * x - 1) % m) // 3
            acc += F(1, 2 ** g) * prev[res]
        pi[x] = acc / (1 - F(1, 2 ** p))
    return pi

def is_stationary(P, pi):
    n = len(P)
    return all(sum(pi[r] * P[r][c] for r in range(n)) == pi[c] for c in range(n)) and sum(pi) == 1

