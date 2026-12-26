#!/usr/bin/env python3
"""Exact census for the CYCLE_BW_MOD_D test: D = 2^n - 3^u dividing B(w).

For every word w of length n with u ones (u >= 1, 3^u < 2^n), exact integers:
  B(w) = sum_{j: w_j = 1} 2^j 3^(#ones after j),   D = 2^n - 3^u,
  scaled discrepancy range R = max_i (n S(i) - i u) - min_i (n S(i) - i u),
  d = R / n  (so d < 2 iff R < 2 n; d < 1.214 iff 1000 R < 1214 n).

The census enumerates every word with R < thr*n/1000 exactly and counts:
  T_n   band words, P_n primitive band words, P_n / n primitive rotation orbits,
  S_n   words with D | B(w) (integer cycle words), split primitive / non-primitive.
D | B(w) is invariant under cyclic rotation, so primitive solutions come in orbits
of size n.  A primitive solution with n >= 3 would be a nontrivial positive integer
cycle with bounded discrepancy; none exists for n <= 28 in this run.  The only
solutions are the non-primitive powers of the trivial 2-cycle words 01 and 10.

The expected random-residue count over primitive orbits is
  E_n = sum over primitive orbits of 1/D = P_n / (n D),
which is printed as log2 E_n.  Exact checks on the n = 2003 named band families
(H1 of PYTHON/bounded_discrepancy_scale_pinning.py) pin the required saving:
at n = 2003, u = 1263 the d<2 family has D^0.647 < N < D^0.648, so N is
D^0.352 below D -- the family size exponent is 0.648, the saving exponent 0.352.

Usage:
  python3 -I PYTHON/cycle_bw_mod_d_census.py --self-test
  python3 -I PYTHON/cycle_bw_mod_d_census.py --max-n 26 --thr 2000
  python3 -I PYTHON/cycle_bw_mod_d_census.py --max-n 32 --thr 1214
"""
import argparse
import sys
from math import log2
from typing import Any

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from bounded_discrepancy_short_runs import (  # noqa: E402
    build as barrier_build,
    disc_n as barrier_disc_n,
    max_u,
)
from bounded_discrepancy_scale_pinning import count_band  # noqa: E402

MASK64 = (1 << 64) - 1
BAND_TOTALS_C2 = {2: 2, 3: 3, 4: 10, 5: 25, 6: 41, 7: 98, 8: 210, 9: 354,
                  10: 687, 11: 1254, 12: 2293, 13: 4979, 14: 7156, 15: 14503, 16: 26290}
BAND_TOTALS_C1214 = {20: 6545, 22: 8065, 24: 14593, 26: 24481, 28: 45419,
                     30: 135524, 32: 162514}


def is_primitive_mask(mask: int, n: int) -> bool:
    """True iff the n-bit word (bit i = w_i) is not a proper cyclic power. O(n)."""
    if n <= 1:
        return False
    full = (1 << n) - 1
    for p in range(1, n):
        if n % p == 0:
            rot = ((mask >> p) | (mask << (n - p))) & full
            if rot == mask:
                return False
    return True


def primitive_root_mask(mask: int, n: int) -> tuple[int, int]:
    """Smallest period p | n and the p-bit root of mask. O(n)."""
    full = (1 << n) - 1
    for p in range(1, n + 1):
        if n % p == 0 and (((mask >> p) | (mask << (n - p))) & full) == mask:
            return mask & ((1 << p) - 1), p
    return mask, n


def _census_u(n: int, u: int, thr: int) -> dict[str, Any]:
    """Exact DFS over all band words of length n with u ones; O(band words * n)."""
    lim = thr * n
    p3 = [3 ** e for e in range(u + 1)]
    d = (1 << n) - (3 ** u)
    total = prim = prim_sol = nonprim_sol = 0
    xor_digest = sum_digest = 0
    stack = [(0, 0, 0, 0, 0, 0, 0)]  # i, k, E, lo, hi, B, mask
    while stack:
        i, k, e, lo, hi, bw, mask = stack.pop()
        if i == n:
            if k == u and (hi - lo) * 1000 < lim:
                total += 1
                res = bw % d
                xor_digest ^= res
                sum_digest = (sum_digest + res) & MASK64
                is_prim = is_primitive_mask(mask, n)
                prim += int(is_prim)
                prim_sol += int(res == 0 and is_prim)
                nonprim_sol += int(res == 0 and not is_prim)
            continue
        if k > u or k + (n - i) < u or (hi - lo) * 1000 >= lim:
            continue
        e0 = e - u
        lo0, hi0 = (lo if lo < e0 else e0), (hi if hi > e0 else e0)
        if (hi0 - lo0) * 1000 < lim and k + (n - i - 1) >= u:
            stack.append((i + 1, k, e0, lo0, hi0, bw, mask))
        if k < u:
            e1 = e + n - u
            lo1, hi1 = (lo if lo < e1 else e1), (hi if hi > e1 else e1)
            if (hi1 - lo1) * 1000 < lim:
                term = (1 << i) * p3[u - 1 - k]
                stack.append((i + 1, k + 1, e1, lo1, hi1, bw + term, mask | (1 << i)))
    if prim % n:
        raise AssertionError("primitive count is not a multiple of n")
    return {"n": n, "u": u, "total": total, "primitive": prim, "orbits": prim // n,
            "prim_sol": prim_sol, "nonprim_sol": nonprim_sol, "D_bits": d.bit_length(),
            "xor": xor_digest, "sum": sum_digest}


