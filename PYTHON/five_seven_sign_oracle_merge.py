#!/usr/bin/env python3
"""E108 merge statistics from the definitions (companion of five_seven_sign_oracle.py).
For q in a group: orbits of 5q and 7q (to 1); m = first element of the 5q orbit that lies in the 7q
orbit; balanced = equal odd counts before the merge; m_np2 = m is not a power of two. cex = the
counterexamples, ctl = odd units with R(q)=1. Usage: five_seven_sign_oracle_merge.py E N [E N ...]
"""
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from five_seven_sign_oracle import census, orbit


def merge(q, e):
    a, b = orbit(5 * q, e), orbit(7 * q, e)
    pos = {}
    for j, v in enumerate(b):
        pos.setdefault(v, j)
    for i, v in enumerate(a):
        if v in pos:
            return v, sum(x % 2 for x in a[:i]) == sum(x % 2 for x in b[:pos[v]])
    return None, False


def first_pow2(n, e):
    return next(v for v in orbit(n, e) if v & (v - 1) == 0)


def fmt(c):
    return ",".join(f"{k}:{c[k]}" for k in sorted(c))


def report(e, n_max):
    cex, ctl = census(e, n_max)
    for name, grp in (("cex", cex), ("ctl", ctl)):
        st = [(merge(q, e), q) for q in grp]
        print(f"MERGE e={e} N={n_max} group={name} n={len(st)} m_gt1={sum(m not in (None, 1) for (m, _), _ in st)} "
              f"m_np2={sum(m is not None and m & (m - 1) != 0 for (m, _), _ in st)} "
              f"balanced={sum(b for (_, b), _ in st)} m_lt_q={sum(m is not None and m < q for (m, _), q in st)}")
        if name == "cex" and grp:
            print(f"GATES e={e} N={n_max} 5q={fmt(Counter(first_pow2(5 * q, e) for q in grp))} "
                  f"7q={fmt(Counter(first_pow2(7 * q, e) for q in grp))}")
            top = sorted(Counter(m for (m, _), _ in st).items(), key=lambda kv: (-kv[1], kv[0]))[:5]
            print(f"TOPMERGE e={e} N={n_max} " + ",".join(f"{m}:{c}" for m, c in top))


if __name__ == "__main__":
    for e, n in zip(sys.argv[1::2], sys.argv[2::2]):
        report(int(e), int(n))
