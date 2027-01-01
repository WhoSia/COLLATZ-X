#!/usr/bin/env python3
"""Finite E111 probes. Bounds are part of the candidate statements."""
from collections import Counter

LIMIT = 10000
WINDOW = 32
CAP = 10000

def step(x, sign):
    return x // 2 if x % 2 == 0 else (3*x + sign) // 2

def prefix(x, sign, steps):
    out = [x]
    for _ in range(steps):
        x = step(x, sign)
        out.append(x)
    return out

def reaches_one_or_cycle(x, sign):
    seen = set()
    for _ in range(CAP):
        if x == 1:
            return True
        if x in seen:
            return False
        seen.add(x)
        x = step(x, sign)
    return None

def check(q, sign):
    arms = [reaches_one_or_cycle(k*q, sign) for k in (5, 7)]
    if None in arms:
        return None
    if not all(arms):
        return ()
    paths = [prefix(k*q, sign, WINDOW) for k in (1, 5, 7)]
    # A: common residue mod 8 at the same clock t <= WINDOW.
    a = any(x % 8 == y % 8 == z % 8 for x, y, z in zip(*paths))
    # B: some exact common point reached on all three by WINDOW.
    b = bool(set(paths[0]) & set(paths[1]) & set(paths[2]))
    return (a, b)

def main():
    for sign in (1, -1):
        count = Counter()
        first = [None, None]
        for q in range(1, LIMIT + 1, 2):
            if q % 3 == 0:
                continue
            row = check(q, sign)
            if row is None:
                count["unresolved"] += 1
            elif row == ():
                count["excluded"] += 1
            else:
                count["eligible"] += 1
                for i, passed in enumerate(row):
                    if not passed:
                        count["fail"+str(i)] += 1
                        if first[i] is None:
                            first[i] = q
        print("sign", sign, "counts", dict(count), "first failures", first)
        assert count["unresolved"] == 0

if __name__ == "__main__":
    main()
