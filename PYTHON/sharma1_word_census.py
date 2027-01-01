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
            assert ok and m == (A * n + C) // B, ('Prop 2.3 fail', w)
            res['cyl_words'] += 1
    rng = random.Random(115)
    for r in range(1, 7):
        for w in all_words(r):
            K, C = sum(w), block_C(w)
            A, B = 3 ** r, 1 << K
            for mlen in (1, 2, 3, 5):
                for _ in range(2):
                    y0 = rng.randrange(1, 1 << mlen, 2) if mlen > 1 else 1
                    M = 1 << (K + mlen)
                    n = (pow(A, -1, M) * (B * y0 - C)) % M
                    assert (A * n + C) % B == 0
                    assert ((A * n + C) // B) % (1 << mlen) == y0 % (1 << mlen)
                    res['pull_tests'] += 1
    return res


def thm53(R=14):
    """Theorem 5.3 bound (21) over all buckets for r<=R; returns (buckets, viol, maxratio_k>1)."""
    g, h = math.log(3), math.log(2)
    total, viol, maxr = 0, 0, 0.0
    for r in range(1, R + 1):
        buckets = {}
        for w in all_words(r):
            D, G, _ = denom(w)
            key = (sum(w), D)
            buckets[key] = buckets.get(key, 0) + 1
        for (K, D), N in buckets.items():
            k = K / r
            c = s_func(k) / g
            d = (abs(3 ** r - (1 << K))) // D
            rhs = r * r * K * (r + 1) ** c * math.exp(r * s_func(k) - c * math.log(d))
            total += 1
            if N > rhs:
                viol += 1
            if k > 1:
                maxr = max(maxr, N / rhs)
    return total, viol, maxr


def report():
    cnt = survivor_counts(16)
    printed = {6: 30, 9: 476, 12: 8045, 14: 51033, 16: 312455}
    print('--- survivor enumeration sizes ---')
    for r, c in printed.items():
        assert cnt[r] == c, (r, cnt[r], c)
        print(f'r={r} survivors={cnt[r]} printed={c} PASS')
    res = census()
    print('--- Lemma 2.4 numerator injectivity (r<=10) ---')
    print(f'words checked={res["inj_words"]} collisions=0 PASS')
    print('--- Lemma 5.2 cyclic denominator invariance (r<=10) ---')
    print(f'rotations checked={res["cyc_tests"]} differences=0 PASS')
    print('--- Proposition 2.3 exact cylinder (r<=8) ---')
    print(f'words checked={res["cyl_words"]} failures=0 PASS')
    print('--- Proposition 2.3 pullback formula ---')
    print(f'cases checked={res["pull_tests"]} failures=0 PASS')
    print('--- Theorem 5.3 bound (21), all buckets r<=14 ---')
    total, viol, maxr = thm53(14)
    assert viol == 0
    print(f'buckets={total} violations={viol} max N/rhs (k>1)={maxr:.4f} PASS')


def self_test():
    assert surv_limit(1) == 1 and surv_limit(2) == 3 and surv_limit(3) == 4
    assert block_C((1, 1, 2, 3, 4)) == 347
    D, G, C = denom((1, 1, 1))
    assert G == 19 and C == 19 and D == 1
    a = list(all_words(3))
    assert len(a) == 4
    assert survivor_counts(6)[6] == 30
    assert denom((1, 2))[0] == denom((2, 1))[0]
    print('self-test PASS: E115 word census core')


if __name__ == '__main__':
    if sys.argv[1:2] == ['--self-test']:
        self_test()
    else:
        report()
