"""Rotation-difference localization for cycle parity words (stdlib, exact).

Lemma (RESEARCH/ROTATION_LOCALIZATION.md). If D=2^n-3^u divides B(w) for a primitive
word w (positive integer cycle), then for every 0<h<n:
    D <= |strip(B(rot_{m+h} w) - B(rot_m w))| <= 27*sigma_h*2^sigma_h,
where sigma_h is the shortest cyclic arc containing all i with w_i != w_{i+h}, the base m
puts the cut outside that arc, and the cyclic discrepancy of w is <3.
E1  lemma bound and nonvanishing on all Christoffel words with k<=2 disjoint adjacent
    transpositions (either direction), all u with gcd(u,n)=1, 2^n>3^u, n<=26, all h;
    plus the rotation congruence 2^h B(rot_h w) = 3^kappa B(w) mod D.
E2  explicit thresholds N_k (k=1,2) beyond which 27*sigma*2^sigma < (1.8096)^n <= 2^n e^(-n/10)
    with sigma <= 2kn/(2k+1)+3, and monotonicity of the margin; k=3 fails the crude test.
E3  for n<N_2, u=max{u:3^u<2^n}: (2^n-3^u)*2^70 > 2*u*3^u, so no positive cycle with
    minimum >= 2^71 (cited E49 premise) exists there.
E4  diagnostics (not proofs): one-defect words n<=60 are all excluded via best h; random
    3-defect words at n=301; the Sidon all-shift barrier word n=1009 has min_h sigma_h near n.
"""
import random, sys
from math import gcd, log2
from itertools import combinations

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
def chris(n, p): return [((i + 1) * p) // n - (i * p) // n for i in range(n)]
def disc(w):
    n, u, f, v = len(w), sum(w), 0, []
    for i in range(n):
        v.append(n * f - i * u); f += w[i]
    return (max(v) - min(v)) / n
def arc(w, h):
    n = len(w); M = [i for i in range(n) if w[i] != w[(i + h) % n]]
    if not M: return None, None
    gaps = [((M[(j + 1) % len(M)] - M[j]) % n or n, j) for j in range(len(M))]
    g, j = max(gaps)
    return n - g + 1, M[(j + 1) % len(M)]  # sigma, start of covering arc
def delta(w, h):
    sig, m = arc(w, h)
    return sig, abs(strip(B(rot(w, m + h)) - B(rot(w, m))))
def defect_words(n, u, k):
    c = chris(n, u); out = []
    pos = [i for i in range(n) if c[i] != c[(i + 1) % n]]
    for P in combinations(pos, k):
        if any(min((a - b) % n, (b - a) % n) < 2 for a, b in combinations(P, 2)): continue
        w = c[:]
        for i in P: w[i], w[(i + 1) % n] = w[(i + 1) % n], w[i]
        out.append(w)
    return out

checks = fails = 0
def chk(c):
    global checks, fails
    checks += 1; fails += not c

# E1
e1 = 0
for n in range(3, 27):
    for u in range(1, n):
        if gcd(u, n) != 1 or 3 ** u >= 2 ** n: continue
        D = 2 ** n - 3 ** u
        for k in (0, 1, 2):
            for w in defect_words(n, u, k):
                if len({tuple(rot(w, m)) for m in range(n)}) < n: continue
                chk(disc(w) < 3)
                bw = B(w); kap = 0
                for h in range(1, n):
                    kap += w[h - 1]
                    chk((2 ** h * B(rot(w, h)) - 3 ** kap * bw) % D == 0)
                    sig, x = delta(w, h)
                    chk(x != 0 and x <= 27 * sig * 2 ** sig)
                    e1 += 1
print('E1 lemma instances', e1)

# E2
def margin(n, k):  # exact: 27*s*2^s*10000^n < 18096^n with s=floor(2kn/(2k+1))+3
    s = (2 * k * n) // (2 * k + 1) + 3
    return 27 * s * 2 ** s * 10000 ** n < 18096 ** n
chk(abs(2 * 2.718281828459045 ** -0.1 - 1.8096) < 1e-3 and 18096 / 10000 < 2 * 2.718281828459045 ** -0.1)
N = {}
for k in (1, 2):
    last_bad = max(n for n in range(28, 3000) if not margin(n, k))
    N[k] = last_bad + 1
    chk(all(margin(n, k) for n in range(N[k], 3000)))
    # tail: per-step growth log2(1.8096)-2k/(2k+1) > 0 dominates the log factor
    chk(log2(1.8096) - 2 * k / (2 * k + 1) > (2 * k / (2 * k + 1)) / ((2 * k * 3000 / (2 * k + 1)) * 0.69))
print('E2 thresholds N_1 =', N[1], 'N_2 =', N[2], '; k=3 crude test passes anywhere <3000:',
      any(margin(n, 3) for n in range(28, 3000)))
chk(not any(margin(n, 3) for n in range(28, 3000)))

# E3
for n in range(2, N[2]):
    u = max(q for q in range(n) if 3 ** q < 2 ** n)
    chk((2 ** n - 3 ** u) * 2 ** 70 > 2 * u * 3 ** u)
print('E3 no cycle with minimum >= 2^71 and n <', N[2])

# E4 diagnostics
ex = tot = 0
for n in range(5, 61):
    u = max(q for q in range(n) if 3 ** q < 2 ** n)
    if gcd(u, n) != 1: continue
    D = 2 ** n - 3 ** u
    for w in defect_words(n, u, 1):
        tot += 1; ex += min(delta(w, h)[1] for h in range(1, n)) < D
print(f'E4a one-defect words n<=60 excluded by best h: {ex}/{tot}')
chk(ex == tot)
random.seed(1); n = 301; u = max(q for q in range(n) if 3 ** q < 2 ** n); D = 2 ** n - 3 ** u
c = chris(n, u); pos = [i for i in range(n) if c[i] == 1 and c[(i + 1) % n] == 0]
ex3 = 0; T3 = 40
for _ in range(T3):
    while True:
        P = random.sample(pos, 3)
        if all(min((a - b) % n, (b - a) % n) >= 2 for a, b in combinations(P, 2)): break
    w = c[:]
    for i in P: w[i], w[(i + 1) % n] = 0, 1
    ex3 += min(delta(w, h)[1] for h in range(1, n)) < D
print(f'E4b random 3-defect words n=301 excluded by best h: {ex3}/{T3}')
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from low_discrepancy_all_shift import build
p_, c_, w_, P_, R_ = build(1009, 15); D_ = 2 ** 1009 - 3 ** p_
sigs = sorted((arc(w_, h)[0], h) for h in range(1, 1009))
best = min(delta(w_, h)[1] for _, h in sigs[:5])
print('E4c all-shift barrier word n=1009 k=15: min_h sigma_h =', sigs[0][0],
      '; best log2(|X|/D) =', best.bit_length() - D_.bit_length(), '(excluded by the lemma)')
chk(best < D_)

# E5 positive controls: real integer cycles of 3x+q (q odd, 3 not dividing q) and negative
# 3x+1 cycles; here D/gcd(D,q) must divide every stripped rotation difference.
def cycles(q, X=3000, L=400):
    out = set()
    for x0 in range(-X, X + 1):
        x, seen = x0, {}
        for t in range(L):
            if x in seen:
                cyc = []; y = x
                while True:
                    cyc.append(y); y = (3 * y + q) // 2 if y % 2 else y // 2
                    if y == x: break
                i0 = cyc.index(min(cyc)); out.add(tuple(cyc[i0:] + cyc[:i0]))
                break
            seen[x] = t; x = (3 * x + q) // 2 if x % 2 else x // 2
    return out
pc = 0
for q in (1, 5, 7, 11, 13, 17, 19, 23, 25, 29, 31):
    for cyc in cycles(q):
        w = [y % 2 for y in cyc]; n = len(w); u = sum(w)
        if u == 0 or len({tuple(rot(w, m)) for m in range(n)}) < n: continue
        D = abs(2 ** n - 3 ** u); Dq = D // gcd(D, q)
        chk(q * B(w) == (2 ** n - 3 ** u) * cyc[0])
        for h in range(1, n):
            chk(delta(w, h)[1] % Dq == 0); pc += 1
print('E5 positive controls: rotation differences of real 3x+q cycles divisible:', pc)
# E78 rational control (1,1,3,2) = parity word 1 1 100 10
w = [1, 1, 1, 0, 0, 1, 0]; D = 2 ** 7 - 3 ** 4
xs = sorted({delta(w, h)[1] for h in range(1, 7)})
print('E78 word 1110010: D =', D, 'B mod D =', B(w) % D, '; stripped rotation differences', xs)
chk(min(xs) < D and B(w) % D != 0)
print(f'TOTAL {checks} FAIL {fails}')
