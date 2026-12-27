#!/usr/bin/env python3
"""E103: Parseval barrier for uniform exponential-sum bounds on B(w) mod D.

Setting (E101): for a family F of N shortcut words of length n with u ones,
D = 2^n - 3^u, S(a) = sum_{w in F} e(a B(w) / D).  Completion gives
  #{w in F : D | B(w)} = N/D + (1/D) sum_{a != 0} S(a).                  (1)

Proposition (Parseval barrier).  For every family with 1 <= N <= D,
  max_{a != 0} |S(a)|^2 >= (D C - N^2)/(D - 1) >= N (D - N)/(D - 1),      (2)
where C = sum_r h_r^2 >= N is the collision count of the residues B(w) mod D.
Consequently, with M = max_{a != 0} |S(a)|:
  N/D + ((D - 1)/D) M >= 1,                                              (3)
so no uniform bound on |S(a)| can prove that (1) vanishes, and
  N/D + (1/D) sum_{a != 0} |S(a)| >= 1                                   (4)
for the L1 completion bound as well (sum |S|^2 <= M sum |S|, M <= N).
With the rotation orbit structure (solutions come in multiples of n), the
uniform route needs M < n - N/D, which (2) forbids as soon as
N (D - N)/(D - 1) >= n^2.

At n = 2003, u = 1263 (d < 2 band, N = D^0.6475) the registered estimate
  |S(a)| <= N D^(-0.35)  for all a != 0
is false for every family of that size, because N D^(-0.35) < sqrt(N(D-N)/(D-1)).
Exactly: a uniform saving N D^(-theta) is compatible with (2) only for
theta <= 0.323..., while it would exclude the orbit count only for
theta > 0.642...: the two ranges are disjoint.

The script verifies (2)-(4) on actual band rows by exact histograms and an
FFT (Parseval is checked exactly against D*C), and verifies the n = 2003
comparisons with exact integer powers.

Usage:
  python3 -I PYTHON/fourier_completion_barrier.py --self-test
  python3 -I PYTHON/fourier_completion_barrier.py --max-n 22
"""
import argparse
import sys
from math import isqrt, log2

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from bounded_discrepancy_scale_pinning import count_band  # noqa: E402
from bounded_discrepancy_short_runs import max_u  # noqa: E402


def band_residues(n: int, u: int, thr: int) -> list[int]:
    """B(w) mod D for every band word (range R*1000 < thr*n), same DFS as E101."""
    lim = thr * n
    p3 = [3 ** e for e in range(u + 1)]
    d = (1 << n) - 3 ** u
    out = []
    stack = [(0, 0, 0, 0, 0, 0)]  # i, k, E, lo, hi, B
    while stack:
        i, k, e, lo, hi, bw = stack.pop()
        if i == n:
            if k == u and (hi - lo) * 1000 < lim:
                out.append(bw % d)
            continue
        if k + (n - i) < u or (hi - lo) * 1000 >= lim:
            continue
        e0 = e - u
        lo0, hi0 = min(lo, e0), max(hi, e0)
        if (hi0 - lo0) * 1000 < lim and k + (n - i - 1) >= u:
            stack.append((i + 1, k, e0, lo0, hi0, bw))
        if k < u:
            e1 = e + n - u
            lo1, hi1 = min(lo, e1), max(hi, e1)
            if (hi1 - lo1) * 1000 < lim:
                stack.append((i + 1, k + 1, e1, lo1, hi1,
                              bw + (1 << i) * p3[u - 1 - k]))
    return out


def row_stats(n: int, u: int, thr: int) -> dict:
    """Exact N, C, solutions; FFT max and L1 of S(a), a != 0. O(D log D)."""
    d = (1 << n) - 3 ** u
    res = band_residues(n, u, thr)
    big_n = len(res)
    h = np.bincount(np.array(res, dtype=np.int64), minlength=d).astype(np.float64)
    coll = int(sum(int(x) * int(x) for x in np.bincount(np.array(res, dtype=np.int64))))
    sols = int(h[0])
    s = np.fft.fft(h)  # S(a) up to conjugation: sum_r h_r e(-a r / D)
    mag = np.abs(s)
    parseval = float(np.sum(mag ** 2))
    exact = d * coll
    if abs(parseval - exact) > 1e-7 * exact + 1e-6:
        raise AssertionError(("Parseval mismatch", n, u, parseval, exact))
    if abs(mag[0] - big_n) > 1e-6 * big_n + 1e-9:
        raise AssertionError(("S(0) != N", n, u))
    rest = mag[1:]
    m = float(rest.max()) if d > 1 else 0.0
    l1 = float(rest.sum())
    lb2 = (d * coll - big_n * big_n) / (d - 1) if d > 1 else 0.0
    return {"n": n, "u": u, "D": d, "N": big_n, "C": coll, "sol": sols,
            "M": m, "lb": lb2 ** 0.5, "Linf_bound": big_n / d + (d - 1) / d * m,
            "L1_bound": big_n / d + l1 / d}


