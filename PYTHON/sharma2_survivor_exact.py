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
    """Three significant figures as printed in Remark 10.4 (e.g. 1.19e+03)."""
    return f'{Decimal(x):.2e}'


def report():
    print('--- Example 3.6: exact Z_r(1,0) and survivor counts ---')
    dp = exact_dp(24)
    paper_Z = [F(1), F(1, 2), F(3, 8), F(1, 4), F(13, 64), F(19, 128),
               F(1, 8), F(113, 1024), F(367, 4096)]
    for r in range(0, 9):
        cnt = sum(c for c, _ in dp[r].values())
        z = sum(w for _, w in dp[r].values())
        assert z == paper_Z[r], (r, z, paper_Z[r])
        print(f'r={r} count={cnt} Z={z}')
    for r, expect in ((6, 30), (9, 476), (12, 8045)):
        cnt = sum(c for c, _ in dp[r].values())
        assert cnt == expect, (r, cnt, expect)
    z12 = sum(w for _, w in dp[12].values())
    assert z12 == F(427, 8192) and float(z12) == 0.0521240234375
    print('r=6/9/12 counts 30/476/8045 PASS; Z_12=427/8192=0.0521240234375 PASS')
    print('--- (12) Sparre Andersen recursion vs direct DP, exact up to r=24 ---')
    Zsa = sa_recursion(24)
    for r in range(0, 25):
        z = sum(w for _, w in dp[r].values())
        assert Zsa[r] == z, (r, Zsa[r], z)
    print('exact Fraction agreement for all r<=24: PASS')
    print('--- Proposition 4.1 tilt constants ---')
    g, h = log(3), log(2)
    kap = g / h
    s = lambda k: k * log(k) - (k - 1) * log(k - 1)
    F1, theta = s(kap) - g, math.log2(kap / (kap - 1)) - 1
    rho, lam0, var = (kap - 1) * math.exp(theta * g), log(kap / (kap - 1)) / h, g * (g - h)
    assert abs(theta - 0.43803) < 5e-6 and abs(rho - 0.946505) < 5e-7
    assert abs(rho - math.exp(F1)) < 1e-15 and abs(2 ** (1 + theta) - kap / (kap - 1)) < 1e-12
    assert abs(lam0 - 1.43803) < 5e-6 and abs(var - 0.44545) < 5e-6
    print(f'kappa={kap:.7f} s(kappa)={s(kap):.7f} F(1)={F1:.6f} rho={rho:.6f}')
    print(f'theta*={theta:.5f} sigma^2={var:.5f} lambda0={lam0:.5f} (beta_s) PASS')
    print('--- n=7 worked example (Sec 10.1, Table 1) ---')
    w7, K, H, Cs, Ks = (1, 1, 2, 3, 4), 0, [], [0], []
    for j, a in enumerate(w7, 1):
        K += a
        Ks.append(K)
        H.append(j * g - K * h)
        Cs.append(3 * Cs[-1] + (1 << (K - a)))
    assert Ks == [1, 2, 4, 7, 11] and Cs == [0, 1, 5, 19, 73, 347]
    assert all(x >= 0 for x in H[:3]) and H[3] < 0
    assert [round(x, 4) for x in H] == [0.4055, 0.8109, 0.5232, -0.4576, -2.1316]
    G = abs(3 ** 5 - (1 << 11))
    assert G == 1805 and (243 * 7 + 347) == 2048 and gcd(G, 347) == 1
    print('H_j, C_j=1,5,19,73,347, B_w(7)=1, G=1805, d=1: PASS')
    print('--- Proposition 8.1 logarithmic-denominator identity, all survivors r<=12 ---')
    worst, n = 0.0, 0
    for r in range(1, 13):
        for w in survivors(r):
            K = sum(w)
            C, D0 = block_C(w), 3 ** r - (1 << sum(w))
            d = gcd(D0, C)
            D = D0 // d
            Hr = r * g - K * h
            lhs = h * K - log(D)
            rhs = -Hr - log(1 - math.exp(-Hr)) + log(d)
            worst, n = max(worst, abs(lhs - rhs)), n + 1
    assert worst < 1e-9
    print(f'survivor words checked={n} max |lhs-rhs|={worst:.3e}: PASS')
    print('--- Lemma 10.1 / Remark 10.4: exact U*_r to r=3000 ---')
    U = Ustar(3000)
    assert U[4] == F(27, 5)
    paper = {50: '1.19e+3', 100: '3.33e+3', 200: '1.28e+4', 300: '2.71e+4',
             500: '9.97e+4', 1000: '3.31e+5', 3000: '1.17e+6'}
    for r, p in paper.items():
        got = sig3(float(U[r]))
        assert got == p, (r, got, p)
        print(f'r={r} U*={got} ({float(U[r]):.1f}) PASS')
    for A, last_exp in ((15, 121), (18.2, 160), (20, 176), (25, 255)):
        last = max(r for r in range(1, 3001) if math.exp(r / A) <= float(U[r]))
        assert last == last_exp, (A, last)
        print(f'A={A} largest r with exp(r/A)<=U*_r: {last} PASS')


def self_test():
    dp = exact_dp(6)
    z = [sum(w for _, w in dp[r].values()) for r in range(7)]
    assert z == [F(1), F(1, 2), F(3, 8), F(1, 4), F(13, 64), F(19, 128), F(1, 8)]
    assert [sum(c for c, _ in dp[r].values()) for r in range(7)] == [1, 1, 2, 3, 7, 12, 30]
    assert P_positive(1) == F(1, 2) and P_positive(2) == F(1, 2) and P_positive(3) == F(5, 16)
    assert sa_recursion(6) == z and Ustar(4)[4] == F(27, 5) and Ustar(1)[1] == F(1)
    assert block_C((1, 1, 2, 3, 4)) == 347
    assert (F(1, 2) * F(1, 2)) / 2 != z[2]  # negative control: missing P(H_2>0) term
    print('self-test PASS: E114 exact survivor core, SA recursion, U*_4=27/5')


if __name__ == '__main__':
    if sys.argv[1:2] == ['--self-test']:
        self_test()
    else:
        report()
