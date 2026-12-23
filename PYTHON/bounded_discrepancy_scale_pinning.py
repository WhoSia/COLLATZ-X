#!/usr/bin/env python3
"""Exact controls for "Scale pinning for bounded discrepancy"
(RESEARCH/ROTATION_LOCALIZATION.md). Standard library only; deterministic.

Lambda = n ln2 - u ln3 > 0, K = 2*3^d (Corollary C: M/m <= K).
  S1 rational cycle points x_j = B(rot_j w)/D of the barrier words of
     PYTHON/bounded_discrepancy_short_runs.py (n=601,1009,2003) satisfy the
     pinning  u ln(1+1/(3M)) <= Lambda <= u/(3m),  M/m <= 2*3^d, all elements >0.
     So size-only upper bounds on m hold for these non-integer points too.
  S2 positive control: every primitive positive cycle of x -> (3x+q)/2 | x/2
     with q in {1,5,7,11,13,17,19,23,25,29,31}, start <= 3000, satisfies the
     q-version  u ln(1+q/(3M)) <= Lambda <= q u/(3m) and M/m <= 2*3^d*(1+q/(3m)).
  S3 distinctness sliver: integer cycles force Lambda <= (K-1)u/(6(u-1));
     reported: the d-range where this is not vacuous (K < 1 + 6 ln 3).
  H1 heuristic count (NOT a proof): exact number N of words of length n with
     u ones whose scaled prefix deviation n*S(i)-i*u stays in (-c*n, 0],
     c = 2, 3; prints log2(N)/n and log2(N/D) at n=2003.
Prints TOTAL <checks> FAIL <failures>; exit 0 iff no failure.
"""
import sys
from fractions import Fraction
from math import log, log2

sys.path.insert(0, __file__.rsplit('/', 1)[0])
from bounded_discrepancy_short_runs import build, max_u, disc_n, B  # noqa: E402

TOTAL, FAILS = 0, []


def chk(name, ok):
    global TOTAL
    TOTAL += 1
    if not ok:
        FAILS.append(name)


def lam(n, u):
    return n * log(2) - u * log(3)


def pin(xs, w, q, tag):
    n, u = len(w), sum(w)
    L = lam(n, u)
    m, M = min(xs), max(xs)
    d = disc_n(w) / n
    chk(tag + " positive", m > 0)
    chk(tag + " upper", L <= q * u / (3 * float(m)) * (1 + 1e-12))
    chk(tag + " lower", L >= u * log(1 + q / (3 * float(M))) * (1 - 1e-12))
    chk(tag + " ratio", float(M) / float(m) <= 2 * 3 ** d * (1 + q / (3 * float(m))) * (1 + 1e-12))
    return float(m), float(M), d, L


def rational_points(w):
    n, u = len(w), sum(w)
    D = 2 ** n - 3 ** u
    xs, x = [], Fraction(B(w), D)
    for b in w:
        xs.append(x)
        x = (3 * x + 1) / 2 if b else x / 2
    chk("S1 closes", x == xs[0])
    return xs, D


def cycles(q, X=3000, Lmax=500):
    out = set()
    for x0 in range(1, X + 1):
        x, seen = x0, set()
        for _ in range(Lmax):
            if x in seen:
                cyc, y = [], x
                while True:
                    cyc.append(y)
                    y = (3 * y + q) // 2 if y % 2 else y // 2
                    if y == x:
                        break
                i = cyc.index(min(cyc))
                out.add(tuple(cyc[i:] + cyc[:i]))
                break
            seen.add(x)
            x = (3 * x + q) // 2 if x % 2 else x // 2
    return out


def count_band(n, u, c):
    # states: E = n*S(i) - i*u, required in (-c*n, 0]; start E=0, end E=0 at i=n
    cur = {0: 1}
    for _ in range(n):
        nxt = {}
        for E, k in cur.items():
            for b in (0, 1):
                F = E + b * n - u
                if -c * n < F <= 0:
                    nxt[F] = nxt.get(F, 0) + k
        cur = nxt
    return cur.get(0, 0)


def main():
    for n, seed in [(601, 1), (1009, 2), (2003, 3)]:
        u = max_u(n)
        _, w = build(n, u, seed)
        xs, D = rational_points(w)
        chk(f"S1 non-integer n={n}", xs[0].denominator > 1)
        m, M, d, L = pin(xs, w, 1, f"S1 n={n}")
        print(f"S1 n={n} d={d:.3f} log2 m={log2(m):.2f} log2 M={log2(M):.2f} "
              f"log2(u/(3 Lambda))={log2(u / (3 * L)):.2f} log2(M/m)={log2(M / m):.2f}")
    cnt = 0
    for q in (1, 5, 7, 11, 13, 17, 19, 23, 25, 29, 31):
        for cyc in cycles(q):
            w = [y % 2 for y in cyc]
            n, u = len(w), sum(w)
            if u == 0 or 3 ** u >= 2 ** n:
                continue
            if len({tuple(w[i:] + w[:i]) for i in range(n)}) < n:
                continue
            pin(list(cyc), w, q, f"S2 q={q} n={n}")
            cnt += 1
    print(f"S2 positive controls: {cnt} primitive positive 3x+q cycles")
    chk("S2 nonempty", cnt >= 20)
    dmax = log((1 + 6 * log(3)) / 2) / log(3)
    print(f"S3 distinctness excludes something only for d < {dmax:.3f} "
          f"(K=2*3^d < 1+6 ln3), where it forces Lambda > (K-1)/6")
    chk("S3 range", 0.8 < dmax < 1.3)
    n, u = 2003, max_u(2003)
    D = 2 ** n - 3 ** u
    for c in (2, 3):
        N = count_band(n, u, c)
        print(f"H1 n={n} band={c}: log2(N)/n={log2(N) / n:.4f} log2(N/D)={log2(N) - log2(D):.1f}")
        chk(f"H1 c={c} N<D", N < D)
    print(f"TOTAL {TOTAL} FAIL {len(FAILS)}")
    for f in FAILS:
        print("FAILED", f)
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