def census(n: int, thr: int) -> list[dict[str, Any]]:
    """All (n, u) census rows for length n; O(sum_u band words * n)."""
    return [_census_u(n, u, thr) for u in range(1, max_u(n) + 1)]


def _self_test_helpers() -> int:
    """Helper and rotation controls. Returns the number of checks."""
    checks = 0
    assert is_primitive_mask(0b10, 2) and not is_primitive_mask(0b0101, 4)
    checks += 2
    assert is_primitive_mask(0b1100, 4)
    checks += 1
    assert primitive_root_mask(0b0101, 4) == (0b01, 2)
    checks += 1
    return checks


def _self_test_small() -> int:
    """Census controls for n = 2..16 and the narrow band at n = 20..24."""
    checks, total = 0, 0
    for n in range(2, 17):
        rows = census(n, 2000)
        tn = sum(r["total"] for r in rows)
        assert tn == BAND_TOTALS_C2[n], (n, tn)
        checks += 1
        total += tn
        ps = sum(r["prim_sol"] for r in rows)
        ns = sum(r["nonprim_sol"] for r in rows)
        if n == 2:
            assert ps == 2 and ns == 0, (n, ps, ns)
        elif n % 2 == 0:
            assert ps == 0 and ns == 2, (n, ps, ns)
        else:
            assert ps == 0 and ns == 0, (n, ps, ns)
        checks += 1
        if n >= 3:
            assert all(r["prim_sol"] == 0 for r in rows), n
            checks += 1
    assert total == sum(BAND_TOTALS_C2.values())
    checks += 1
    for n in (20, 22, 24):
        assert sum(r["total"] for r in census(n, 1214)) == BAND_TOTALS_C1214[n], n
        checks += 1
    return checks


def _self_test_named() -> int:
    """Named n = 2003 band family: B mod D != 0 and the exact saving inequalities."""
    n = 2003
    u = max_u(n)
    d = (1 << n) - (3 ** u)
    _, w = barrier_build(n, u, 3)
    assert barrier_disc_n(w) < 2 * n
    bw, k = 0, 0
    for t, b in enumerate(w):
        if b:
            bw += 3 ** (u - 1 - k) * (1 << t)
            k += 1
    assert bw % d != 0
    n2 = count_band(n, u, 2)
    n3 = count_band(n, u, 3)
    assert pow(n2, 1000) > pow(d, 647) and pow(n2, 1000) < pow(d, 648)
    assert pow(n3, 1000) > pow(d, 802) and pow(n3, 1000) < pow(d, 803)
    assert n2 < d
    print(f"n=2003 u={u} log2(N2)/n={log2(n2) / n:.4f} log2(D/N2)={log2(d) - log2(n2):.1f} "
          f"saving exponent={(log2(d) - log2(n2)) / log2(d):.4f}")
    return 6


def self_test() -> int:
    """Run all census controls; raise AssertionError on the first failure."""
    checks = _self_test_helpers() + _self_test_small() + _self_test_named()
    print(f"PASS: {checks} census controls; no cycle excluded beyond the finite census.")
    return 0


def _format_row(r: dict[str, Any]) -> str:
    """One output line for a census row with log2 of the random expectation."""
    e = (log2(r["primitive"]) - log2(r["n"]) - log2((1 << r["n"]) - 3 ** r["u"])
         if r["primitive"] else float("-inf"))
    return (f"n={r['n']:3d} u={r['u']:3d} total={r['total']:9d} prim={r['primitive']:9d} "
            f"orbits={r['orbits']:9d} prim_sol={r['prim_sol']} nonprim_sol={r['nonprim_sol']} "
            f"log2E={e:8.2f} xor={r['xor']:016x} sum={r['sum']:016x}")


def main(argv: list[str] | None = None) -> int:
    """CLI entry: run --self-test or print census rows for n_min..max_n."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--max-n", type=int, default=26)
    parser.add_argument("--min-n", type=int, default=2)
    parser.add_argument("--thr", type=int, default=2000)
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    assert 2 <= args.min_n <= args.max_n
    rows = [(n, r) for n in range(args.min_n, args.max_n + 1)
            for r in census(n, args.thr) if r["total"]]
    for _, r in rows:
        print(_format_row(r))
    print(f"TOTAL band words {sum(r['total'] for _, r in rows)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
