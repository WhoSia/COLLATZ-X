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
    cases, worst = 0, F(0)
    for L in Ls:
        for M in Ms:
            acc = {f: F(0) for f in FUNS}
            for i in range(M):
                n = 2 * (L + i) + 1
                w, alive = word_of(n, r)
                if alive:
                    for f in FUNS:
                        acc[f] += fval(f, w)
            for f in FUNS:
                qlm = acc[f] / M
                bound = F(3 ** r, M) * Qr[f]
                assert abs(qlm - Qr[f]) <= bound, (r, L, M, f)
                if bound > 0:
                    worst = max(worst, abs(qlm - Qr[f]) / bound)
                cases += 1
    return cases, worst


def Ustar(r):
    best, p3 = F(0), 1
    for j in range(1, r + 1):
        p3 *= 3
        b = p3.bit_length()
        cand = F(j * 3 ** (j - 1), (1 << b) - p3)
        best = max(best, cand)
    return best


def guard_check(r, N=60001):
    """Exhaustive (89) for odd 3<=n<=N; returns (tested_above, mismatches)."""
    U = Ustar(r)
    tested, bad = 0, 0
    for n in range(3, N + 1, 2):
        m, K, alive, nd, p3 = n, 0, True, True, 1
        for j in range(1, r + 1):
            x = 3 * m + 1
            a = (x & -x).bit_length() - 1
            m = x >> a
            K += a
            p3 *= 3
            if (1 << K) > p3:
                alive = False
            if m < n:
                nd = False
        if n > U:
            tested += 1
            if alive != nd:
                bad += 1
    return tested, bad


def pressure_checks():
    kap = KAPPA
    s_kap = s_func(kap)
    F1 = s_kap - G
    bs = math.log(G / (G - H)) / H
    bs2 = math.log(kap / (kap - 1)) / H
    tc1 = -(H + F1) / G
    assert abs(F1 - (-0.0549795)) < 1e-6 and abs(bs - 1.43803) < 1e-5
    assert abs(bs - bs2) < 1e-15 and abs(tc1 - (-0.580885)) < 1e-5
    assert abs(s_kap - 1.04363) < 1e-5
    lhs = s_kap - bs * G
    rhs = -math.log(2 ** bs - 1)
    assert abs(lhs - rhs) < 1e-12 and abs(lhs - math.log(kap - 1)) < 1e-12
    d_left = -H * kap
    d_right = -H * math.exp(bs * H) / (math.exp(bs * H) - 1)
    assert abs(d_left - d_right) < 1e-12
    worst = 0.0
    for beta in (0.2, 0.5, 1.0, 1.2, 1.438, 1.5, 2.0, 3.0):
        def Fbeta(b):
            return s_kap - b * G if b <= bs else -math.log(2 ** b - 1)
        kstar = min(kap, 1 / (1 - 2 ** (-beta)))
        assert abs(s_func(kstar) - beta * H * kstar - Fbeta(beta)) < 1e-12
        grid = max(s_func(1 + (kap - 1) * i / 20000) - beta * H * (1 + (kap - 1) * i / 20000)
                   for i in range(20001))
        worst = max(worst, abs(grid - Fbeta(beta)))
    assert worst < 1e-4
    return F1, bs, tc1, worst


def report():
    print('--- Theorem 5.6 / Sec 5.4 pressure constants ---')
    F1, bs, tc1, worst = pressure_checks()
    print(f'F(1)={F1:.7f} s(kappa)={s_func(KAPPA):.7f} beta_s={bs:.7f} k*(1)=kappa t_c(1)={tc1:.7f}')
    print(f'pieces match at beta_s (value and derivative); grid max diff={worst:.2e} PASS')
    print('--- Theorem 13.1 inequality (88), exact Fraction, r=1..8 ---')
    total, w = 0, F(0)
    for r in range(1, 9):
        cases, worst = thm131(r)
        total += cases
        w = max(w, worst)
        print(f'r={r} cases={cases} worst |dQ|/bound={float(worst):.4f} PASS')
    print(f'total cases={total} overall worst ratio={float(w):.4f} PASS')
    print('--- guard equivalence (89), odd n<=60001, r=1..8 ---')
    for r in range(1, 9):
        tested, bad = guard_check(r)
        assert bad == 0
        print(f'r={r} U*_r={Ustar(r)} tested above U*={tested} mismatches={bad} PASS')


def self_test():
    assert omega(3) == [(1, 1, 1), (1, 1, 2), (1, 2, 1)]
    assert word_of(7, 5) == ((1, 1, 2, 3, 4), False)
    assert word_of(7, 4)[0] == (1, 1, 2, 3)
    assert Ustar(4) == F(27, 5) and Ustar(5) == F(405, 13)
    q = sum(F(1, 2 ** sum(w)) for w in omega(3))
    assert q == F(1, 4)
    assert abs(fval('D', (1, 1, 1)) - 1) == 0
    F1, bs, tc1, worst = pressure_checks()
    print('self-test PASS: E115 transfer and pressure core')


if __name__ == '__main__':
    if sys.argv[1:2] == ['--self-test']:
        self_test()
    else:
        report()
