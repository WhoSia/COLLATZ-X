"""Low discrepancy does not force a small mismatch at a coprime shift (stdlib).

E1 exhaustive: all primitive binary necklaces n<=16 with 2^n>3^u; for each cyclic
   discrepancy class report the largest min_{gcd(h,n)=1} s(h).
E2 family w_k = 0011(01)^k, n=2k+4: discrepancy 1 and s(h)>=n-8 for every odd h.
E3 negative control: Christoffel words (discrepancy <1) have some coprime shift
   with s(h)=2.
E4 near-cycle slopes p/q in {5/8, 41/65, 306/485} (convergents below log_3 2): c^k with one adjacent swap has
   discrepancy <2, 2^n>3^u, s(h)>=2k-4 for every coprime h, but s(q)<=4.
"""
from math import gcd
def disc(w):
    n, u, f, v = len(w), sum(w), 0, []
    for i in range(n):
        v.append(n * f - i * u); f += w[i]
    return (max(v) - min(v)) / n
def s(w, h):
    n = len(w); return sum(w[i] != w[(i + h) % n] for i in range(n))
def mincop(w):
    n = len(w); return min(s(w, h) for h in range(1, n) if gcd(h, n) == 1)
fails = 0; checks = 0
table = {}
for n in range(2, 17):
    seen = set()
    for m in range(1 << n):
        w = [(m >> i) & 1 for i in range(n)]; u = sum(w)
        if u == 0 or 2 ** n <= 3 ** u: continue
        rots = [tuple(w[i:] + w[:i]) for i in range(n)]; c = min(rots)
        if c in seen: continue
        seen.add(c)
        if len(set(rots)) < n: continue
        d = disc(w); k = (d < 1, d <= 1.25)
        table[k] = max(table.get(k, 0), mincop(w))
print('E1 max min-coprime mismatch: D<1 ->', table.get((True, True)),
      '; 1<=D<=5/4 ->', table.get((False, True)), '; D>5/4 ->', table.get((False, False)))
checks += 1; fails += table.get((True, True)) != 2
for k in range(1, 201):
    w = [0, 0, 1, 1] + [0, 1] * k; n = len(w)
    checks += 2
    fails += disc(w) != 1
    fails += any(s(w, h) < n - 8 for h in range(1, n, 2))
print('E2 family k=1..200: discrepancy 1, s(h)>=n-8 at all odd h')
for q in range(3, 60):
    for p in range(1, q):
        if gcd(p, q) != 1: continue
        w = [((i + 1) * p) // q - (i * p) // q for i in range(q)]
        checks += 1; fails += not (disc(w) < 1 and mincop(w) == 2)
print('E3 Christoffel controls q<60 done')
for p, q in ((5, 8), (41, 65), (306, 485)):
    c = [((i + 1) * p) // q - (i * p) // q for i in range(q)]
    j = next(i for i in range(q - 1) if c[i] == 1 and c[i + 1] == 0)
    for k in ((3, 5, 8, 13) if q < 100 else (3, 5)):
        w = c * k; w[j], w[j + 1] = 0, 1; n = len(w)
        checks += 4
        fails += not disc(w) < 2
        fails += not 2 ** n > 3 ** sum(w)
        fails += any(s(w, h) < 2 * k - 4 for h in range(1, n) if gcd(h, n) == 1)
        fails += s(w, q) > 4
print('E4 near-cycle slope families done')
print(f'TOTAL {checks} FAIL {fails}')
