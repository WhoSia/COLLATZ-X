#!/usr/bin/env python3
"""E115: exact word census for arXiv:2612.19161v1 (Sharma, 8 Dec 2026) Part I.

Checks finite exact claims over all admissible valuation words (length r,
sum K with r<=K<=floor(r kappa)): survivor enumeration sizes (30/476/8045/
51033/312455), numerator injectivity (Lemma 2.4), exact cylinder and pullback
congruences (Prop 2.3), cyclic denominator invariance (Lemma 5.2), and the
finite divisor-sector envelope (Theorem 5.3, eq. (21)) against full buckets.
Stdlib only, exact integers; finite range only, no proof audit.
"""
import math
import random
import sys
from math import gcd, log


def surv_limit(r):
    """floor(r*kappa): largest K with 2^K <= 3^r."""
    return (3 ** r).bit_length() - 1


def all_words(r):
    """All words of length r, positive letters, sum K <= floor(r kappa)."""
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


def block_C(w):
    C, K = 0, 0
    for a in w:
        C = 3 * C + (1 << K)
        K += a
    return C


def denom(w):
    r, K, C = len(w), sum(w), block_C(w)
    G = abs(3 ** r - (1 << K))
    return G // gcd(G, C), G, C


def survivor_counts(R):
    """Exact counts of survivor words by (j,K) DP; returns list cnt[j]."""
    cnt, out = [1], [1]
    for j in range(R):
        Km_prev, Km = surv_limit(j), surv_limit(j + 1)
        pref = [0] * (Km_prev + 2)
        for idx, v in enumerate(cnt):
            pref[idx + 1] = pref[idx] + v
        nxt = [pref[min(Kp - j, len(cnt))] for Kp in range(j + 1, Km + 1)]
        cnt = nxt
        out.append(sum(cnt))
    return out


def s_func(k):
    return 0.0 if k == 1.0 else k * math.log(k) - (k - 1) * math.log(k - 1)


def census(R_cyc=10, R_cyl=8):
    """Run the finite checks; returns dict of counts and worst quantities."""
    res = {'inj_words': 0, 'cyc_tests': 0, 'cyl_words': 0, 'pull_tests': 0}
    for r in range(1, R_cyc + 1):
        seen = {}
        for w in all_words(r):
            K, C = sum(w), block_C(w)
            key = (K, C)
            assert key not in seen, ('Lemma 2.4 fail', w)
            seen[key] = w
            res['inj_words'] += 1
            D, G, C0 = denom(w)
            for sh in range(1, r):
                v = w[sh:] + w[:sh]
                Dv, _, _ = denom(v)
                assert Dv == D, ('Lemma 5.2 fail', w, sh)
                res['cyc_tests'] += 1
    for r in range(1, R_cyl + 1):
        for w in all_words(r):
            K, C = sum(w), block_C(w)
            A, B, mod = 3 ** r, 1 << K, 1 << (K + 1)
            n = (pow(A, -1, mod) * (B - C)) % mod
            assert n % 2 == 1
            m, ok = n, True
            for a in w:
                x = 3 * m + 1
                v = (x & -x).bit_length() - 1
                if v != a:
                    ok = False
                    break
                m = x >> v
