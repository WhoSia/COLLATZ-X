"""Unit-shift mismatch equals twice the number of 1-runs (stdlib, exact).

U1 all binary cyclic words n<=16: s(1) = 2 * #(cyclic maximal runs of 1s).
U2 integer cycles of the shortcut map T(x)=(3x+1)/2 (odd), x/2 (even) on the
   negative integers -1, -5, -17: words, u, n, runs m, min coprime s(h).
   They are genuine integer cycles with 3^u>2^n; reported as context only.
NEG a word with runs miscounted (linear, not cyclic) is caught.
"""
from math import gcd
def s(w, h):
    n = len(w); return sum(w[i] != w[(i + h) % n] for i in range(n))
def runs(w):
    n = len(w)
    if all(w) or not any(w): return 0
    return sum(1 for i in range(n) if w[i] == 1 and w[i - 1] == 0)
checks = fails = 0
for n in range(1, 17):
    for m in range(1 << n):
        w = [(m >> i) & 1 for i in range(n)]
        checks += 1; fails += s(w, 1) != 2 * runs(w)
def T(x): return (3 * x + 1) // 2 if x % 2 else x // 2
for x0 in (-1, -5, -17):
    w, x = [], x0
    while True:
        w.append(x % 2); x = T(x)
        if x == x0: break
    n, u = len(w), sum(w)
    mc = min((s(w, h) for h in range(1, n) if gcd(h, n) == 1), default=None)
    checks += 1; fails += s(w, 1) != 2 * runs(w)
    print(f'U2 cycle {x0}: n={n} u={u} 3^u>2^n={3**u > 2**n} m={runs(w)} min coprime s={mc} word={"".join(map(str, w))}')
w = [1, 0, 0, 1]   # cyclic runs 1, linear count 2
checks += 1; fails += sum(1 for i in range(1, 4) if w[i] == 1 and w[i-1] == 0) + (w[0] == 1) == runs(w)
print(f'TOTAL {checks} FAIL {fails}')
