#!/usr/bin/env python3
"""Independent certificate checker for CPP/five_seven_direct_cover.cpp
(Claude, 2026-12-23). Standard library only, unbounded integers.

Reads the preorder tree (R root / S2 / S3 / O t / P e1,..,er t5 t7 / F),
rebuilds every class N = a + b k itself from the root and the splits, so the
leaves of each root partition the progression root + 15552 k exactly, and
replays every O and P certificate with affine arithmetic (b even before every
forward step). Prints per-run totals of finest-class mass; exits 1 on any
invalid certificate or malformed tree.
Usage: python3 -I five_seven_cert_check.py CERTFILE [P2 P3]
"""
import sys

H = 64 * 243


def fwd(a, b, t):
    for _ in range(t):
        if b % 2:
            return None
        a, b = ((3 * a + 1) // 2, 3 * b // 2) if a % 2 else (a // 2, b // 2)
    return a, b


def below(x, A, B):
    return x is not None and x[0] < A and x[1] <= B and x[0] > 0 and x[0] % 3 and x[1] % 3 == 0


def check_ord(a, b, t):
    return t > 0 and below(fwd(a, b, t), a, b)


def check_pair(a, b, word, t5, t7):
    qa, qb = a, b
    for e in word:
        if qb % 9 or (2 ** e * qa - 1) % 3:
            return False
        qa, qb = (2 ** e * qa - 1) // 3, 2 ** e * qb // 3
        if qa % 2 == 0 or qb % 2 or qa % 3 == 0 or qa <= 0:
            return False
    # q reaches N forward: replay the inverse word forwards
    x = (qa, qb)
    for e in reversed(word):
        x = fwd(x[0], x[1], e)
        if x is None:
            return False
    # after the full forward replay we must be back at N
    if x != (a, b):
        return False
    return below(fwd(5 * qa, 5 * qb, t5), a, b) and below(fwd(7 * qa, 7 * qb, t7), a, b)


def main():
    path = sys.argv[1]
    P2 = int(sys.argv[2]) if len(sys.argv) > 2 else 14
    P3 = int(sys.argv[3]) if len(sys.argv) > 3 else 12
    per = 2 ** (P2 - 6) * 3 ** (P3 - 5)
    toks = open(path).read().split("\n")
    pos = 0
    stats = {"O": 0, "P": 0, "F": 0, "bad": 0}

    def rec(a, b, mass):
        nonlocal pos
        line = toks[pos]; pos += 1
        if line == "S2" or line == "S3":
            r = 2 if line == "S2" else 3
            assert mass % r == 0, "split below finest modulus"
            return sum(rec(a + i * b, r * b, mass // r) for i in range(r))
        if line == "F":
            stats["F"] += 1
            return 0
        f = line.split()
        if f[0] == "O":
            ok = check_ord(a, b, int(f[1]))
        elif f[0] == "P":
            ok = check_pair(a, b, [int(e) for e in f[1].split(",")], int(f[2]), int(f[3]))
        else:
            raise ValueError("malformed tree: " + line)
        stats[f[0]] += 1
        if not ok:
            stats["bad"] += 1
            return 0
        return mass

    roots = covered = complete = 0
    while pos < len(toks) and toks[pos]:
        f = toks[pos].split(); pos += 1
        assert f[0] == "R"
        r = int(f[1])
        assert 1000 <= r < 1000 + H and r % 4 == 3 and r % 3
        c = rec(r, H, per)
        roots += 1; covered += c; complete += c == per
    print(f"ROOTS {roots} COMPLETE {complete} COVERED {covered} OF {per * roots} "
          f"ORD {stats['O']} PAIR {stats['P']} UNRESOLVED {stats['F']} INVALID {stats['bad']}")
    return 1 if stats["bad"] else 0


if __name__ == "__main__":
    sys.exit(main())
