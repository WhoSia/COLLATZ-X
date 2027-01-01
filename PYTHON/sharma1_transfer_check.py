#!/usr/bin/env python3
"""E115: finite-interval transfer and pressure constants, arXiv:2612.19161v1.

Exact Fraction check of Theorem 13.1 inequality (88)
|Q_{r,L,M}(f) - Q_r(f)| <= 3^r/M Q_r(f) on finite intervals I_{L,M} for
f in {1, D_w, 2^-K, 2^-K D_w}, and exhaustive check of the guard equivalence
(89) for odd n <= 60001 and r <= 8 with the exact threshold U*_r (87).
Also checks the two-branch pressure constants of Theorem 5.6 / Sec 5.4
(kappa, F(1), beta_s, k*(beta), t_c(1), matching value and derivative at
beta_s, grid maximisation). Finite checks only; no proof audit.
"""
import math
import sys
from fractions import Fraction as F

G, H = math.log(3), math.log(2)
KAPPA = G / H


def s_func(k):
    return 0.0 if k == 1.0 else k * math.log(k) - (k - 1) * math.log(k - 1)


def surv_limit(r):
    return (3 ** r).bit_length() - 1


def block_C(w):
    C, K = 0, 0
    for a in w:
        C = 3 * C + (1 << K)
        K += a
    return C


def all_words(r):
    Km = surv_limit(r)

    def rec(pref, rem, K):
        if rem == 0:
            yield tuple(pref)
            return
        for a in range(1, Km - K - (rem - 1) + 1):
            pref.append(a)
            yield from rec(pref, rem - 1, K + a)
            pref.pop()

    yield from rec([], r, 0)


def omega(r):
    out = []
    for w in all_words(r):
        K, ok = 0, True
        for j, a in enumerate(w):
            K += a
            if (1 << K) > 3 ** (j + 1):
                ok = False
                break
        if ok:
            out.append(w)
    return out


def fval(name, w):
    K = sum(w)
    if name == 'one':
        return F(1)
    D = abs(3 ** len(w) - (1 << K))
    D //= math.gcd(D, block_C(w))
    if name == 'D':
        return F(D)
    if name == 'inv2K':
        return F(1, 2 ** K)
    if name == 'inv2KD':
        return F(D, 2 ** K)
    raise ValueError(name)


FUNS = ('one', 'D', 'inv2K', 'inv2KD')


def word_of(n, r):
    """First r accelerated valuations of n; returns (word, alive)."""
    a_list, K, alive, m = [], 0, True, n
    for j in range(1, r + 1):
        x = 3 * m + 1
        a = (x & -x).bit_length() - 1
        m = x >> a
        K += a
        a_list.append(a)
        if (1 << K) > 3 ** j:
            alive = False
    return tuple(a_list), alive


def thm131(r, Ls=(0, 1, 3, 7, 55, 1000), Ms=(2, 10, 37, 100, 333, 1000)):
    """Return (cases, worst ratio as Fraction) for (88); asserts the bound."""
    W = omega(r)
    Qr = {f: sum(F(1, 2 ** sum(w)) * fval(f, w) for w in W) for f in FUNS}
