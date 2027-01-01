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
