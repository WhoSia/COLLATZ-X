"""Finite checks for the offset-one reduction f_h(d) <= |d| f_h(1).

f_h(d) is the proportion of residues n mod 2^h for which n and n+d have not
balanced-merged (equal shortcut value and equal odd count) by shortcut time h.
Checks: (1) integer orbits against the pair kernel, exactly; (2) the union
bound for 1 <= |d| <= 64 and h <= 20 on the kernel; (3) a negative control
(a corrupted kernel row is detected by the integer count).
Finite controls only; the reduction itself is the transitivity argument in
RESEARCH/OFFSET_ONE_REDUCTION.md.
"""
from fractions import Fraction

from pair_absorption_check import kernel, survival


def T(n):
    return (3 * n + 1) // 2 if n & 1 else n // 2


def integer_fail_count(d, h, X):
    """# residues r mod 2^h with (X+r, X+r+d) not merged by time h; X = 0 mod 2^h."""
    bad = 0
    for r in range(2 ** h):
        x, y, p, q = X + r, X + r + d, 0, 0
        for _ in range(h):
            p += x & 1
            q += y & 1
            x, y = T(x), T(y)
        bad += not (x == y and p == q)
    return bad


def kernel_fail_count(d, h, kern=kernel):
    live = {(0, d): 1}
    for _ in range(h):
        nxt = {}
        for (s, x), n in live.items():
            for bit in (0, 1):
                s2, x2, _ = kern(s, x, bit)
                if (s2, x2) != (0, 0):
                    nxt[s2, x2] = nxt.get((s2, x2), 0) + n
        live = nxt
    return sum(live.values())


def bad_kernel(s, d, bit):
    if s and d % 2 and bit:
        return (s - 1, (d + 3 ** (s - 1)) // 2, False)
    return kernel(s, d, bit)


if __name__ == '__main__':
    X = 7 * 2 ** 40
    checks = 0
    for h in range(1, 13):
        for d in (1, 2, 3, 5, 8, 13, -1, -4, 27):
            a, b = integer_fail_count(d, h, X), kernel_fail_count(d, h)
            assert a == b, (d, h, a, b)
            assert a <= abs(d) * integer_fail_count(1, h, X)
            checks += 1
    print('integer vs kernel fail counts and union bound, h<=12:', checks, 'pairs, no mismatch')
    H = 20
    s1 = survival(1, H)
    worst = Fraction(0)
    for d in list(range(-64, 0)) + list(range(2, 65)):
        v = survival(d, H)
        for h in range(H):
            assert v[h] <= abs(d) * s1[h] + 1e-12, (d, h)
        worst = max(worst, Fraction(max(v[h] / (abs(d) * s1[h]) for h in range(H))).limit_denominator(10 ** 6))
    print('kernel union bound for 1<=|d|<=64, h<=20: max f_h(d)/(|d| f_h(1)) =', float(worst))
    caught = sum(integer_fail_count(d, h, X) != kernel_fail_count(d, h, bad_kernel)
                 for h in range(3, 9) for d in (1, 3, 5))
    assert caught > 0
    print('negative control (sign flip in the s>0 odd-odd row): mismatches', caught, 'of 18')
    print('f_h(1) for h=4,8,12,16,20:', ' '.join(f'{s1[h - 1]:.4f}' for h in (4, 8, 12, 16, 20)))
