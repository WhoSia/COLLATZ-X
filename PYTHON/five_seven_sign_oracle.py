#!/usr/bin/env python3
"""Independent oracle for E108 (written from the definitions; the Rust programs are not read).

T_e(n) = n/2 (even), (3n+e)/2 (odd). R_e(n)=1 iff the orbit reaches 1. A counterexample for e is an
odd unit q (odd, 3 does not divide q) with R(5q)=R(7q)=1 and R(q)=0. Classification by a plain
step cap and known cycle tables (no cycle detection), so it shares no decision logic with Rust.
Usage: five_seven_sign_oracle.py [--self-test] | [E N ...]   (E = -1 or 1; prints CENSUS and MERGE lines)
"""
import sys

CAP = 100000
CYC = {-1: {5: {5, 7, 10}, 17: {17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34}}, 1: {}}


def step(n, e):
    return n // 2 if n % 2 == 0 else (3 * n + e) // 2


def label(n, e):
    """1, a cycle id from CYC, or 'U' (unresolved)."""
    for _ in range(CAP):
        if n == 1:
            return 1
        for cid, s in CYC[e].items():
            if n in s:
                return cid
        n = step(n, e)
    return "U"


def orbit(n, e):
    out = [n]
    while n != 1 and len(out) < CAP:
        n = step(n, e)
        out.append(n)
    return out


def merge(q, e):
    a, b = orbit(5 * q, e), orbit(7 * q, e)
    pos = {}
    for j, v in enumerate(b):
        pos.setdefault(v, j)
    for i, v in enumerate(a):
        if v in pos:
            j = pos[v]
            oi = sum(x % 2 for x in a[:i])
            oj = sum(x % 2 for x in b[:j])
            return v, oi == oj
    return None, False


def units(n_max):
    return [q for q in range(1, n_max + 1, 2) if q % 3]


def census(e, n_max):
    if n_max < 1:
        raise ValueError("N must be >= 1")
    cex, ctl, unres = [], [], 0
    for q in units(n_max):
        lq, l5, l7 = label(q, e), label(5 * q, e), label(7 * q, e)
        unres += "U" in (lq, l5, l7)
        if l5 == 1 and l7 == 1 and lq not in (1, "U"):
            cex.append((q, lq))
        elif lq == 1:
            ctl.append(q)
    c5 = sum(1 for _, c in cex if c == 5)
    c17 = sum(1 for _, c in cex if c == 17)
    lst = [q for q, _ in cex]
    print(f"CENSUS e={e} N={n_max} units={len(units(n_max))} cex={len(cex)} c5={c5} c17={c17} "
          f"unres={unres} sum={sum(lst)} first={lst[0] if lst else 0}")
    for name, grp in (("cex", lst), ("ctl", ctl)):
        st = [(merge(q, e), q) for q in grp]
        print(f"MERGE e={e} N={n_max} group={name} n={len(st)} m_gt1={sum(1 for (m, _), _ in st if m not in (None, 1))} "
              f"balanced={sum(1 for (_, bal), _ in st if bal)} m_lt_q={sum(1 for (m, _), q in st if m is not None and m < q)}")
    return lst


def sign_dictionary(bound, iters):
    for n in range(-bound, bound + 1):
        x, y = -n, n
        for _ in range(iters):
            x, y = step(x, -1), step(y, 1)
            if x != -y:
                return False
    return True


def self_test():
    assert [label(n, -1) for n in (31, 155, 217)] == [17, 1, 1]
    assert label(5, -1) == 5 and label(27, -1) == 5 and label(1, 1) == 1
    assert census(-1, 100) == [31] and census(1, 1000) == []
    assert sign_dictionary(50, 20) and step(-3, -1) != step(3, 1)  # the sign flip is not the identity
    for bad in (0, -5):
        try:
            census(-1, bad)
        except ValueError:
            continue
        raise AssertionError("N<1 accepted")
    global CAP
    CAP = 3
    assert label(31, -1) == "U"          # short cap must report unresolved, never a class
    print("SELF-TEST PASS")


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--self-test"]:
        self_test()
    else:
        print("SIGN_DICTIONARY bound=10000 iters=200", sign_dictionary(10000, 200))
        for e, n in zip(args[::2], args[1::2]):
            census(int(e), int(n))
