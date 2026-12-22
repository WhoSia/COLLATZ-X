"""Discrepancy <2 words with large mismatch at EVERY shift (stdlib, exact).

Construction (RESEARCH/ALL_SHIFT_CYCLE_RIGIDITY.md, 2026-12-23 section): n, p with
gcd(p,n)=1, p=max{p: 3^p<2^n}; c = Christoffel word c_i=floor((i+1)p/n)-floor(ip/n),
orbit value v_i=ip mod n. Pick a cyclic Sidon set P (distinct ordered differences mod n,
cyclic gaps >=3) of k positions with v_i in [n-p+R, 2n-2p-R], R=4k, and swap each
adjacent 10 -> 01. Claims checked exactly:
  (a) u=p, 2^n>3^u, cyclic discrepancy <2, primitive;
  (b) for every shift h with r(h)=min(hp mod n, n-hp mod n)<R:
        s_w(h) = 2r + 4k - 2 ov(h),  ov(h)=|E cap (E-h)| <= 4 (h != +-1);
  (c) min_{0<h<n} s_w(h) >= 4k-8.
Negative controls: the Christoffel word itself (k=0) has a shift with s=2; a swap placed
next to an interval boundary breaks identity (b); a non-Sidon pair can raise ov above 4.
"""
import sys
from math import gcd

def word_int(w):
    x = 0
    for i, b in enumerate(w):
        x |= b << i
    return x

def all_s(w):
    n = len(w); x = word_int(w); mask = (1 << n) - 1
    return [bin(x ^ (((x >> h) | (x << (n - h))) & mask)).count('1') for h in range(n)]

def disc_lt2(w):
    n, u, f, v = len(w), sum(w), 0, []
    for i in range(n):
        v.append(n * f - i * u); f += w[i]
    return max(v) - min(v) < 2 * n

def sidon_ok(P, n):
    diffs = set()
    for a in P:
        for b in P:
            if a == b: continue
            d = (a - b) % n
            if d in diffs or min(d, n - d) < 3: return False
            diffs.add(d)
    return True

def build(n, k):
    p = 0
    while 3 ** (p + 1) < 2 ** n: p += 1
    if gcd(p, n) != 1: return None
    R = 4 * k
    if min(p, n - p) < R: return None
    c = [((i + 1) * p) // n - (i * p) // n for i in range(n)]
    cand = [i for i in range(n) if n - p + R <= (i * p) % n <= 2 * n - 2 * p - R]
    P = []
    for x in cand:
        if sidon_ok(P + [x], n):
            P.append(x)
            if len(P) == k: break
    if len(P) < k: return None
    w = c[:]
    for i in P:
        assert w[i] == 1 and w[(i + 1) % n] == 0
        w[i], w[(i + 1) % n] = 0, 1
    return p, c, w, P, R

checks = fails = 0
def chk(cond):
    global checks, fails
    checks += 1; fails += not cond

ns = [int(a) for a in sys.argv[1:]] or [1009, 1801, 2003, 2500, 3001, 4097, 5003]
for n in ns:
    best = None
    for k in range(3, 60):
        b = build(n, k)
        if b is None: break
        best = (k, b)
    if best is None:
        print(n, 'no construction'); continue
    k, (p, c, w, P, R) = best
    sw, sc = all_s(w), all_s(c)
    E = {i for i in P} | {(i + 1) % n for i in P}
    chk(sum(w) == p and 2 ** n > 3 ** p and disc_lt2(w))
    chk(min(sw[1:]) > 0)
    for h in range(1, n):
        r = min((h * p) % n, n - (h * p) % n)
        chk(sc[h] == 2 * min(r, n - r, p, n - p))
        if r < R:
            ov = sum(((e + h) % n) in E for e in E)
            chk(sw[h] == 2 * r + 4 * k - 2 * ov)
            if h not in (1, n - 1): chk(ov <= 4)
    chk(min(sw[1:]) >= 4 * k - 8)
    chk(min(sc[1:]) == 2)  # negative control: Christoffel word
    print(f'n={n} p={p} k={k} R={R} min_s(w)={min(sw[1:])} bound={4*k-8} '
          f'min_s(c)={min(sc[1:])} prime={all(n % d for d in range(2, int(n**.5)+1))}')
# negative control: swap at a boundary-adjacent 10 (v_i = n-p) breaks identity (b)
n = 1009; p = 0
while 3 ** (p + 1) < 2 ** n: p += 1
c = [((i + 1) * p) // n - (i * p) // n for i in range(n)]
i0 = next(i for i in range(n) if (i * p) % n == n - p)
j0 = (i0 + 1) % n
w = c[:]; w[i0], w[j0] = 0, 1
sw = all_s(w); h = pow(p, -1, n); E = {i0, j0}
ov = sum(((e + h) % n) in E for e in E)
bad = sw[h] != 2 * 1 + 4 - 2 * ov
print('NEG boundary swap breaks identity:', bad, 's(h*)=', sw[h])
chk(bad)
# negative control: non-Sidon set (repeated difference) is rejected
chk(not sidon_ok([0, 10, 20], 1009))
print(f'TOTAL {checks} FAIL {fails}')
