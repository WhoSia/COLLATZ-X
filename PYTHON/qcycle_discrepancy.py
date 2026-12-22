"""Model control: cyclic discrepancy of integer 3x+q cycles in the 3x+1-like regime (stdlib).

For odd q (3 not dividing q) up to Q, every positive cycle of T(x)=(3x+q)/2 (x odd), x/2 (x even)
meeting [1,X] is found; scaled copies (gcd of all elements with q >1) are skipped; only cycles
with minimum m >= R*q are kept, so the rational 3x+1 cycle m/q has large elements as actual
cycles would. Reported: n, u/n, cyclic discrepancy d (in units of ones), d/n, d/sqrt(n),
log2(M/m). This is a finite diagnostic of the model, not evidence about 3x+1 cycles.
Checks: every cycle satisfies q*B(w) = (2^n-3^u)*m exactly, and the walk bound
log2(M/m) <= d*log2(3) + u*log2(1+q/(3m)) (Corollary C, ROTATION_LOCALIZATION.md) holds.
"""
import sys
from math import gcd, log2
from functools import reduce
Q, X, R = 400, 100000, 5
def B(w):
    u = sum(w); s = 0; k = 0
    for t, b in enumerate(w):
        if b: s += 3 ** (u - 1 - k) * 2 ** t; k += 1
    return s
def disc(w):
    n, u, f, v = len(w), sum(w), 0, []
    for i in range(n): v.append(n * f - i * u); f += w[i]
    return (max(v) - min(v)) / n
checks = fails = 0
res = []
for q in range(1, Q + 1, 2):
    if q % 3 == 0: continue
    seen = set(); vis = bytearray(X + 1)
    for x0 in range(1, X + 1, 2):
        if vis[x0]: continue
        x = x0; path = []; ps = set()
        while x not in ps and len(path) < 20000:
            if x <= X and vis[x]: break
            path.append(x); ps.add(x); x = (3 * x + q) // 2 if x % 2 else x // 2
        for y in path:
            if y <= X: vis[y] = 1
        if x not in ps: continue
        cyc = path[path.index(x):]; m = min(cyc)
        if m in seen: continue
        seen.add(m)
        if reduce(gcd, cyc, q) > 1 or m < R * q: continue
        j = cyc.index(m); cyc = cyc[j:] + cyc[:j]
        w = [y % 2 for y in cyc]; n, u = len(w), sum(w); d = disc(w); M = max(cyc)
        checks += 1; fails += q * B(w) != (2 ** n - 3 ** u) * m
        checks += 1; fails += not log2(M / m) <= d * log2(3) + u * log2(1 + q / (3 * m)) + 1e-9
        res.append((q, n, u, d, log2(M / m), m))
res.sort(key=lambda r: -r[1])
print(f'primitive cycles with m >= {R}q, q <= {Q}, meeting [1,{X}]: {len(res)}')
for q, n, u, d, lr, m in res[:10]:
    print(f' q={q} n={n} u/n={u/n:.3f} d={d:.2f} d/n={d/n:.3f} d/sqrt(n)={d/n**.5:.2f} log2(M/m)={lr:.2f}')
print('max d/n over n>=40:', max((r[3] / r[1] for r in res if r[1] >= 40), default=None))
print(f'TOTAL {checks} FAIL {fails}')
