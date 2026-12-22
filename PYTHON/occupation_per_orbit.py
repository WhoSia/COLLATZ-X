"""Exact checks for RESEARCH/OCCUPATION_PER_ORBIT_REDUCTION.md (stdlib only).

S(x) = (3x+1)/2^a, a = v2(3x+1), on odd x.
C1  affine sandwich: u 3^k / 2^A_k <= x_k <= P_k u 3^k / 2^A_k,
    P_k = prod_{i<k} (1 + 1/(3 x_i)), with exact fractions.
C2  first-visit weight w = u 3^k / (2^A_k x_k) equals prod 3x_i/(3x_i+1).
C3  finite post-floor upper bound: for every source q and floor M,
    w_y(q) * O_R(y) <= max_{y<=M} J_y(R) and sum of landing weights <= H_X(1).
C4  2-adic transient witness: valuation words with Z_k ~ c sqrt(k) are realised
    for k steps by an odd residue class, and the realised integer follows the word;
    its occupation count below Z<=t grows superlinearly in t on the realised prefix.
NEG perturbing one valuation in a realised word is detected.
"""
from fractions import Fraction as F
from math import log, sqrt

def S(x):
    y = 3 * x + 1
    a = (y & -y).bit_length() - 1
    return y >> a, a

def orbit(u, cap=10**6):
    xs, As = [u], [0]
    while xs[-1] != 1 and len(xs) < cap:
        y, a = S(xs[-1]); xs.append(y); As.append(As[-1] + a)
    return xs, As

checks = {}
def ck(name, ok):
    c = checks.setdefault(name, [0, 0]); c[0] += 1; c[1] += (not ok)

# C1, C2
for u in range(1, 4096, 2):
    xs, As = orbit(u)
    P = F(1); W = F(1)
    for k, x in enumerate(xs):
        lo = F(u * 3**k, 2**As[k])
        ck('C1 sandwich', lo <= x <= P * lo)
        ck('C2 weight', W == F(u * 3**k, 2**As[k] * x))
        P *= 1 + F(1, 3 * x); W *= F(3 * x, 3 * x + 1)

# C3: finite version of Post_M(R) <= H_X(1) max_y O_R(y) <= H_X(1) max_y J_y(R)
def first_visits(y, R):
    xs, As = orbit(y); seen = {}; W = F(1)
    for x in xs:
        if x <= R and x not in seen: seen[x] = W
        W *= F(3 * x, 3 * x + 1)
    return seen
X = 2**13
for M in (7, 27, 101):
    for R in (101, 1001, 10001):
        OR = {}; J = {}
        post = F(0); land = F(0)
        for q in range(1, X, 2):
            xs, _ = orbit(q); W = F(1)
            for x in xs:
                if x <= M: break
                W *= F(3 * x, 3 * x + 1)
            y = x
            if y not in OR:
                fv = first_visits(y, R); OR[y] = sum(fv.values()); J[y] = len(fv)
            post += W * OR[y] / q; land += W / q
        H1 = sum(F(1, q) for q in range(1, X, 2))
        ck('C3 landing mass <= H(1)', land <= H1)
        ck('C3 post <= H(1) max J', post <= H1 * max(J.values()))

# C4: transient 2-adic words with Z_k = k log3 - A_k log2 tracking c sqrt(k)
L3, L2 = log(3), log(2)
def word(K, c):
    w, Z = [], 0.0
    for k in range(1, K + 1):
        a = 1 if Z + L3 - L2 <= c * sqrt(k) else 2
        w.append(a); Z += L3 - a * L2
    return w
def follows(u, w):
    x = u
    for a in w:
        x, b = S(x)
        if b != a: return False
    return True
def realise2(w):
    """Backward 2-adic inversion x_{i-1}=(2^a_i x_i - 1)/3 mod 2^(A+1), x_K=1."""
    N = sum(w) + 1; mod = 2 ** N; inv3 = pow(3, -1, mod); x = 1
    for a in reversed(w):
        x = ((x << a) - 1) * inv3 % mod
    return x
for K, c in ((40, 0.6), (80, 0.6), (120, 0.8)):
    w = word(K, c)
    u = realise2(w)
    ck('C4 realised word followed', follows(u, w))
    Z, zs = 0.0, []
    for a in w:
        Z += L3 - a * L2; zs.append(Z)
    t = max(zs) / 4
    occ_t = sum(z <= t for z in zs); occ_2t = sum(z <= 2 * t for z in zs)
    ck('C4 superlinear occupation (occ(2t) > 2.5 occ(t))', occ_2t > 2.5 * occ_t)
    print(f'C4 K={K} c={c} u bits={u.bit_length()} Zmax={max(zs):.2f} occ(t)={occ_t} occ(2t)={occ_2t}')
    lin = [1 if k % 3 else 2 for k in range(K)]          # linear drift control
    Z, zl = 0.0, []
    for a in lin:
        Z += L3 - a * L2; zl.append(Z)
    tl = max(zl) / 4
    o1 = sum(z <= tl for z in zl); o2 = sum(z <= 2 * tl for z in zl)
    ck('NEG linear-drift word not flagged superlinear', o2 <= 2.5 * o1 and follows(realise2(lin), lin))
    # NEG: flip one valuation, the same u must fail
    v = list(w); i = K // 2; v[i] = 3 - v[i]
    ck('NEG perturbed word rejected', not follows(u, v))

tot = sum(c[0] for c in checks.values()); bad = sum(c[1] for c in checks.values())
for k, (n, f) in checks.items():
    print(f'{k:45s} checks {n:7d} fail {f}')
print(f'TOTAL {tot} FAIL {bad}')
