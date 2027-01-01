#!/usr/bin/env python3
"""E116: finite semantic check of arXiv:2612.47247v1 (Dhiman, 18 Dec 2026).

Evaluates the first-order formulas OddCore, Pow2*, Val2*, Transient,
Candidate, Target, E and P3 of the structure R=(N;0,1,+,<=,R) over actual
Collatz orbits (R(x,y) = y occurs in the orbit of x), and checks the finite
claims: Lemma 5.2/5.3, Lemma 6.5 (OddCore on multiples of 3), Prop 6.7,
Lemma 6.8, Prop 6.11 (Val2* = V2), Lemma 7.1 (T^(2m)(2^m-1)=3^m-1),
Lemma 7.7/7.10 and Prop 7.9 / Theorem 7.12 (E and P3). Bounded ranges only;
no general proof is checked. Stdlib only.
"""
import sys
from functools import lru_cache


def T(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1


def odd(x):
    while x and x % 2 == 0:
        x //= 2
    return x


@lru_cache(maxsize=None)
def orbit(n):
    """(vals, pos, cycle_start) for the forward orbit of n (distinct until repeat)."""
    seen, vals, x = {}, [], n
    while x not in seen:
        seen[x] = len(vals)
        vals.append(x)
        x = T(x)
    return tuple(vals), seen, seen[x]


def is_even(x):
    return x % 2 == 0


def reach(i, j, c):
    """Does vals[i] reach vals[j] inside this orbit? (vals index i, j)."""
    return i <= j or (j >= c and i >= c)


def OddCore(x, y):
    if not (y % 2 == 1):
        return False
    vals, pos, c = orbit(x)
    if y not in pos:
        return False
    j = pos[y]
    for i, z in enumerate(vals):
        if z != y and z % 2 == 1 and reach(i, j, c):
            return False
    return True


def Pow2(p):
    return OddCore(3 * p, 3)


def Val2(x, p):
    if x == 0 and p == 1:
        return True
    if not Pow2(p):
        return False
    valsM, _, _ = orbit(3 * x)
    for M in valsM:
        if not OddCore(3 * x, M):
            continue
        vals2, _, _ = orbit(M + 3)
        for M2 in vals2:
            if OddCore(M + 3, M2) and OddCore(3 * x + 3 * p, M2):
                return True
    return False


def Transient(t):
    return t not in orbit(T(t))[1]


def in_cycle(n):
    return orbit(n)[1][n] >= orbit(n)[2]


def Candidate(u, t):
    return t % 2 == 0 and t in orbit(u)[1] and (2 * t) in orbit(u)[1]


def Target(u, t):
    vals, pos, c = orbit(u)
    if t not in pos or t % 2 != 0 or (2 * t) not in pos:
        return False
    jt = pos[t]
    for i, z in enumerate(vals):
        if z == t:
            continue
        if z % 2 == 0 and reach(i, jt, c) and (2 * z) in pos:
            return False
    return True


def Seed(u):
    return Pow2(u + 1)


def V2(x):
    if x == 0:
        return 1
    p = 1
    while x % (2 * p) == 0:
        p *= 2
    return p


def report():
    print('--- Lemma 6.5: OddCore(3m, y) iff y = odd(3m), m<=2000 ---')
    for m in range(1, 2001):
        x = 3 * m
        hits = [y for y in orbit(x)[0] if y % 2 == 1 and OddCore(x, y)]
        assert hits == [odd(x)], (x, hits)
    print('multiples of 3 checked=2000 PASS')
    print('--- Proposition 6.7: Pow2*(p) iff p is a power of two, p<=300 ---')
    for p in range(0, 301):
        assert Pow2(p) == (p > 0 and (p & (p - 1)) == 0), p
    print('p=0..300 PASS')
    print('--- Proposition 6.11: Val2*(x,p) iff p = V2(x), x<=300, p=2^j<=512 ---')
    for x in range(0, 301):
        for j in range(0, 10):
            p = 1 << j
            assert Val2(x, p) == (p == V2(x)), (x, p)
    print('x=0..300 p in powers of two <=512 PASS')
    print('--- Lemma 6.8 additive fingerprint, x<=2000, j<=13 ---')
    for x in range(1, 2001):
        m, k = x, 0
        while m % 2 == 0:
            m //= 2
            k += 1
        for j in range(0, 14):
            assert (odd(x + (1 << j)) == odd(m + 1)) == (j == k), (x, j)
    print('x=1..2000 PASS')
    print('--- Lemma 7.1 base-change identity, m<=300 ---')
    for m in range(1, 301):
        seq = [(3 ** i) * (2 ** (m - i)) - 1 for i in range(m + 1)]
        x = (1 << m) - 1
        assert x == seq[0]
        for i in range(m + 1):
            assert x == seq[i]
            if i < m:
                assert seq[i] % 2 == 1
                assert T(x) == 2 * seq[i + 1]
                x = T(T(x))
                assert x == seq[i + 1]
        assert x == 3 ** m - 1 and x % 2 == 0
    print('m=1..300, T^(2m)(2^m-1)=3^m-1 and positions PASS')
    print('--- Lemma 7.10 forced transience, even m<=40 ---')
    for m in range(2, 41, 2):
        z, b = (3 ** m - 1) // 2, (3 ** (m - 1) - 1) // 2
        assert T(2 * z) == z and b % 2 == 1 and T(b) == z
        assert not (in_cycle(3 ** m - 1) and in_cycle(3 ** (m - 1) - 1))
    print('arithmetic and transience PASS')
    print('--- Lemma 5.3: positive multiples of 3 up to 100000 end in 1-4-2 ---')
    for n in range(3, 100001, 3):
        vals, _, c = orbit(n)
        assert set(vals[c:]) == {1, 4, 2} and n not in {1, 2, 4}
    print('multiples of 3 <=100000 PASS')


def definability_checks():
    print('--- Lemma 5.2: odd predecessors never multiple of 3 ---')
    assert T(0) == 0
    for m in range(1, 100001, 2):
        assert T(m) % 3 == 1
        assert T(m) != 0
    print('T(0)=0 (even branch); T(m)=1 (mod 3) for odd m<=99999; 0 has no odd predecessor PASS')
    print('--- Lemma 7.7 / Prop 7.9: seeds u=2^m-1, m=0..16 ---')
    Eset = set()
    for m in range(0, 17):
        u = (1 << m) - 1
        assert Seed(u), m
        vals, pos, _ = orbit(u)
        ts = [t for t in vals if t % 2 == 0 and Transient(t) and Target(u, t)]
        if m >= 2:
            assert ts == [3 ** m - 1], (m, ts[:5])
            tstar = 3 ** m - 1
            assert Candidate(u, tstar)
            earlier = [t for t in vals[:pos[tstar]] if t % 2 == 0 and Candidate(u, t)]
            assert earlier == [], (m, earlier[:5])
            Eset.add(tstar + 1)
        else:
            assert ts == [], m
    assert Eset == {3 ** m for m in range(2, 17)}
    print('Target unique transient t*=3^m-1, no earlier candidate, Eset={3^m: 2<=m<=16} PASS')
    print('--- Theorem 7.12: P3(y) iff y=3^n, y<=3^6=729 ---')
    def P3(y):
        if y == 1 or y in Eset:
            return True
        return any(w == 3 * y or y == 3 * w for w in Eset)
    N = 3 ** 6
    got = [y for y in range(1, N + 1) if P3(y)]
    exp = [3 ** n for n in range(0, 10) if 3 ** n <= N]
    assert got == exp, (got, exp)
    print(f'y<=729 powers of three: {got} PASS')


def self_test():
    assert OddCore(12, 3) and not OddCore(12, 1)
    assert Pow2(4) and Pow2(1) and not Pow2(3) and not Pow2(0)
    assert Val2(12, 4) and not Val2(12, 2) and Val2(0, 1) and not Val2(0, 4)
    assert V2(12) == 4 and odd(12) == 3 and T(3) == 10 and T(10) == 5
    assert Candidate(3, 8) and Target(3, 8) and Transient(8)
    assert Seed(3) and not Candidate(1, 4)
    print('self-test PASS: E116 Dhiman formula semantics core')


if __name__ == '__main__':
    if sys.argv[1:2] == ['--self-test']:
        self_test()
    elif sys.argv[1:2] == ['--report']:
        report()
        definability_checks()
    else:
        report()
        definability_checks()
