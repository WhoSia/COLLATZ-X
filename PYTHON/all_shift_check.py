"""ALL_SHIFT_CYCLE / rStation 218v3 Theorem 1: independent check (stdlib only, no repo code).
P1 exhaustive small words  P2 (I3) discrete Denjoy-Koksma  P3 (I5) spot check  P4 coarse chain  P5 strength vs 218v3"""
from fractions import Fraction as Fr
from math import gcd, log2, log, floor, ceil
from decimal import Decimal, getcontext
import random
AL = log2(3); EPS = 1e-9
def Hs(s): return sum(AL**i for i in range(s+1))
def cf(a, M):
    d = []; x, y = a, M
    while x: d.append(y//x); x, y = y % x, x
    return d
fail = {}; cnt = {}; slack = {}
def ck(k, ok, sl=None):
    cnt[k] = cnt.get(k, 0)+1
    if not ok: fail[k] = fail.get(k, 0)+1
    if sl is not None: slack[k] = min(slack.get(k, 1e99), sl)
def states(w):
    n = len(w); u = sum(w); D = 2**n-3**u; c = 0
    for j in range(n):                 # T^j x = (3^a x + c)/2^j
        if w[j]: c = 3*c+2**j
    x = Fr(c, D); out = []
    for b in w: out.append(x); x = (3*x+1)/2 if b else x/2
    assert x == out[0]; return out
def P1(nmax):
    words = 0
    for n in range(2, nmax+1):
        for v in range(1, 2**n-1):
            w = [(v >> i) & 1 for i in range(n)]
            rots = [((v >> r) | (v << (n-r))) & (2**n-1) for r in range(1, n)]
            if min(rots) <= v: continue          # primitive necklace representative
            u = sum(w); D = 2**n-3**u
            if D <= 0: continue
            words += 1; X = states(w); q = X[0].denominator
            ck('common q', all(x.denominator == q for x in X)); ck('distinct', len(set(X)) == n)
            Z = [int(x*q) for x in X]; C = u*2**n/(3*D); F = [0.0]
            for b in w[:-1]: F.append(F[-1]+b-u/n)
            H = max(F)-min(F); lx = max(X)
            ck('I1', log2(lx) < log2(C)+AL*H+EPS, log2(C)+AL*H-log2(lx))
            ck('I2', float(min(X)) < C)
            for R in range(1, n):               # I4, exact maximal runs
                for j in range(n):
                    N = 1
                    while all(w[(j+i) % n] == w[(j+N*R+i) % n] for i in range(R)): N += 1
                    Zi = log2(Z[j]+q)+AL*R; Zo = log2(Z[(j+N*R) % n]+q)+AL*R
                    ck('I4 length', N*R < Zi+EPS, Zi-N*R); ck('I4 growth', Zo < AL*Zi+EPS, AL*Zi-Zo)
            Y = log2(min(Z)+q); z = log2(q)
            for h in range(1, n):
                s = sum(w[j] != w[(j+h) % n] for j in range(n)); g = gcd(h, n); M = n//g
                ck('s even >=2', s >= 2 and s % 2 == 0)
                a = pow(h//g, -1, M); d = cf(a, M); K = sum(d); t = len(d); hs = Hs(s)
                e = (g//2)*((g+1)//2)/g
                ck('L3.3', H <= s*(K-1)+e+EPS, s*(K-1)+e-H)
                ck('(4) K', K < (AL*hs+1)*t+4*hs*Y/g, (AL*hs+1)*t+4*hs*Y/g-K)
                ck('t bound', t <= 2*log2(M)+1+EPS)
                for Q in range(1, M):
                    for p in {Q*a//M, Q*a//M+1}:
                        j = abs(Q*a-p*M)
                        if gcd(p, Q) == 1 and j: ck('(3)', n < hs*j*Y+(AL*hs+1)*j*g*Q)
                if M >= s+1:
                    ell = g*((M-1)//s)
                    f = [tuple(w[(g*i+m) % n] for m in range(ell)) for i in range(M)]
                    ck('L3.2', len(set(f)) < M)
                    A = 4*AL*s*hs/g
                    rhs = ell-log2(C)-AL*s*(AL*hs+1)*t+AL*s-AL*e-A*log2(C+1)
                    ck('(1)', (1+A)*z > rhs, (1+A)*z-rhs)
                    ck('2^ell<qX', 2**ell < max(Z))
                for dd in ([h] if n % h == 0 else []):  # template: best d-periodic word
                    dist = sum(min(k, M-k) for k in (sum(w[r::h]) for r in range(h)))
                    ck('template s<=2d', s <= 2*dist)
    print('P1 primitive necklaces', words, 'n<=', nmax)
def P2(Mmax):
    worst = 9
    for M in range(2, Mmax+1):
        for a in range(1, M):
            if gcd(a, M) > 1: continue
            K = sum(cf(a, M)); c = [0]*M
            for N in range(1, M):
                c[a*(N-1) % M] = 1; acc = lo = hi = 0   # M*(count - N x/M), integers
                for x in range(M-1):
                    acc += M*c[x]-N
                    if acc < lo: lo = acc
                    elif acc > hi: hi = acc
                ck('I3', hi-lo <= 2*(K-1)*M); worst = min(worst, 2*(K-1)-(hi-lo)/M)
    print('P2 M<=', Mmax, 'min slack', round(worst, 4))
def P3():
    getcontext().prec = 120
    L2, L3 = Decimal(2).ln(), Decimal(3).ln()
    def lr(n):   # log2 C - log2(600 n^14.3), worst u for this n
        u = int(Decimal(n)*L2/L3); lam = n*L2-u*L3
        C = Decimal(u)/(3*(1-(-lam).exp()))
        return float((C.ln()-Decimal(600).ln()-Decimal('14.3')*Decimal(n).ln())/L2) if u else -99
    w = -1e9
    for n in range(2, 5001): v = lr(n); ck('I5 n<=5000', v < 0); w = max(w, v)
    x = L3/L2; h0, h1, k0, k1 = 0, 1, 1, 0; big = 0
    for _ in range(80):
        a = int(x); h0, h1 = h1, a*h1+h0; k0, k1 = k1, a*k1+k0; x = 1/(x-a)
        for n in (h1, h0+h1):
            if n > 1 and n < 10**40: ck('I5 convergents', lr(n) < 0); big = max(big, n)
    print('P3 worst log2 ratio n<=5000', round(w, 2), 'largest convergent n ~1e%d' % (len(str(big))-1))
def P4():
    ck('H_s<3a^s', AL/(AL-1) < 3); ck('667*4<4096', 4*(25+42+600) < 4096)
    for n in list(range(2, 3000))+[2**k for k in range(12, 400)]:
        l = log2(n); ck('log2(C+1)<25log2n', log2(600)+14.3*l+1e-2 < 25*l)
        for s in range(2, 60, 2):
            hs = Hs(s); full = log2(600)+14.3*l+1e-2+AL*s*(AL*hs+1)*(2*l+1)+4*AL*s*hs*(log2(600)+14.3*l+1e-2)
            ck('RHS<667 s a^s log2n', full < 667*s*AL**s*l)
    for s in range(2, 60, 2):
        for M in range(s+1, 400):
            for g in (1, 2, 3, 5, 8, 33, 1000):
                F = (M-1)//s; ck('ell-ae>n/4s', g*F-AL*((g//2)*((g+1)//2)/g) > g*M/(4*s))
def Lb(l): return (l-3*log2(l)-14)/log2(AL)       # l = log2 n
def W(l, s):
    """218v3 Cor 3(b) envelope, my own code; log-scale input, returns W/n (float) sign"""
    n = 2.0**l; hs = Hs(s); lam = log2(600)+14.3*l; T = AL*s*(AL*hs+1)*(2*l+1); A = 4*AL*s*hs*lam; g1 = .35*n/s
    fA = lambda g: n/s-(1+AL/4)*g-lam-T+AL*s-A/g
    return min(fA(1), fA(g1), (1-AL/4)*n/(2*s)-lam-T+AL*s-A/g1)
def best(l):
    s = 0
    while W(l, s+2) > 0: s += 2
    return s+2
def P5():
    l = 14.
    while Lb(l) <= 0: l += .001
    print('P5 L(n)>0 from log2 n ~', round(l, 2)); 
    print('  log2 n | note L(n), least even s | 218v3 Cor3(b) envelope | log_a n')
    for x in (30, log2(2.17e11), 50, 71, 100, 163.5, 200, 400, 800):
        b = Lb(x); e = max(2, 2*ceil(b/2)); print('  %7.2f | %7.2f %4d | %4d | %7.1f' % (x, b, e, best(x), x/log2(AL)))
        ck('218 envelope >= note', best(x) >= e)
    l = 160.
    while Lb(l) <= 200: l += .01
    print('  L(n)>200 from log2 n ~', round(l, 2))
P1(14); P2(90); P3(); P4(); P5()
for k in cnt: print('%-24s checks %9d fail %d%s' % (k, cnt[k], fail.get(k, 0), '  min slack %.3f' % slack[k] if k in slack else ''))
print('TOTAL', sum(cnt.values()), 'FAIL', sum(fail.values()))
