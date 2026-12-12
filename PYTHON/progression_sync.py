"""Exact finite controls for progression synchronization, not a universal proof."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import gcd


def signature(n, h):
    odd = 0
    for _ in range(h):
        if n & 1:
            n = (3 * n + 1) // 2
            odd += 1
        else:
            n //= 2
    return n, odd


def first_entrance(n, r, limit=10000):
    for _ in range(limit):
        if n <= r:
            return n
        n = 3 * n + 1 if n & 1 else n // 2
    raise RuntimeError('First entrance not certified within finite budget')


def accelerated_entrance(n, r, limit=10000):
    # Independent accelerated replay: retain the first ordinary entry, not
    # necessarily the final odd Syracuse landing.
    while n > r and n % 2 == 0:
        n //= 2
    for _ in range(limit):
        if n <= r:
            return n
        z = 3 * n + 1
        a = (z & -z).bit_length() - 1
        p = z >> a
        if p <= r:
            return p << ((r // p).bit_length() - 1)
        n = p
    raise RuntimeError('Accelerated entrance not certified')


def tv(a, b):
    na, nb = sum(a.values()), sum(b.values())
    assert na and nb
    return sum((abs(Fraction(a[k], na) - Fraction(b[k], nb))
                for k in a.keys() | b.keys()), Fraction()) / 2


def run():
    X, length, h, r = 16384, 4096, 8, 31
    Q = 1 << h
    assert X > Q * r
    labels = {n: first_entrance(n, r) for n in range(X, X + length)}
    for n, w in labels.items():
        assert accelerated_entrance(n, r) == w
    signature_cached = lru_cache(None)(lambda n: signature(n, h))
    qs = (1, 3, 5, 7, 15, 33, 6, 12, 32)
    bad = {d: [signature_cached(n) != signature_cached(n + d)
               for n in range(1, Q + 1)] for d in range(max(qs))}
    groups = pairs = full_periods = labels_checked = 0
    max_tv = Fraction()
    for q in qs:
        g = gcd(q, Q)
        period = Q // g
        for b in range(q):
            start = X + ((b - X) % q)
            N = (X + length - start) // q
            anchors = range(start, start + N * q, q)
            block = range(start, start + N * q)
            total_fail = 0
            for d in range(q):
                pattern = bad[d]
                f = Fraction(sum(pattern), Q)
                # A complete AP period visits exactly the conditioned coset.
                pf = sum(pattern[(start + i * q - 1) % Q]
                         for i in range(period))
                assert Fraction(pf, period) <= min(1, g * f)
                if g == 1:
                    assert Fraction(pf, period) == f
                full_periods += 1
                observed = 0
                for n in anchors:
                    failed = signature_cached(n) != signature_cached(n + d)
                    assert failed == pattern[(n - 1) % Q]
                    if not failed:
                        assert labels[n] == labels[n + d]
                        labels_checked += 1
                    observed += failed
                    pairs += 1
                assert observed <= N * min(1, g * f) + period
                total_fail += observed
            dist = tv(Counter(labels[n] for n in anchors),
                      Counter(labels[n] for n in block))
            assert dist <= Fraction(total_fail, N * q)
            max_tv = max(max_tv, dist)
            groups += 1
    print(f'X={X} length={length} h={h} R={r}')
    print(f'Independent entrance replay: {len(labels)}; distinct labels={len(set(labels.values()))}')
    print(f'AP groups={groups}; complete-period controls={full_periods}; pair controls={pairs}')
    print(f'Actual equal-label controls={labels_checked}; max TV={max_tv} ({float(max_tv):.6f})')
    print('PASS: all exact finite checks; no asymptotic input verified.')


if __name__ == '__main__':
    run()
