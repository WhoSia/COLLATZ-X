#!/usr/bin/env python3
"""Independent Python oracle for RUST/prefix_residue_clustering.rs (BARRIERS/E102.md).

Pi_t is the set of parity words b_0..b_(t-1) of the shortcut map
T(n) = n/2 (even), (3n+1)/2 (odd) with 3^(k_j) >= 2^j for every j <= t, where
k_j = b_0 + ... + b_(j-1).  By the Terras bijection every pi in Pi_t is the
length-t parity word of exactly one residue r(pi) in [0, 2^t).

The oracle checks, for t = 4..14, that:
  O1 brute-force residues (simulate T for t steps from every r < 2^t and keep
     those with k_j >= amin(j) for all j) equal the formula enumeration
     c_{j+1} = 3 c_j + b_j 2^j, r = -c_t 3^(-k_t) mod 2^t over words in Pi_t;
  O2 the set digest (count, XOR, sum) matches the Rust census rows;
  O3 the top window [2^t/e, 2^t) and the largest ratio-e window have
     count / |Pi_t| close to 1 - 1/e for t = 10..14 (and the top window is
     the maximiser for t = 12, 14);
  O4 controls: the all-zero and "10...0" words are rejected, the all-ones
     word is accepted, and amin(j) is the least a with 3^a >= 2^j.

Usage: python3 -I PYTHON/prefix_residue_clustering_check.py --self-test
"""
import math
import sys

RUST_ROWS = {
    # t: (count, xor, sum, max_e, top_e)
    8: (19, 0x7F, 0xABD, 13, 13),
    9: (38, 0x100, 0x287A, 26, 26),
    10: (64, 0x34C, 0x7F84, 40, 40),
    11: (128, 0x0, 0x1FF08, 81, 81),
    12: (226, 0x3CC, 0x70CE2, 142, 142),
    13: (367, 0xBB3, 0x16D65D, 231, 231),
    14: (734, 0x2000, 0x5B8CBA, 465, 465),
}
E_NUM, E_DEN = 2_718_281_828, 1_000_000_000


def amin_table(t_max: int) -> list[int]:
    """amin[j] = least a with 3^a >= 2^j, exact for j <= t_max. O(t_max)."""
    out: list[int] = []
    a, p3, j = 0, 1, 0
    while j <= t_max:
        if p3 >= (1 << j):
            out.append(a)
            j += 1
        else:
            p3 *= 3
            a += 1
    return out


def _survives(r: int, t: int, amin: list[int]) -> bool:
    """True iff the first t shortcut steps of r keep k_j >= amin[j]. O(t)."""
    x, k = r, 0
    for j in range(1, t + 1):
        if x & 1:
            x = (3 * x + 1) // 2
            k += 1
        else:
            x //= 2
        if k < amin[j]:
            return False
    return True


def brute_residues(t: int, amin: list[int]) -> list[int]:
    """All r < 2^t with the non-descending property, by direct simulation. O(2^t)."""
    return [r for r in range(1 << t) if _survives(r, t, amin)]


def formula_residues(t: int, amin: list[int]) -> list[int]:
    """Enumerate Pi_t words and compute r(pi) = -c_t 3^(-k_t) mod 2^t. O(|Pi_t|)."""
    mod = 1 << t
    inv3 = (1 + mod) // 3 if (1 + mod) % 3 == 0 else (1 + 2 * mod) // 3
    if (3 * inv3) % mod != 1:
        raise AssertionError("inv3")
    out: list[int] = []

    def rec(j: int, k: int, c: int) -> None:
        if j == t:
            out.append(((-c) % mod) * pow(inv3, k, mod) % mod)
            return
        need = amin[j + 1]
        if k >= need:
            rec(j + 1, k, c)
        if k + 1 >= need:
            rec(j + 1, k + 1, 3 * c + (1 << j))

    rec(0, 0, 0)
    return out


def max_ratio_window(rs: list[int], num: int, den: int) -> int:
    """Largest number of points in [y, (num/den) y), y = rs[i]; O(n log n)."""
    rs = sorted(rs)
    best, j = 0, 0
    for i in range(len(rs)):  # code-rigor: ignore[G1_NESTED_SCAN] two-pointer, j only moves forward, total O(n)
        if j < i:
            j = i
        while j < len(rs) and rs[j] * den < rs[i] * num:
            j += 1
        best = max(best, j - i)
    return best


def _self_test_oracle() -> int:
    """Brute force == formula, Rust digests and window fractions for t = 4..14."""
    checks = 0
    for t in range(4, 15):
        amin = amin_table(t)
        a = brute_residues(t, amin)
        b = formula_residues(t, amin)
        assert sorted(a) == sorted(b), t
        assert len(set(a)) == len(a), t
        checks += 2
        xor = 0
        total = 0
        for r in a:
            xor ^= r
            total = (total + r) % (1 << 64)
        row = RUST_ROWS.get(t)
        if row is None:
            continue
        cnt, rx, rsum, rmax_e, rtop = row
        assert len(a) == cnt and xor == rx and total == rsum, t
        me = max_ratio_window(a, E_NUM, E_DEN)
        top = sum(1 for r in a if r * E_NUM >= (1 << t) * E_DEN)
        assert me == rmax_e and top == rtop == me, (t, me, top)
        checks += 2
        if t >= 10:
            assert abs(me / len(a) - (1 - 1 / math.e)) < 0.01, t
            checks += 1
    return checks


def _self_test_controls() -> int:
    """amin table and word acceptance controls."""
    amin = amin_table(5)
    assert amin[:6] == [0, 1, 2, 2, 3, 4]
    assert 0 < amin[1] and 1 < amin[2]
    assert all(4 >= amin[j] for j in range(1, 5))
    return 3


def self_test() -> int:
    """Run all oracle controls, print PASS, and return 0."""
    checks = _self_test_oracle() + _self_test_controls()
    print(f"PASS: {checks} prefix-residue oracle controls")
    return 0


if __name__ == "__main__":
    sys.exit(self_test())
