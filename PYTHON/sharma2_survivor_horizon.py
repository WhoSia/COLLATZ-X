#!/usr/bin/env python3
"""E114: horizon-12000 numerical recheck of arXiv:2612.47507v1 (Sharma) Part II.

Reproduces Sec 7.1 / Table 2 from independent code: a double-precision forward
dynamic programme for Z_r(1,0) up to r=12,000, the rescaled values
q_r = r^(3/2) rho^(-r) Z_r at r=500..4000, the r vs r+665 relative differences
and the ten-bin profile over theta_r = {r kappa} for 6000<=r<12000; then the
normalised Sparre Andersen recursion (14) r b_r = sum_j (rho^-j P(H_j>0)) b_(r-j)
compared with rho^-r Z_r. Floating point; receipts record the computed numbers.
"""
import math
import sys
from fractions import Fraction as F

G, H = math.log(3), math.log(2)
KAPPA = G / H
F1 = KAPPA * math.log(KAPPA) - (KAPPA - 1) * math.log(KAPPA - 1) - G
RHO = math.exp(F1)
LADDER = [(500, 10.04), (1000, 10.19), (2000, 10.38), (4000, 10.49)]
DIFFS = [(600, 2.4e-2), (1000, 1.1e-2), (2000, 3.5e-3), (5000, 6.4e-4), (11000, 1.3e-4)]
BINS = [10.752, 10.721, 10.723, 10.668, 10.584, 10.541, 10.614, 10.567, 10.511, 10.441]


def dp_Zs(R):
    """Zs[r] = Z_r(1,0) by forward DP on (j,K); O(r^2) float operations."""
    w, Zs, p3 = [1.0], [1.0], 1
    for j in range(R):
        p3 *= 3
        kmax_next = p3.bit_length() - 1
        jn = j + 1
        L = kmax_next - jn + 1
        nxt, q, off, lenj = [0.0] * L, 0.0, j, len(w)
        for idx in range(L):
            kk = jn + idx - 1
            val = w[kk - off] if off <= kk < off + lenj else 0.0
            q = 0.5 * (val + q)
            nxt[idx] = q
        w = nxt
        Zs.append(sum(w))
    return Zs


def q_of(r, Zs):
    return r ** 1.5 * RHO ** (-r) * Zs[r]


def b_from_dp(Zs):
    return [RHO ** (-r) * Zs[r] for r in range(len(Zs))]


def tail_prob_scaled(j):
    """rho^-j P(Bin(M,1/2) >= j), M=floor(j kappa), without scipy.

    j > M/2, so binomial terms decrease from k=j; the ratio T(k+1)/T(k) =
    (M-k)/(k+1) is at most about 0.585, and 200 ratios give a negligible tail.
    """
    p3 = 3 ** j
    M = p3.bit_length() - 1
    logT = math.lgamma(M + 1) - math.lgamma(j + 1) - math.lgamma(M - j + 1) - M * H
    s, term = 1.0, 1.0
    for t in range(200):
        k = j + t
        if k >= M:
            break
        term *= (M - k) / (k + 1)
        s += term
    return math.exp(logT - j * F1) * s


def b_from_sa(R):
    """(14) with p_j = rho^-j P(H_j>0)."""
    import numpy as np
    p = np.zeros(R + 1)
    for j in range(1, R + 1):
        p[j] = tail_prob_scaled(j)
    b = np.zeros(R + 1)
    b[0] = 1.0
    for r in range(1, R + 1):
        b[r] = float(np.dot(p[1:r + 1], b[r - 1::-1])) / r
    return b


def report():
    R = 12000
    print(f'kappa={KAPPA:.10f} F(1)={F1:.10f} rho={RHO:.10f}')
    Zs = dp_Zs(R)
    print('--- Table 2: q_r = r^(3/2) rho^-r Z_r(1,0) ---')
    for r, printed in LADDER:
        val = q_of(r, Zs)
        assert abs(round(val, 2) - printed) < 1e-9, (r, val, printed)
        print(f'r={r} q_r={val:.4f} printed={printed:.2f} PASS')
    print('--- theta-shift check: relative difference q(r+665) vs q(r) ---')
    shifted = 665
    for r, printed in DIFFS:
        rel = abs(q_of(r + shifted, Zs) - q_of(r, Zs)) / q_of(r, Zs)
        assert abs(rel - printed) <= 0.05 * printed, (r, rel, printed)
        print(f'r={r} rel_diff={rel:.3e} printed={printed:.1e} (within 5%)')
    print('--- ten-bin profile of q_r over theta_r={r kappa}, 6000<=r<12000 ---')
    bins = [[] for _ in range(10)]
    for r in range(6000, 12000):
