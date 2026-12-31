"""Independent oracle for RUST/near_christoffel_exhaustive.rs in k<=3 mode (stdlib, big ints).

Same word family, different code path: every word from the Christoffel word c by <=3 transpositions
of unequal adjacent letters at pairwise cyclic distance >= 2 (wrap pair included); B(w) is computed
as an exact integer sum_j 3^(u-1-j) 2^(i_j) over the positions i_j of the ones, then reduced mod D.
Prints `XOR n words fold` rows comparable with `near_christoffel_exhaustive NMAX NMAX 3`.
Usage: python3 -I near_christoffel_k3_oracle.py [NMAX=30]
"""
import sys
from itertools import combinations
from math import gcd

def B(w):
    u = sum(w); j = 0; s = 0
    for i, b in enumerate(w):
        if b:
            s += 3 ** (u - 1 - j) * 2 ** i; j += 1
    return s

def cyc(a, b, n):
    x = (a - b) % n
    return min(x, n - x)

def run(nmax):
    hits = 0
    for n in range(2, nmax + 1):
        xr = 0; cnt = 0
        for u in range((n + 1) // 2, n):
            if 3 ** u >= 2 ** n: break
            if gcd(u, n) != 1: continue
            d = 2 ** n - 3 ** u
            c = [((i + 1) * u) // n - (i * u) // n for i in range(n)]
            pos = [i for i in range(n) if c[i] != c[(i + 1) % n]]
            for k in range(4):
                for sub in combinations(pos, k):
                    if any(cyc(a, b, n) < 2 for a, b in combinations(sub, 2)): continue
                    w = c[:]
                    for i in sub: w[i], w[(i + 1) % n] = w[(i + 1) % n], w[i]
                    r = B(w) % d
                    cnt += 1; xr ^= r & ((1 << 64) - 1); hits += r == 0
        print(f"XOR n={n} words={cnt} fold={xr:016x}")
    print(f"n<={nmax} hits={hits}")

if __name__ == "__main__":
    run(int(sys.argv[1]) if len(sys.argv) > 1 else 30)
