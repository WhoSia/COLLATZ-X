#!/usr/bin/env python3
"""Independent oracle for E108, written from the definitions (the Rust programs were not read).
T_e(n)=n/2 (even), (3n+e)/2 (odd); R_e(n)=1 iff the orbit reaches 1. A counterexample is an odd unit q
(odd, 3 does not divide q) with R(5q)=R(7q)=1, R(q)=0. Classes come from a step cap and known cycle
tables (no cycle detection). Usage: --self-test | E N [E N ...]  (E = -1 or 1).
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
    """The orbit up to its first repeated value (ends at 1 in the 1-basin)."""
    out, seen = [], set()
    while n not in seen and len(out) < CAP:
        seen.add(n)
        out.append(n)
        n = step(n, e)
    return out


def units(n_max):
    return [q for q in range(1, n_max + 1, 2) if q % 3]


def census(e, n_max):
    if n_max < 1:
        raise ValueError("N must be >= 1")
    cex, ctl, unres, r5, r7, r57 = [], [], 0, 0, 0, 0
    for q in units(n_max):
        lq, l5, l7 = label(q, e), label(5 * q, e), label(7 * q, e)
        unres += "U" in (lq, l5, l7)
        r5, r7, r57 = r5 + (l5 == 1), r7 + (l7 == 1), r57 + (l5 == 1 and l7 == 1)
        if l5 == 1 and l7 == 1 and lq not in (1, "U"):
            cex.append((q, lq))
        elif lq == 1:
            ctl.append(q)
    lst = [q for q, _ in cex]
    print(f"CENSUS e={e} N={n_max} units={len(units(n_max))} r1={len(ctl)} r5={r5} r7={r7} "
          f"r57={r57} cex={len(cex)} c5={sum(c == 5 for _, c in cex)} c17={sum(c == 17 for _, c in cex)} "
          f"unres={unres} sum={sum(lst)} first={lst[0] if lst else 0}")
    return lst, ctl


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
    assert census(-1, 100)[0] == [31] and census(1, 1000)[0] == []
    assert sign_dictionary(50, 20) and step(-3, -1) != step(3, 1)  # the sign flip is not the identity
    for bad in (0, -5):
        try:
            census(-1, bad)
            raise AssertionError("N<1 accepted")
        except ValueError:
            pass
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
