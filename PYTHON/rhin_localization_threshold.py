"""Controls for the Rhin-conditional near-Christoffel exclusion (stdlib).

Premise (cited, not proved here): Rhin (1987), as applied by Simons & de Weger (2005, Lemma 12):
Lambda = n ln 2 - u ln 3 > exp(-13.3 (0.46057 + ln n)) whenever Lambda > 0.
Derived (RESEARCH/ROTATION_LOCALIZATION.md, Corollary B'): log2 D >= n - 13.3 log2 n - 10.28, and a
Christoffel conjugate with k disjoint adjacent transpositions is excluded once
(2k+1)(14.3 log2 n + 17.04) < n.
R1  consistency of the derived D bound with exact D = 2^n - 3^u at u = max{u: 3^u < 2^n}, n <= 4000
    (smaller u only increase D); a failure would refute the premise or the derivation.
R2  at u = p_max, the shift h = u^(-1) mod n has an agreement run >= n/(2k+1) - 2 on random
    k-transposition words (the arc step of the proof), n = 601, 1009, 2003.
R3  the stripped rotation difference at that single shift is < D for those words (direct exclusion).
R4  thresholds k_max(n) for n = 10^3, 10^6, 10^9, 10^11.
Negative control: a word with transpositions spread over every ~n/(2k+1) positions with k far above
k_max is not forced to have a long agreement run at h (R2 bound is then below 1).
"""
import random
from math import gcd, log, log2

def B(w):
    u = sum(w); s = 0; k = 0
    for t, b in enumerate(w):
        if b: s += 3 ** (u - 1 - k) * 2 ** t; k += 1
    return s
def rot(w, m): m %= len(w); return w[m:] + w[:m]
def strip(x):
    while x and x % 2 == 0: x //= 2
    while x and x % 3 == 0: x //= 3
    return x
def run_and_base(w, h):
    n = len(w); M = [i for i in range(n) if w[i] != w[(i + h) % n]]
    gaps = [((M[(j + 1) % len(M)] - M[j]) % n or n, j) for j in range(len(M))]
    g, j = max(gaps)
    return g - 1, M[(j + 1) % len(M)]
def kmax(n): return int((n / (14.3 * log2(n) + 17.04) - 1) // 2)

checks = fails = 0
def chk(c):
    global checks, fails
    checks += 1; fails += not c

worst = None
for n in range(3, 4001):
    u = max(q for q in range(n) if 3 ** q < 2 ** n); D = 2 ** n - 3 ** u
    lam = n * log(2) - u * log(3)
    chk(lam > 0)
    bound = n - 13.3 * log2(n) - 10.28
    slack = (D.bit_length() - 1) - bound  # log2 D >= bit_length-1
    chk(slack >= 0)
    if worst is None or slack < worst[0]: worst = (slack, n)
print(f'R1 log2 D >= n - 13.3 log2 n - 10.28 for n<=4000: min slack {worst[0]:.1f} bits at n={worst[1]}')

random.seed(7)
for n in (601, 1009, 2003):
    u = max(q for q in range(n) if 3 ** q < 2 ** n)
    if gcd(u, n) != 1: continue
    D = 2 ** n - 3 ** u; h = pow(u, -1, n); k = max(kmax(n), 1)
    c = [((i + 1) * u) // n - (i * u) // n for i in range(n)]
    pos = [i for i in range(n) if c[i] != c[(i + 1) % n]]
    for _ in range(5):
        while True:
            P = random.sample(pos, k)
            if all(min((a - b) % n, (b - a) % n) >= 2 for a in P for b in P if a != b): break
        w = c[:]
        for i in P: w[i], w[(i + 1) % n] = w[(i + 1) % n], w[i]
        g, m = run_and_base(w, h)
        chk(g >= n / (2 * k + 1) - 2)
        x = abs(strip(B(rot(w, m + h)) - B(rot(w, m))))
        chk(0 < x < D)
    print(f'R2/R3 n={n} k={k} (k_max={kmax(n)}): arc bound and single-shift exclusion on 5 random words')
for n in (10 ** 3, 10 ** 6, 10 ** 9, 10 ** 11):
    print(f'R4 n={n:.0e}: k_max={kmax(n)}')
n = 1009; k = 200
chk(n / (2 * k + 1) - 2 < 1)
print('NEG k=200 at n=1009: arc bound n/(2k+1)-2 < 1, no forced agreement run')
print(f'TOTAL {checks} FAIL {fails}')
