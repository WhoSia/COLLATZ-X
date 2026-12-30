"""Variable-depth affine identity coverage for the repair statements n ~ (n+1)/2.

For odd n = r mod 2^d with r = 9 mod 16 (class A, h=1) or r = 15 mod 16 (h>=4),
report the share of residues r mod 2^d for which the shortcut orbits of n and
of (n+1)/2 contain the same exact affine form (a n + b)/2^k within d halvings.
Any step count up to d is allowed (variable clock). Finite census only: it
proves nothing about d -> infinity or about actual merging of other cylinders.
"""
import argparse


def U(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def forms(r, d, half):
    a, b, k = (1, 1, 1) if half else (1, 0, 0)
    out = set()
    while True:
        out.add((a, b, k))
        if k == d:
            return out
        if ((a * r + b) >> k) & 1:
            a, b = 3 * a, 3 * b + (1 << k)
        k += 1


def covered(r, d):
    return bool(forms(r, d, False) & forms(r, d, True))


def census(d, cls):
    """cls: '9' (r=9 mod 16), 'h4' (r=15 mod 32), 'h5' (31 mod 64), 'h6' (r=63 mod 64)."""
    start, step = {'9': (9, 16), 'h4': (15, 32), 'h5': (31, 64), 'h6': (63, 64)}[cls]
    n = g = 0
    for r in range(start, 1 << d, step):
        n += 1
        g += covered(r, d)
    return g, n


def self_test():
    # Counts recorded by PYTHON/modified_repair.py (EVIDENCE/modified_repair.txt).
    assert census(10, '9') == (1, 64) and census(16, '9') == (300, 4096)
    tot15 = sum(census(16, c)[0] for c in ('h4', 'h5', 'h6'))
    assert tot15 == 2 and sum(census(10, c)[0] for c in ('h4', 'h5', 'h6')) == 0
    # Every reported identity is a true equality of integers along the real orbits.
    d = 14
    checked = 0
    for r in range(1, 1 << d, 2):
        if r % 16 not in (9, 15) or not covered(r, d):
            continue
        for t in range(25):
            n = r + (t << d)
            xs, x = set(), n
            for _ in range(d + 1):
                xs.add(x); x = U(x)
            ys, y = set(), (n + 1) // 2
            for _ in range(d + 1):
                ys.add(y); y = U(y)
            assert xs & ys, (r, t)
            checked += 1
    assert checked > 0
    # Negative control: a wrong half-start (n+3)/2 must not reproduce the counts.
    def wrong(r, d):
        a, b, k = 1, 3, 1
        out = set()
        while True:
            out.add((a, b, k))
            if k == d: break
            if ((a * r + b) >> k) & 1: a, b = 3 * a, 3 * b + (1 << k)
            k += 1
        return out
    w = sum(bool(forms(r, 16, False) & wrong(r, 16)) for r in range(9, 1 << 16, 16))
    assert w != 300
    print('self-test PASS: counts match modified_repair; %d integer replays; negative control %d != 300' % (checked, w))


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--self-test', action='store_true')
    ap.add_argument('--cls', default='9')
    ap.add_argument('--dmin', type=int, default=10)
    ap.add_argument('--dmax', type=int, default=20)
    a = ap.parse_args()
    if a.self_test:
        self_test()
    else:
        for d in range(a.dmin, a.dmax + 1):
            g, n = census(d, a.cls)
            print('cls=%s d=%d covered=%d of %d share=%.5f' % (a.cls, d, g, n, g / n), flush=True)
