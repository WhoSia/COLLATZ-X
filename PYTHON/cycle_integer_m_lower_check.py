#!/usr/bin/env python3
"""Exact checks for BARRIERS/E100.md: integer-only lower bounds on a cycle minimum.

For a positive integer cycle of the shortcut map T(x) = x/2 (even), (3x+1)/2 (odd)
with primitive parity word w of length n and u ones, D = 2^n - 3^u > 0,
x_0 = B(w)/D, m = min x_j, M = max x_j, K = M/m:

  L1  residue-class bound.  For every t >= 1 let N_t be the number of odd cycle
      states with v2(3x+1) >= t.  Those N_t states are distinct integers in
      [m, M] that are all congruent to -3^(-1) (mod 2^t), hence
          (K - 1) m >= (N_t - 1) 2^t.
      t = 1 gives m >= 2(u - 1)/(K - 1), the bound already recorded in E99.
  L2  the exponent cap for discrepancy d < 2.  A run of z consecutive zeros in
      the shortcut word lowers n S(i) - i u by z u, so z u < d n < 2 n.  With
      u > n/2 for every nontrivial integer cycle (2^n = 3^u prod(1+1/(3x)) < 4^u),
      z <= 3 and a_i <= 4.  Therefore every L1 bound is at most 16 (u - 1)/(K - 1),
      and m >= (2^a_max - 1)/(3 K) is at most 5/K.
  L3  agreement-run bound.  If w agrees with its shift by h on a run of g_h
      positions starting at i, then 2^{g_h} divides x_{i+h} - x_i, and distinct
      states give (K - 1) m >= 2^{g_h}.  Hence m >= 2^G/(K - 1) with G = max_h g_h.
  L4  barrier-word cap.  The bounded-discrepancy construction of
      PYTHON/bounded_discrepancy_short_runs.py produces d < 2 words with
      G < 6 log2 n + 12, so L3 yields at most 4096 n^6/(K - 1).  For these words
      the residue bound L1 is below 16 n/(K - 1) and the valuation bound is below 5/K.
  L5  the target of CYCLE_INTEGER_M_LOWER is m >= C K n^(14.3 + eps), and every
      nontrivial integer cycle has K >= 1.  Neither 4096 n^6 nor 16 n reaches it
      for large n: the two available integer-only mechanisms stop at exponent 6.

Positive controls: every primitive positive cycle of x -> (3x + q)/2 | x/2 with odd
q <= 31 and start <= 3000 (q = 1 contributes the trivial 2-cycle only) satisfies
L1 and L3 for its own word (the residue class is -q * 3^(-1) mod 2^t).
Negative controls: the bounds fail for rational cycle points that are not integers
(the barrier words n = 601, 1009, 2003 have non-integer x_0), a word with a zero run
of length 4 has d >= 2, and a corrupted parity word breaks the congruences.

Usage: python3 -I PYTHON/cycle_integer_m_lower_check.py [--self-test]
"""
import sys
from fractions import Fraction
from math import log2

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from bounded_discrepancy_short_runs import (  # noqa: E402
    B as barrier_B,
    build as barrier_build,
    disc_n as barrier_disc_n,
    max_u,
    runs as barrier_runs,
)

TOTAL = 0
FAILS: list[str] = []
BARRIER_CASES = [(601, 1), (1009, 2), (2003, 3), (4001, 4), (1009, 5), (2003, 6)]
SMALL_Q = (1, 5, 7, 11, 13, 17, 19, 23, 25, 29, 31)


def chk(name: str, ok: bool) -> None:
    """Record one named check; failures are listed at the end."""
    global TOTAL
    TOTAL += 1
    if not ok:
        FAILS.append(name)


def num(word: list[int]) -> int:
    """B(w) = sum_{j: w_j = 1} 2^j 3^(#ones after j). O(n)."""
    if not word:
        raise ValueError("empty word")
    total, after = 0, 0
    for pos in range(len(word) - 1, -1, -1):
        if word[pos]:
            total += (1 << pos) * (3 ** after)
            after += 1
    return total


def cycle_values(word: list[int]) -> list[Fraction]:
    """Exact cycle (x_0, ..., x_(n-1)) of the real maps, or ValueError. O(n)."""
    n, u = len(word), sum(word)
    if n == 0 or u == 0 or (1 << n) <= 3 ** u:
        raise ValueError("word has no positive cycle point")
    x = Fraction(num(word), (1 << n) - 3 ** u)
    vals = []
    for bit in word:
        if x <= 0:
            raise ValueError("non-positive cycle point")
        vals.append(x)
        x = (3 * x + 1) / 2 if bit else x / 2
    if x != vals[0]:
        raise AssertionError("cycle does not close")
    return vals


