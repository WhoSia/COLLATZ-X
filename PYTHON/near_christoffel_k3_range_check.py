#!/usr/bin/env python3
"""Independent k<=3 near-Christoffel range check (from the definition of B(w), no Rust code read).
For n, u with ceil(n/2) <= u < n, 3^u < 2^n, gcd(u,n)=1, c_i = floor((i+1)u/n)-floor(iu/n),
D = 2^n-3^u: words from c by k <= 3 disjoint adjacent transpositions at cyclic distance >= 2;
XOR the low 64 bits of B(w) mod D, B(w) = sum_j 3^(u-1-j) 2^(p_j) (p_j = ones). Usage:
python3 -I near_christoffel_k3_range_check.py --self-test | NMIN NMAX   (self-test checks n=2..12)."""
import sys
from math import gcd
from itertools import combinations
MASK = (1 << 64) - 1


def B_direct(w):
    u = sum(w); j = 0; s = 0
    for i, b in enumerate(w):
        if b: s += 3 ** (u - 1 - j) * 2 ** i; j += 1
    return s

def cyc_ok(a, b, n):
    d = abs(a - b); return d >= 2 and n - d >= 2


def direct_n(n):
    words = hits = fold = 0
    for u in range((n + 1) // 2, n):
        if 3 ** u >= 2 ** n: break
        if gcd(u, n) != 1: continue
        d = 2 ** n - 3 ** u
        c = [((i + 1) * u) // n - (i * u) // n for i in range(n)]
        pos = [i for i in range(n) if c[i] != c[(i + 1) % n]]
        for k in range(4):
            for sub in combinations(pos, k):
                if any(not cyc_ok(a, b, n) for a, b in combinations(sub, 2)): continue
                w = c[:]
                for i in sub: w[i], w[(i + 1) % n] = w[(i + 1) % n], w[i]
                r = B_direct(w) % d
                words += 1; fold ^= r & MASK; hits += r == 0
    return words, fold, hits

def fast_n(n):
    words = hits = fold = 0

    def add(w):
        nonlocal words, fold, hits
        w %= d; words += 1; fold ^= w & MASK; hits += w == 0

    for u in range((n + 1) // 2, n):
        if 3 ** u >= 2 ** n: break
        if gcd(u, n) != 1: continue
        d = 2 ** n - 3 ** u
        c = [((i + 1) * u) // n - (i * u) // n for i in range(n)]
        pos = [i for i in range(n) if c[i] != c[(i + 1) % n]]
        m = len(pos)
        p2 = [1] * n
        for i in range(1, n): p2[i] = (p2[i - 1] * 2) % d
        p3 = [1] * u
        for j in range(1, u): p3[j] = (p3[j - 1] * 3) % d
        bc = 0; j = 0
        for i in range(n):
            if c[i]: bc = (bc + p3[u - 1 - j] * p2[i]) % d; j += 1
        kappa = [0] * (n + 1)
        for i in range(n): kappa[i + 1] = kappa[i] + c[i]
        inv3 = pow(3, -1, d)
        t = [0] * m
        for a, i in enumerate(pos):
            if i == n - 1:
                S = (bc - p2[n - 1]) * inv3 % d
                t[a] = (p3[u - 1] - p2[n - 1] - 2 * S) % d
            else:
                v = p3[u - 1 - kappa[i]] * p2[i] % d
                t[a] = v if c[i] == 1 else (d - v) % d
        add(bc)
        for a in range(m): add(bc + t[a])
        for a in range(m):
            pa = pos[a]; ta = t[a]
            for b in range(a + 1, m):
                pb = pos[b]
                if pb - pa < 2 or (pa == 0 and pb == n - 1): continue
                tb = t[b]
                if b == m - 1: add(bc + tb + ta * inv3)
                else: add(bc + ta + tb)
                for cc in range(b + 1, m):
                    pc = pos[cc]
                    if pc - pb < 2 or (pa == 0 and pc == n - 1): continue
                    if cc == m - 1: add(bc + t[cc] + (ta + tb) * inv3)
                    else: add(bc + ta + tb + t[cc])
    return words, fold, hits

if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        for n in range(2, 13): assert fast_n(n) == direct_n(n), (n, fast_n(n), direct_n(n))
        assert direct_n(2) == (3, 0, 3) and fast_n(7) == (21, 46, 0)
        print("SELF-TEST PASS")
    else:
        a, b = int(sys.argv[1]), int(sys.argv[2]); th = 0
        for n in range(a, b + 1):
            w, f, h = fast_n(n); th += h
            print(f"XOR n={n} words={w} fold={f:016x}")
        print(f"hits_in_range={th}")
