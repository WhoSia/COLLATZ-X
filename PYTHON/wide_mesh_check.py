#!/usr/bin/env python3
"""Independent check of WIDE_MESH (COLLATZ-X, LITERATURE_UPDATE_2026-12-16.md,
"Conditional consumer of 374") and finite sanity checks of the reported
rStation 374v1 Theorem 1 tail.  Standard library only.  Written from the
statements, without reading repository code.

Shortcut map T(x)=x/2 (even), (3x+1)/2 (odd).  For a block of D starts
A+i (0<=i<D), N_t = #{(q_t(A+i), T^t(A+i))}; failure at h means N_h>1.

W1  exact Haar P(T_D>t): DFS over the low bits of A.  Each class is the
    affine function 3^z U + c of the unused Haar bits U.
W2  WIDE_MESH step: anchors n0+jD (odd D) on integers; over each complete
    period of 2^h anchors the number of failing blocks equals exactly
    2^h * P_Haar(D,h).  Checked by direct integer iteration.
W3  negative control: even stride D (anchors in one parity class) is biased.
W1b Monte Carlo (fixed seed) of P(T_D>t) for t up to 6400, random anchors
    of 20000 bits (residues mod 2^t uniform), to calibrate the constant.
W4  synchronized integer blocks share the ordinary-map value at ordinary
    time h+q_h.
"""
import math, sys
from fractions import Fraction

def haar_fail(D, tmax):
    """Return list F[t] = P(N_t>1) as Fraction, t=0..tmax."""
    cnt = [0]*(tmax+1)   # cnt[t] = number of residues mod 2^t failing at t
    # iterative DFS: state = frozenset of (z,c)
    stack = [(0, tuple((0, i) for i in range(D)))]
    while stack:
        t, cl = stack.pop()
        if len(cl) == 1:
            continue
        # unsynchronised at time t: contributes 2^(tmax-t) residues at each later depth? no:
        cnt[t] += 1
        if t == tmax:
            continue
        for b in (0, 1):
            nxt = set()
            for z, c in cl:
                v = (3**z)*b + c
                if v % 2 == 0:
                    nxt.add((z, v//2))
                else:
                    nxt.add((z+1, (3*v+1)//2))
            stack.append((t+1, tuple(sorted(nxt))))
    return [Fraction(cnt[t], 2**t) for t in range(tmax+1)]

def T(x):
    return x//2 if x % 2 == 0 else (3*x+1)//2

def block_state(n, D, h):
    pairs = set()
    for i in range(D):
        x, q = n+i, 0
        for _ in range(h):
            if x & 1:
                q += 1
            x = T(x)
        pairs.add((q, x))
    return pairs

def ordinary_at(n, steps):
    x = n
    for _ in range(steps):
        x = x//2 if x % 2 == 0 else 3*x+1
    return x

def main():
    out = []
    fails = 0; checks = 0
    # ---- W1
    print("W1 exact Haar tail P(T_D>t); ratio = P*sqrt(t+1)/k, k=floor(log2 D)")
    TM = 20
    table = {}
    for D in (2, 3, 4, 5, 7, 8, 9, 15, 16, 31, 32):
        F = haar_fail(D, TM)
        table[D] = F
        k = int(math.floor(math.log2(D)))
        rs = [float(F[t])*math.sqrt(t+1)/k for t in range(TM+1)]
        # monotone non-increasing check (synchronisation persists)
        mono = all(F[t+1] <= F[t] for t in range(TM))
        checks += 1; fails += (not mono)
        print(f"  D={D:2d} k={k} P(t=4,8,12,16,20)=" +
              ",".join(f"{float(F[t]):.4f}" for t in (4, 8, 12, 16, 20)) +
              f"  ratio t=20: {rs[20]:.3f}  max ratio t>=4: {max(rs[4:]):.3f}  monotone={mono}")
    # ---- W1b
    import random
    random.seed(3741)
    print("W1b Monte Carlo P(T_D>t) and P*sqrt(t+1) (seed 3741)")
    for D, S, ts in ((2, 3000, (100, 400, 1600, 6400)), (3, 2000, (100, 400, 1600)), (8, 1000, (100, 400, 1600))):
        cnt = {t: 0 for t in ts}
        for _ in range(S):
            A = random.getrandbits(20000)
            xs = [A+i for i in range(D)]; qs = [0]*D
            for t in range(1, max(ts)+1):
                for i in range(D):
                    x = xs[i]
                    if x & 1:
                        xs[i] = (3*x+1) >> 1; qs[i] += 1
                    else:
                        xs[i] = x >> 1
                if t in cnt:
                    if len(set(zip(qs, xs))) > 1:
                        cnt[t] += 1
                    else:
                        break
        print(f"  D={D} S={S}: " + "  ".join(
            f"t={t}: P={cnt[t]/S:.3f} P*sqrt(t+1)={cnt[t]/S*math.sqrt(t+1):.2f}" for t in ts))
    # ---- W2
    print("W2 integer odd-stride blocks vs Haar, exact over complete periods")
    n0 = 10**12 + 12345
    for D, h in ((3, 10), (5, 12), (7, 12), (9, 11), (15, 10)):
        P = table[D][h] if (D in table and h <= TM) else haar_fail(D, h)[h]
        per = 2**h
        for p in range(2):        # two complete periods, different offsets
            start = n0 + p*per*D
            bad = sum(1 for j in range(per) if len(block_state(start + j*D, D, h)) > 1)
            exp = P*per
            ok = (exp.denominator == 1 and bad == exp)
            checks += 1; fails += (not ok)
            print(f"  D={D:2d} h={h:2d} period {p}: failing blocks {bad} / {per}, Haar*2^h = {exp}  {'OK' if ok else 'FAIL'}")
    # ---- W3
    print("W3 negative control: even stride (anchors share parity)")
    for D, h in ((4, 10), (6, 10)):
        PH = haar_fail(D, h)[h]
        per = 2**h
        start = n0 if n0 % 2 == 0 else n0+1
        bad = sum(1 for j in range(per) if len(block_state(start + j*D, D, h)) > 1)
        print(f"  D={D} h={h}: even anchors failing {bad}/{per} = {bad/per:.4f}; Haar {float(PH):.4f}; "
              f"biased={'yes' if Fraction(bad, per) != PH else 'no'}")
        checks += 1  # informational: a bias is expected, not required
    # ---- W4
    print("W4 synchronised blocks share ordinary value at ordinary time h+q")
    w4 = 0; w4f = 0
    for D, h in ((5, 12), (9, 11)):
        for j in range(600):
            n = n0 + j*D
            st = block_state(n, D, h)
            if len(st) == 1:
                (q, val), = st
                for i in range(D):
                    w4 += 1
                    if ordinary_at(n+i, h+q) != val:
                        w4f += 1
    checks += w4; fails += w4f
    print(f"  {w4} member checks, {w4f} failures")
    # ---- W5 regime bookkeeping
    print("W5 error terms of WIDE_MESH at sample sizes (lambda=0.4, delta=1)")
    for lg in (64, 256, 1024, 4096):
        h = math.floor(0.4*lg)
        for logD in (math.sqrt(lg)/8, math.sqrt(lg)):
            k = math.floor(logD/math.log(2))
            print(f"  log2X={lg:5d} h={h:5d} log D={logD:7.2f}: k/sqrt(h+1)={k/math.sqrt(h+1):.3f}")
    print(f"TOTAL checks {checks} FAIL {fails}")
    return 0 if fails == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