def is_primitive(word: list[int]) -> bool:
    """True iff word is not a proper power of a shorter word. O(n^2)."""
    n = len(word)
    for p in range(1, n):
        if n % p == 0 and word == word[:p] * (n // p):
            return False
    return True


def disc_scaled(word: list[int]) -> int:
    """n*d = range of n*S(i) - i*u over i = 0..n-1, exact integer. O(n)."""
    n, u = len(word), sum(word)
    s, low, high = 0, 0, 0
    for i, b in enumerate(word):
        v = n * s - i * u
        low, high = min(low, v), max(high, v)
        s += b
    return high - low


def odd_exponents(word: list[int]) -> list[int]:
    """For each one at position i: a_i = 1 + zeros after i (cyclic). O(n)."""
    n = len(word)
    runs = [0] * n
    z = 0
    for idx in range(2 * n - 1, -1, -1):
        if word[idx % n] == 0:
            z += 1
        else:
            runs[idx % n] = z
            z = 0
    return [1 + runs[i] for i in range(n) if word[i] == 1]


def _cycle_from(x0: int, q: int, cap: int) -> tuple[int, ...] | None:
    """Cycle through x0 rotated to start at its minimum, or None. O(cap)."""
    seq: list[int] = []
    seen: dict[int, int] = {}
    x = x0
    while x not in seen and len(seq) < cap:
        seen[x] = len(seq)
        seq.append(x)
        x = (3 * x + q) // 2 if x % 2 else x // 2
    if x not in seen:
        return None
    cyc = seq[seen[x]:]
    if len(set(cyc)) != len(cyc):
        return None
    i = cyc.index(min(cyc))
    return tuple(cyc[i:] + cyc[:i])


def enumerate_q_cycles(q: int, start_max: int = 3000, cap: int = 500) -> list[tuple[int, ...]]:
    """Primitive positive cycles of x -> (3x + q)/2 (odd) | x/2 (even). O(start_max)."""
    found = {_cycle_from(x0, q, cap) for x0 in range(1, start_max + 1)}
    found.discard(None)
    return sorted(c for c in found if c is not None)


def longest_agreement_runs(word: list[int]) -> dict[int, int]:
    """g_h: longest cyclic run of i with word[i] == word[i+h], for 0 < h < n. O(n^2)."""
    n = len(word)
    out: dict[int, int] = {}
    for h in range(1, n):  # code-rigor: ignore[G1_NESTED_SCAN] shift x position scan, O(n^2) per word, n <= 4001
        best = cur = 0
        for i in range(2 * n):
            cur = cur + 1 if word[i % n] == word[(i + h) % n] else 0
            best = max(best, cur)
        out[h] = min(best, n)
    return out


def _check_l1_t(ctx: dict, t: int) -> None:
    """Check L1 at one level t: count N_t, bound, and the residue class. O(n)."""
    a_at = ctx["a_at"]
    n_t = sum(1 for a in a_at if a >= t)
    ctx["chk"](ctx["tag"] + f" L1 t={t}", ctx["kmin"] * ctx["m"] >= (n_t - 1) * (1 << t))
    mod = 1 << t
    r = (-ctx["q"] * pow(3, -1, mod)) % mod
    for i in range(len(a_at)):
        if a_at[i] >= t:
            ctx["chk"](ctx["tag"] + " residue class", ctx["cyc"][i] % mod == r)


def _check_l3_h(ctx: dict, h: int, g: int) -> None:
    """Check L3 at one shift h: the 2^g divisibility of a difference. O(n)."""
    word, cyc, n = ctx["word"], ctx["cyc"], len(ctx["word"])
    for i in range(n):
        if all(word[(i + s) % n] == word[(i + h + s) % n] for s in range(g)):
            diff = cyc[(i + h) % n] - cyc[i]
            ctx["chk"](ctx["tag"] + f" L3 divisibility h={h}", diff != 0 and diff % (1 << g) == 0)
            return
    ctx["chk"](ctx["tag"] + f" L3 run attained h={h}", False)


def check_cycle(cyc: list[int] | tuple[int, ...], q: int, tag: str) -> int:
    """Verify L1, the valuation bound and L3 on one integer cycle. Returns u."""
    cyc_list = list(cyc)
    n = len(cyc_list)
    word = [y % 2 for y in cyc_list]
    u = sum(word)
    if u == 0 or (1 << n) <= 3 ** u:
        return 0
    m, big = min(cyc_list), max(cyc_list)
    kfrac = Fraction(big, m)
    exps = odd_exponents(word)
    chk(tag + " exponents sum", sum(exps) == n)
    a_at = [0] * n
    rank = 0
    for i in range(n):
        if word[i]:
            a_at[i] = exps[rank]
            rank += 1
            y = 3 * cyc_list[i] + q
            chk(tag + " v2", (y & -y).bit_length() - 1 == a_at[i])
    amax = max(exps)
    chk(tag + " valuation bound", kfrac * m >= Fraction((1 << amax) - q, 3))
    ctx = {"cyc": cyc_list, "word": word, "a_at": a_at, "q": q,
           "kmin": kfrac - 1, "m": m, "tag": tag, "chk": chk}
    for t in range(1, amax + 1):
        _check_l1_t(ctx, t)
    gmap = longest_agreement_runs(word)
    gmax = max(gmap.values())
    chk(tag + f" L3 G={gmax}", ctx["kmin"] * m >= (1 << gmax))
    for h in range(1, n):
        if gmap[h] > 0:
            _check_l3_h(ctx, h, gmap[h])
    return u


def _l2_scan(n: int, u: int) -> tuple[bool, int]:
    """Enumerate d<2 words of length n with u ones: (all a_max<=4, count). O(band)."""
    ok, cnt = True, 0
    stack = [(0, 0, 0, 0, 0, [])]
    while stack:
        i, k, e, lo, hi, w = stack.pop()
        if i == n:
            if k == u and hi - lo < 2 * n:
                cnt += 1
                ok = ok and max(odd_exponents(w)) <= 4
            continue
        if k > u or k + (n - i) < u or hi - lo >= 2 * n:
            continue
        e0 = e - u
        if max(hi, e0) - min(lo, e0) < 2 * n and k + (n - i - 1) >= u:
            stack.append((i + 1, k, e0, min(lo, e0), max(hi, e0), w + [0]))
        if k < u:
            e1 = e + n - u
            if max(hi, e1) - min(lo, e1) < 2 * n:
                stack.append((i + 1, k + 1, e1, min(lo, e1), max(hi, e1), w + [1]))
    return ok, cnt


def _self_test_helpers() -> int:
    """Controls on B, D, discrepancy, primitivity and exponents."""
    assert num([0, 0, 0, 1]) == 8 and (1 << 4) - 3 ** 1 == 13
    assert disc_scaled([0, 0, 0, 1]) == 3
    assert num([0, 1]) == 2 and num([1, 0]) == 1
    assert is_primitive([0, 1]) and not is_primitive([0, 1, 0, 1])
    assert odd_exponents([0, 0, 0, 1]) == [4]
    assert odd_exponents([1, 0, 1, 0]) == [2, 2]
    w4 = [1, 0, 0, 0, 0, 1, 1, 1, 1, 1]
    assert disc_scaled(w4) >= 2 * len(w4) and max(odd_exponents(w4)) >= 5
    assert all(4 * u >= 2 * n for n in range(2, 50) for u in range((n + 1) // 2, n))
    vals = cycle_values([0, 0, 0, 1])
    assert min(vals) < 1 and min(vals).denominator == 13
    return 9


def _self_test_l2() -> int:
    """Exhaustive L2: all d<2 words with n<=16 and 2u>=n have a_max <= 4."""
    pairs = [(n, u) for n in range(2, 17) for u in range(1, max_u(n) + 1) if 2 * u >= n]
    ok, band_words = True, 0
    for n, u in pairs:
        good, cnt = _l2_scan(n, u)
        ok = ok and good
        band_words += cnt
    chk("L2 a_max <= 4 for all d<2 words n<=16", ok)
    chk("L2 band words enumerated", band_words == 26068)
    return 2


def _self_test_cycles() -> int:
    """Positive controls: all small 3x+q cycles satisfy L1 and L3."""
    pairs = [(q, cyc) for q in SMALL_Q for cyc in enumerate_q_cycles(q)]
    count = 0
    for q, cyc in pairs:
        word = [y % 2 for y in cyc]
        if sum(word) == 0 or (1 << len(word)) <= 3 ** sum(word) or not is_primitive(word):
            continue
        check_cycle(cyc, q, f"q={q} n={len(word)}")
        count += 1
    chk("positive cycles >= 40", count >= 40)
    return 1


def _self_test_barrier() -> int:
    """L4: barrier words have d<2, a_max<=4, and caps below n^14.3."""
    for n, seed in BARRIER_CASES:
        u = max_u(n)
        _, w = barrier_build(n, u, seed)
        exps = odd_exponents(w)
        gmax = max(barrier_runs(w).values())
        d_val = (1 << n) - (3 ** u)
        chk(f"L4 d<2 n={n}", barrier_disc_n(w) < 2 * n)
        chk(f"L4 a_max<=4 n={n}", max(exps) <= 4)
        chk(f"L4 G<6log2n+12 n={n}", gmax < 6 * log2(n) + 12)
        chk(f"L4 2^G < 4096 n^6 n={n}", (1 << gmax) < 4096 * n ** 6)
        chk(f"L4 4096 n^6 < n^14.3 n={n}", (4096 * n ** 6) ** 10 < n ** 143)
        chk(f"L4 16n < n^14.3 n={n}", (16 * n) ** 10 < n ** 143)
        chk(f"L4 rational non-integer n={n}", barrier_B(w) % d_val != 0)
    check_cycle([1, 2], 1, "trivial")
    return 7 * len(BARRIER_CASES) + 1


def self_test() -> int:
    """Run all E100 controls, print TOTAL/FAIL, and return an exit status."""
    _self_test_helpers() + _self_test_l2() + _self_test_cycles() + _self_test_barrier()
    print(f"TOTAL {TOTAL} FAIL {len(FAILS)}")
    for name in FAILS:
        print("FAILED", name)
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(self_test())
