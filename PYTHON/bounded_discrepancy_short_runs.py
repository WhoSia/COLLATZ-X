#!/usr/bin/env python3
"""Exact controls for the bounded-discrepancy short-run barrier
(RESEARCH/ROTATION_LOCALIZATION.md, "Bounded discrepancy is not excluded by
localization"). Standard library only; deterministic.

Construction: lower Christoffel word c of slope u/n (u the largest exponent
with 3^u < 2^n). Every zero position i>=1 of c is preceded by a one; the pair
(i-1,i)=10 is swapped to 01 when the i-th bit of a splitmix64 stream is set.

  K1 slope preserved, w primitive, cyclic discrepancy d < 2 (exact, via n*e).
  K2 every shift 0<h<n has longest cyclic agreement run g_h < 6 log2 n + 12.
  K3 g_h is below the premise-R bound 14.3 log2 n + 1.585 d + 10.28 at every h.
  K4 eligible zeros: every window of 3 consecutive positions holds a zero.
  K5 the word is not an integer cycle word (B mod D != 0): positive control
     that the barrier concerns the necessary criterion, not actual cycles.
  N1 negative control: c itself has g_h = n-2 at h = u^(-1) mod n.
  N2 negative control: a periodic word fails primitivity (some g_h = n).
Prints TOTAL <checks> FAIL <failures>; exit status 0 iff no failure.
"""
import sys
from fractions import Fraction
from math import log2, gcd

TOTAL = 0
FAILS = []


def chk(name, ok):
    global TOTAL
    TOTAL += 1
    if not ok:
        FAILS.append(name)


def splitmix64(seed):
    x = seed & 0xFFFFFFFFFFFFFFFF
    while True:
        x = (x + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
        z = x
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF
        yield z ^ (z >> 31)


def max_u(n):
    u = 0
    while 3 ** (u + 1) < 2 ** n:
        u += 1
    return u


def christoffel(n, u):
    return [((i + 1) * u) // n - (i * u) // n for i in range(n)]


def build(n, u, seed):
    c = christoffel(n, u)
    w = c[:]
    g = splitmix64(seed)
    for i in range(1, n):
        bit = next(g) & 1
        if c[i] == 0 and c[i - 1] == 1 and bit:
            w[i - 1], w[i] = 0, 1
    return c, w


def disc_n(w):
    """n*d as an exact integer: max-min of n*S(i) - i*u over i=0..n-1."""
    n, u = len(w), sum(w)
    s, vals = 0, []
    for i in range(n):
        vals.append(n * s - i * u)
        s += w[i]
    return max(vals) - min(vals)


def runs(w):
    """g_h for all 0<h<n via bit masks: longest cyclic run of agreement."""
    n = len(w)
    full = (1 << n) - 1
    x = sum(b << i for i, b in enumerate(w))
    out = {}
    for h in range(1, n):
        r = ((x >> h) | (x << (n - h))) & full
        a = full & ~(x ^ r)
        if a == full:
            out[h] = n
            continue
        # rotate so that a zero sits at the top bit, then linear runs = cyclic runs
        z = (full & ~a).bit_length() - 1
        a = ((a >> (z + 1)) | (a << (n - z - 1))) & full
        g = 0
        while a:
            a &= a << 1
            g += 1
        out[h] = g
    return out


def B(w):
    u = sum(w)
    k, s = 0, 0
    for t, b in enumerate(w):
        if b:
            s += 3 ** (u - 1 - k) * 2 ** t
            k += 1
    return s


def main():
    for n, seed in [(601, 1), (1009, 2), (2003, 3), (4001, 4), (1009, 5), (2003, 6)]:
        u = max_u(n)
        c, w = build(n, u, seed)
        swaps = sum(1 for i in range(n) if w[i] != c[i]) // 2
        chk(f"K1 slope n={n}", sum(w) == u)
        dn = disc_n(w)
        chk(f"K1 d<2 n={n}", dn < 2 * n)
        d = Fraction(dn, n)
        z = [i for i in range(n) if c[i] == 0]
        chk(f"K4 zero gaps n={n}", all((z[(j + 1) % len(z)] - z[j]) % n <= 3 for j in range(len(z))))
        g = runs(w)
        gmax = max(g.values())
        chk(f"K1 primitive n={n}", gmax < n)
        chk(f"K2 n={n}", gmax < 6 * log2(n) + 12)
        rhin = 14.3 * log2(n) + 1.585 * float(d) + 10.28
        chk(f"K3 n={n}", gmax < rhin)
        D = 2 ** n - 3 ** u
        chk(f"K5 n={n}", B(w) % D != 0)
        # N1: Christoffel word, shift u^{-1}
        hinv = pow(u, -1, n) if gcd(u, n) == 1 else None
        if hinv is not None:
            gc = runs(c)
            chk(f"N1 n={n}", gc[hinv] == n - 2 and gc[hinv] > rhin)
        print(f"n={n} u={u} seed={seed} swaps={swaps} d={float(d):.4f} max_g={gmax} "
              f"6log2n+12={6*log2(n)+12:.1f} rhin={rhin:.1f} argmax_h={max(g, key=g.get)}")
    # N2 periodic word
    v = [1, 1, 0, 1, 0, 1, 1, 0]
    p = v * 40
    gp = runs(p)
    chk("N2 periodic", max(gp.values()) == len(p))
    print(f"TOTAL {TOTAL} FAIL {len(FAILS)}")
    for f in FAILS:
        print("FAILED", f)
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
