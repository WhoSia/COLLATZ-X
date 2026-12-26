#!/usr/bin/env python3
"""Exact scope check for the pinning bound M/m <= 2*3^d on real-map cycles.

RESEARCH/ROTATION_LOCALIZATION.md, section "Scale pinning for bounded
discrepancy" (2026-12-23), states for every positive cycle x_0, ..., x_(n-1)
of the real maps x -> (3x+1)/2 (bit 1) and x -> x/2 (bit 0) with parity word w
of length n and u ones (D = 2^n - 3^u > 0, x_0 = B(w)/D):

    u ln(1 + 1/(3M)) <= Lambda <= u/(3m),   M/m <= 2*3^d,               (P)

with m = min x_j, M = max x_j, d the cyclic discrepancy
d = max_i (S(i) - i u/n) - min_i (S(i) - i u/n), S(i) = sum_{j<i} w_j, and
Lambda = n ln 2 - u ln 3.  The note says the ratio bound uses no integrality.

This script is the registered gate PINNING-SCOPE of 2026-12-27.  Every
comparison of the ratio bound is exact integer arithmetic:

    M/m > 2*3^d  <=>  (M/m)^q > 2^q * 3^p   for d = p/q in lowest terms,
    log2(M/m) <= d log2 3 + 2 Lambda/ln2
        <=>  (M/m)^q * 3^(2u q - p) <= 2^(2 n q)   (p <= 2u q here).

Checks:
  E1  minimal counterexample w = 0001: cycle (8, 4, 2, 1)/13, d = 3/4,
      M/m = 8, 2*3^(3/4) = 4.559..., so the ratio clause of (P) is false.
  E2  exhaustive census of every word with u >= 1 and 2^n > 3^u, n <= 16:
      word count, violations of (P), per-length counts, smallest witnesses,
      violations among d < 2 and the primitive / non-primitive split.
  E3  the corrected inequality  log2(M/m) <= d log2 3 + 2 Lambda/ln2
      (equivalently M/m <= 3^d e^{2 Lambda}) holds on the whole census.
      Its proof: log2 x_i = log2 x_0 + log2 3 (S(i) - i u/n)
                 + E_i - i Lambda/(n ln 2),  0 <= E_i <= Lambda/ln 2.
  E4  integer cycles: E49 (m > 2^71) gives Lambda/ln2 <= u/(3*2^71*ln2), so
      the old +1 form follows for u <= 3*2^71 ln2 / 2 (~2.4549e21); the
      line "E49 gives 3^u >= 2^(n-1)" needs u <= 3*2^71 ln2 (~4.9099e21).
  E5  q-control: the actual 3x+q cycles of the earlier S2 control that
      violate (P), among them q = 13 with (1, 8, 4, 2); integrality of
      x -> (3x+q)/2 does not supply the missing Lambda bound, and the
      corrected inequality is q-free and holds for every such cycle.
  E6  negative controls: words with u = 0 or 2^n <= 3^u are rejected; the
      repeated trivial word 1010 satisfies both bounds; the rotation
      invariance of the violation on 0001 is asserted.

Complexity: the census is O(2^n_max * n_max) exact Fraction operations with
n_max = 16 (112,892 words, about 5 seconds).  Finite controls only; the
corrected inequality is a paper proof, not a computed theorem.

Usage: python3 -I PYTHON/pinning_scope_check.py [--self-test]
"""
import sys
from decimal import Decimal, getcontext
from fractions import Fraction
from itertools import product

N_MAX = 16
E49_FLOOR_BITS = 71
getcontext().prec = 60
LN2 = Decimal(2).ln()
LN3 = Decimal(3).ln()
LOG2_3 = LN3 / LN2


def numer(word: list[int]) -> int:
    """B(w) = sum_{j: w_j=1} 2^j 3^{#ones after j} for a nonempty word. O(n)."""
    if not word:
        raise ValueError("the empty word has no numerator")
    total, ones_after = 0, 0
    for position in range(len(word) - 1, -1, -1):
        if word[position] == 1:
            total += (1 << position) * (3 ** ones_after)
            ones_after += 1
    return total


