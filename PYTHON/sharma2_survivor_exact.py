#!/usr/bin/env python3
"""E114: exact recheck of arXiv:2612.47507v1 (Sharma, 30 Dec 2026) Part II.

Exact integer/Fraction checks of the multiplicative-survivor ensemble of the
accelerated odd Collatz map: Z_r(1,0) values (Example 3.6), survivor counts,
the Sparre Andersen recursion (12), tilt constants (Prop 4.1), the n=7 worked
example (Sec 10.1), the logarithmic-denominator identity (Prop 8.1) and the
first-failure guard U*_r (Lemma 10.1, Remark 10.4). Stdlib only; exact
arithmetic throughout. Finite horizons only; no proof audit and no Collatz
progress.
"""
import math
import sys
from decimal import Decimal
from fractions import Fraction as F
from math import comb, gcd, log


def surv_limit(r):
    """floor(r*kappa): largest K with 2^K <= 3^r (exact, no floats)."""
    return (3 ** r).bit_length() - 1


def exact_dp(R):
    """states[r][K] = (count, weight Fraction) over survivor words of length r."""
    out, states = [], {0: (1, F(1))}
    for j in range(R + 1):
        out.append(states)
        if j == R:
            break
        kmax, nxt = surv_limit(j + 1), {}
        for K, (c, w) in states.items():
            for a in range(1, kmax - K + 1):
                oc, ow = nxt.get(K + a, (0, F(0)))
                nxt[K + a] = (oc + c, ow + w * F(1, 2 ** a))
        states = nxt
    return out


def P_positive(j):
    """P(H_j > 0) = P(Bin(floor(j*kappa), 1/2) >= j), exact Fraction."""
    M = surv_limit(j)
    return F(sum(comb(M, k) for k in range(j, M + 1)), 2 ** M)


def sa_recursion(R):
    """(12): r Z_r = sum_{j<=r} P(H_j>0) Z_{r-j}, Z_0 = 1."""
    Z, P = [F(1)], [None] + [P_positive(j) for j in range(1, R + 1)]
    for r in range(1, R + 1):
        Z.append(sum(P[j] * Z[r - j] for j in range(1, r + 1)) / r)
    return Z


def survivors(r):
    """All survivor words of length r (enumerated explicitly)."""
    Km = surv_limit(r)

    def rec(pref, rem, K):
        if rem == 0:
            yield tuple(pref)
            return
        for a in range(1, Km - K - (rem - 1) + 1):
            pref.append(a)
            yield from rec(pref, rem - 1, K + a)
            pref.pop()

    for w in rec([], r, 0):
        K, ok = 0, True
        for j, a in enumerate(w):
            K += a
            if (1 << K) > 3 ** (j + 1):
                ok = False
                break
        if ok:
            yield w


def block_C(w):
    C, K = 0, 0
    for a in w:
        C = 3 * C + (1 << K)
        K += a
    return C


def Ustar(R):
    """Exact U*_r = max_{j<=r} j 3^(j-1)/(2^b_j - 3^j), b_j = min{b: 2^b > 3^j}."""
    rec, best, p3 = {}, F(0), 1
    for j in range(1, R + 1):
        p3 *= 3
        b = p3.bit_length()
        assert (1 << b) > p3 and (1 << (b - 1)) <= p3
        cand = F(j * 3 ** (j - 1), (1 << b) - p3)
        if cand > best:
            best = cand
        rec[j] = best
    return rec


def sig3(x):