def check_row(r: dict) -> int:
    """Assert (2), (3), (4) and the completion identity sanity. Returns checks."""
    eps = 1e-9
    assert r["M"] ** 2 >= r["lb"] ** 2 * (1 - 1e-9) - eps, r
    assert r["lb"] ** 2 >= r["N"] * (r["D"] - r["N"]) / (r["D"] - 1) - eps, r
    assert r["Linf_bound"] >= 1 - 1e-9, r
    assert r["L1_bound"] >= 1 - 1e-9, r
    assert r["L1_bound"] >= r["sol"] - 1e-6 and r["Linf_bound"] >= r["L1_bound"] - 1e-6, r
    return 5


def theta_ok(nn: int, d: int, k: int) -> bool:
    """Exact: is N D^(-k/2000) >= sqrt(N (D-N)/(D-1)), i.e. compatible with (2)?
    Squared: N (D-1) >= (D-N) D^(k/1000)  <=>  (N(D-1))^1000 >= (D-N)^1000 D^k."""
    return (nn * (d - 1)) ** 1000 >= (d - nn) ** 1000 * d ** k


def theta_excludes(nn: int, d: int, n: int, k: int) -> bool:
    """Exact: is N D^(-k/1000) < n - N/D, i.e. would the uniform bound exclude orbits?
    <=> N^1000 D^1000 < (nD - N)^1000 D^k."""
    return (nn * d) ** 1000 < (n * d - nn) ** 1000 * d ** k


def named_2003() -> dict:
    """n = 2003, u = 1263, d < 2 band (count_band, as in E101): exact comparisons."""
    n, u = 2003, 1263
    d = (1 << n) - 3 ** u
    nn = count_band(n, u, 2)
    assert nn ** 1000 > d ** 647 and nn ** 1000 < d ** 648  # E101 receipt
    # registered estimate theta = 0.35 (k = 700 in theta_ok's 2*theta*1000 units)
    registered_false = not theta_ok(nn, d, 700)
    # largest compatible theta: 2 theta in (0.647, 0.648)
    compat_hi = max(k for k in range(640, 660) if theta_ok(nn, d, k))
    excl_lo = min(k for k in range(630, 660) if theta_excludes(nn, d, n, k))
    return {"N_log2": nn.bit_length(), "D_log2": log2(d >> (n - 60)) + (n - 60),
            "registered_false": registered_false,
            "theta_compat_max_k2000": compat_hi, "theta_excl_min_k1000": excl_lo,
            "sqrt_lb_log2": (isqrt(nn * (d - nn) // (d - 1))).bit_length()}


def self_test() -> int:
    checks = 0
    # equality case N = 1: bound (3) is exactly 1
    nn, d = 1, 97
    assert (d - nn) ** 2 <= nn * (d - nn) * (d - 1)
    checks += 1
    # negative control: a fake max below (2) must be rejected
    fake = {"n": 9, "u": 5, "D": 269, "N": 30, "C": 30, "sol": 0, "M": 1.0,
            "lb": (269 * 30 - 900) ** 0.5 / 268 ** 0.5, "Linf_bound": 1.1, "L1_bound": 1.1}
    try:
        check_row(fake)
        raise SystemExit("FAIL: fake row accepted")
    except AssertionError:
        checks += 1
    # negative control: theta_ok must accept a tiny theta and reject a large one
    assert theta_ok(10 ** 6, 10 ** 12, 100) and not theta_ok(10 ** 6, 10 ** 12, 1500)
    checks += 2
    # actual rows, d < 2 band, n = 6..16, every u
    for n in range(6, 17):
        for u in range(1, max_u(n) + 1):
            r = row_stats(n, u, 2000)
            if r["N"] == 0:
                continue
            checks += check_row(r)
            if n >= 3 and n % 2 == 1:
                assert r["sol"] == 0, r
                checks += 1
    nm = named_2003()
    assert nm["registered_false"]
    assert nm["theta_compat_max_k2000"] == 647 and nm["theta_excl_min_k1000"] in range(641, 644)
    checks += 3
    print(f"PASS: {checks} Parseval-barrier controls; n=2003 registered estimate refuted.")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--max-n", type=int, default=20)
    ap.add_argument("--thr", type=int, default=2000)
    a = ap.parse_args(argv)
    if a.self_test:
        return self_test()
    print("n u log2D N C sol M lb Linf_bound L1_bound L1/n")
    for n in range(6, a.max_n + 1):
        for u in range(1, max_u(n) + 1):
            r = row_stats(n, u, a.thr)
            if r["N"] < 2:
                continue
            check_row(r)
            print(f"{n} {u} {log2(r['D']):.2f} {r['N']} {r['C']} {r['sol']} "
                  f"{r['M']:.3f} {r['lb']:.3f} {r['Linf_bound']:.3f} {r['L1_bound']:.3f} "
                  f"{r['L1_bound'] / n:.3f}")
    nm = named_2003()
    print("n=2003 u=1263 d<2:", nm)
    return 0


if __name__ == "__main__":
    sys.exit(main())