def cycle_values(word: list[int]) -> list[Fraction]:
    """Real-map cycle (x_0, ..., x_(n-1)) with parity word w, exact. O(n)."""
    n = len(word)
    u = sum(word)
    if n == 0 or u == 0 or (1 << n) <= 3 ** u:
        raise ValueError(("no positive cycle point for this word", word))
    x = Fraction(numer(word), (1 << n) - 3 ** u)
    values: list[Fraction] = []
    for bit in word:
        if x <= 0:
            raise ValueError(("cycle value is not positive", word))
        values.append(x)
        x = (3 * x + 1) / 2 if bit == 1 else x / 2
    if x != values[0]:
        raise AssertionError(("the cycle does not close", word))
    return values


def disc_scaled(word: list[int]) -> int:
    """n*d as an exact integer: max - min of n*S(i) - i*u over i = 0..n-1. O(n)."""
    n = len(word)
    if n == 0:
        raise ValueError("the empty word has no discrepancy")
    u = sum(word)
    s = 0
    low, high = 0, 0
    for i, bit in enumerate(word):
        value = n * s - i * u
        low = min(low, value)
        high = max(high, value)
        s += bit
    return high - low


def is_primitive(word: list[int]) -> bool:
    """True iff w is not a proper power of a shorter word. O(n^2) worst case."""
    n = len(word)
    if n == 0:
        raise ValueError("the empty word is not primitive")
    for period in range(1, n):
        if n % period == 0 and word == word[:period] * (n // period):
            return False
    return True


def violates_old_bound(word: list[int]) -> bool:
    """True iff M/m > 2*3^d for the cycle point of w, compared exactly. O(n)."""
    values = cycle_values(word)
    ratio = max(values) / min(values)
    d = Fraction(disc_scaled(word), len(word))
    p, q = d.numerator, d.denominator
    left = ratio.numerator ** q
    right = (ratio.denominator ** q) * (1 << q) * (3 ** p)
    return left > right


def satisfies_corrected(word: list[int]) -> bool:
    """True iff log2(M/m) <= d log2 3 + 2 Lambda/ln2, compared exactly. O(n)."""
    values = cycle_values(word)
    n, u = len(word), sum(word)
    ratio = max(values) / min(values)
    d = Fraction(disc_scaled(word), n)
    p, q = d.numerator, d.denominator
    left = (ratio.numerator ** q) * (3 ** max(0, 2 * u * q - p))
    right = (ratio.denominator ** q) * (1 << (2 * n * q)) * (3 ** max(0, p - 2 * u * q))
    return left <= right


def fraction_to_decimal(value: Fraction) -> Decimal:
    """Decimal value of a positive Fraction at the module precision. O(1)."""
    if value <= 0:
        raise ValueError(("value must be positive", value))
    return Decimal(value.numerator) / Decimal(value.denominator)


def decimal_log2(value: Fraction) -> Decimal:
    """log2(value) of a positive Fraction at 60-digit precision. O(1)."""
    return (fraction_to_decimal(value).ln()) / LN2


def decimal_log3(fraction: Fraction) -> Decimal:
    """3^fraction (a Fraction) at 60-digit precision. O(1)."""
    exponent = fraction_to_decimal(fraction) * LN3
    return exponent.exp()


def new_stats() -> dict[str, object]:
    """Empty census accumulator with every counter initialised. O(1)."""
    return {
        "total": 0, "violations": 0, "corrected_failures": 0,
        "per_length": {}, "words_per_length": {},
        "smallest": None, "d_below_two": 0,
        "primitive_hits": 0, "nonprimitive_hits": 0,
        "rotations_of_0001": [], "strongest": (-1.0, ""),
    }


def record_word(bits: list[int], stats: dict[str, object]) -> None:
    """Add one admissible word to the census accumulator. O(n)."""
    n = len(bits)
    u = sum(bits)
    stats["total"] += 1
    words_per_length = stats["words_per_length"]
    assert isinstance(words_per_length, dict)
    words_per_length[n] = words_per_length.get(n, 0) + 1
    if not satisfies_corrected(bits):
        stats["corrected_failures"] += 1
    if not violates_old_bound(bits):
        return
    stats["violations"] += 1
    per_length = stats["per_length"]
    assert isinstance(per_length, dict)
    per_length[n] = per_length.get(n, 0) + 1
    text = "".join(map(str, bits))
    if stats["smallest"] is None:
        stats["smallest"] = (n, text)
    if n == 4:
        stats["rotations_of_0001"].append(text)
    d = Fraction(disc_scaled(bits), n)
    if d < 2:
        stats["d_below_two"] += 1
    if is_primitive(bits):
        stats["primitive_hits"] += 1
    else:
        stats["nonprimitive_hits"] += 1
    values = cycle_values(bits)
    ratio = max(values) / min(values)
    gap = decimal_log2(ratio) - d.numerator * LOG2_3 / d.denominator
    strength = float(gap / (Decimal(n) - Decimal(u) * LOG2_3))
    strongest = stats["strongest"]
    assert isinstance(strongest, tuple)
    if strength > strongest[0]:
        stats["strongest"] = (strength, text)


def census(n_min: int, n_max: int) -> dict[str, object]:
    """Enumerate every admissible word of length n_min..n_max. O(2^n_max n_max)."""
    stats = new_stats()
    for n in range(n_min, n_max + 1):  # code-rigor: ignore[G1_NESTED_SCAN] exhaustive census O(2^n_max n_max)
        for word in product((0, 1), repeat=n):
            if sum(word) == 0 or (1 << n) <= 3 ** sum(word):
                continue
            record_word(list(word), stats)
    stats["rotations_of_0001"] = sorted(stats["rotations_of_0001"])
    return stats


def check_minimal_witness() -> None:
    """E1: verify the w = 0001 witness and its four rotations. O(1)."""
    word = [0, 0, 0, 1]
    want = [Fraction(8, 13), Fraction(4, 13), Fraction(2, 13), Fraction(1, 13)]
    values = cycle_values(word)
    if values != want:
        raise AssertionError(("0001 cycle values", values))
    if disc_scaled(word) != 3:
        raise AssertionError(("0001 n*d", disc_scaled(word)))
    if not violates_old_bound(word):
        raise AssertionError("0001 violates the old bound")
    if not satisfies_corrected(word):
        raise AssertionError("0001 satisfies the corrected bound")
    ratio = max(values) / min(values)
    bound = Decimal(2) * decimal_log3(Fraction(3, 4))
    if not (ratio == 8 and Decimal(ratio.numerator) > bound):
        raise AssertionError(("0001 ratio does not exceed 2*3^(3/4)", ratio))
    log2_ratio = float(decimal_log2(ratio))
    old_line = 0.75 * float(LOG2_3) + 1
    corrected_line = 0.75 * float(LOG2_3) + 2 * (4 - float(LOG2_3))
    print(f"E1 witness w=0001: cycle (8,4,2,1)/13, d=3/4, M/m=8, "
          f"2*3^(3/4)={bound:.6f}, log2(M/m)={log2_ratio:.4f}, "
          f"d log2 3+1={old_line:.6f}, d log2 3+2 Lambda/ln2={corrected_line:.4f}")


def check_small_census(n_max: int) -> dict[str, object]:
    """Run the census up to n_max and enforce its self-consistency. O(2^n_max)."""
    data = census(1, n_max)
    if data["corrected_failures"] != 0:
        raise AssertionError(("corrected bound failed", data["corrected_failures"]))
    if n_max >= 4 and data["smallest"] != (4, "0001"):
        raise AssertionError(("smallest witness changed", data["smallest"]))
    return data


def report_census(data: dict[str, object]) -> None:
    """Print E2 and E3 summaries from a census dictionary. O(1)."""
    print(f"E2 census n<=16: words={data['total']} old-bound violations="
          f"{data['violations']} corrected-bound failures={data['corrected_failures']}")
    per = data["per_length"]
    print("E2 violations by length: "
          + " ".join(f"{n}:{per[n]}" for n in sorted(per) if n >= 4))
    print(f"E2 smallest witness n={data['smallest'][0]} word={data['smallest'][1]}; "
          f"n=4 witnesses {data['rotations_of_0001']}")
    print(f"E2 violations with d<2: {data['d_below_two']}; primitive "
          f"{data['primitive_hits']}, non-primitive {data['nonprimitive_hits']}")
    print(f"E3 corrected inequality log2(M/m)<=d log2 3+2 Lambda/ln2: failures "
          f"{data['corrected_failures']} of {data['total']}; largest (lhs-d log2 3)/"
          f"(Lambda/ln2)={data['strongest'][0]:.4f} at {data['strongest'][1]}")


def integer_scope_constants() -> tuple[Decimal, Decimal]:
    """E4 constants: 3*ln2*2^71/2 and 3*ln2*2^71, 60-digit Decimal. O(1)."""
    floor = Decimal(2) ** E49_FLOOR_BITS
    return Decimal(3) * LN2 * floor / 2, Decimal(3) * LN2 * floor


def report_integer_scope() -> None:
    """E4: print the u range where E49 turns the correction term <= 1."""
    plus_one, power_gap = integer_scope_constants()
    print(f"E4 E49 (m>2^71): 2 Lambda/ln2 <= 1 for u <= floor(3 ln2 2^71 / 2) = "
          f"{int(plus_one)}; the line 3^u>=2^(n-1) needs u <= "
          f"floor(3 ln2 2^71) = {int(power_gap)}")


def q_cycles(q: int, limit: int = 3000) -> list[tuple[int, ...]]:
    """All primitive positive T_q cycles met from starts <= limit. O(limit log)."""
    seen: set[int] = set()
    found: set[tuple[int, ...]] = set()
    for start in range(1, limit + 1):  # code-rigor: ignore[G1_NESTED_SCAN] each start is walked once; seen makes the total O(limit log limit)
        if start in seen:
            continue
        path: list[int] = []
        where: dict[int, int] = {}
        x = start
        while x not in where and x not in seen and len(path) < 1000:
            where[x] = len(path)
            path.append(x)
            x = (3 * x + q) // 2 if x & 1 else x // 2
        if x in where and x > 0:
            cycle = path[where[x]:]
            low = cycle.index(min(cycle))
            found.add(tuple(cycle[low:] + cycle[:low]))
        seen.update(path)
    return sorted(found)


def check_q_controls() -> tuple[int, int]:
    """E5: test old and corrected bounds on small 3x+q integer cycles. O(1)."""
    cycle = (1, 8, 4, 2)
    x = 1
    for y in (8, 4, 2, 1):
        x = (3 * x + 13) // 2 if x & 1 else x // 2
        if x != y:
            raise AssertionError(("the q=13 cycle (1,8,4,2) does not close", x))
    old_failures = 0
    corrected_failures = 0
    tested = 0
    example = None
    for q in (5, 7, 11, 13, 17, 19, 23, 25, 29, 31):
        for cyc in q_cycles(q):
            word = [v & 1 for v in cyc]
            n, u = len(word), sum(word)
            if u == 0 or (1 << n) <= 3 ** u or len({tuple(word[i:] + word[:i])
                                                     for i in range(n)}) < n:
                continue
            tested += 1
            if violates_old_bound(word):
                old_failures += 1
                if example is None:
                    example = (q, cyc)
            if not satisfies_corrected(word):
                corrected_failures += 1
    if corrected_failures != 0 or old_failures == 0:
        raise AssertionError(("q-control mismatch", old_failures, corrected_failures))
    print(f"E5 q-control: {tested} primitive positive 3x+q cycles (q<=31, start<=3000); "
          f"old bound fails {old_failures} (e.g. q={example[0]} {example[1]}); "
          f"corrected bound fails {corrected_failures}")
    return old_failures, corrected_failures


def check_negative_controls() -> None:
    """E6: malformed words rejected; repeated trivial word passes both. O(1)."""
    rejected = 0
    for word in ([0, 0, 0, 0], [1, 1], []):
        try:
            cycle_values(word)
        except ValueError:
            rejected += 1
    if rejected != 3:
        raise AssertionError(("malformed words accepted", rejected))
    trivial = [1, 0, 1, 0]
    if violates_old_bound(trivial) or not satisfies_corrected(trivial):
        raise AssertionError("repeated trivial word 1010 control failed")
    for rotated in ([1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]):
        if not violates_old_bound(rotated):
            raise AssertionError(("rotation of the witness is not a violation", rotated))
    print("E6 negative controls: 3 malformed words rejected; repeated trivial word "
          "1010 passes both bounds; all 4 rotations of 0001 violate the old bound")


def main() -> None:
    """Run E1-E6 in order and print the receipt. O(2^16)."""
    check_minimal_witness()
    data = check_small_census(N_MAX)
    report_census(data)
    report_integer_scope()
    check_q_controls()
    check_negative_controls()
    print("TOTAL PASS: the rational-cycle ratio clause M/m<=2*3^d is refuted "
          "(w=0001); the corrected bound holds on the census; integer cycles "
          "need the E49 small-Lambda condition; cycle obligation stays OPEN")


def self_test() -> None:
    """Small-grid controls without the full census; raise on any failure. O(2^8)."""
    check_minimal_witness()
    data = check_small_census(8)
    report_census(data)
    report_integer_scope()
    check_q_controls()
    check_negative_controls()
    print("SELF-TEST PASS: n<=8 census, witness, integer scope, q-control, negatives")


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        self_test()
    else:
        main()
