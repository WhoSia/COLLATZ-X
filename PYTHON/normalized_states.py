"""Exact finite verification of the normalized-state cycle bridge (E90)."""
from fractions import Fraction
from itertools import product, combinations
from math import gcd
from functools import reduce


def affine(w):
    A = B = 0
    for a in w:
        B = 3 * B + 2**A
        A += a
    return A, B


def evaluate(P, Q, digits):
    out = 0
    for i, d in enumerate(digits):
        out = Q*out + P**i*d
    return out


def check(P, Q, bs):
    m = len(bs)
    D = P**m - Q**m
    S = D // (P-Q)
    B = evaluate(P,Q,bs)
    q = D//gcd(D,B)
    z = q*B//D
    start = z
    lo = min(bs)
    g = reduce(gcd,(b-lo for b in bs))
    ds = tuple((b-lo)//g for b in bs)
    K = max(ds)
    H = gcd(q*g,S)
    ts = []
    for i,b in enumerate(bs):
        T = evaluate(P,Q,ds[i:]+ds[:i])
        t,rem = divmod(H*T,S)
        assert rem == 0 and 0<t<H*K
        assert q*g*t == H*((P-Q)*z-q*lo)
        assert (Q*z+q*b)%P==0
        z=(Q*z+q*b)//P
        ts.append(t)
    assert z==start
    for i,t in enumerate(ts):
        j=(i+1)%m
        assert P*ts[j]==Q*t+H*(P-Q)*ds[i]
        assert (t-H*ds[i])%P==0
        assert (t-H*ds[i-1])%Q==0
    assert H*K>P
    binary=K==1
    low=binary and H<=2*P
    if binary:
        assert H>=P+Q
        if any(ds[i]==ds[i-1] for i in range(m)):
            assert H>P*Q
        if H<=P*Q:
            assert all(ds[i]!=ds[i-1] for i in range(m))
        if low:
            assert H==P+Q
            assert all(ds[i]!=ds[i-1] for i in range(m))
        if H==P+Q:
            assert low
        n=len(set(ts))
        assert n <= 2*((H-1)//P)
        assert H >= P*((n+1)//2)+1
    return m, int(binary), int(low)


def main():
    total=steps=binary=low=0
    for r in range(2,5):
        groups={}
        for w in product(range(1,5),repeat=r):
            C,B=affine(w)
            if 2**C>3**r:
                groups.setdefault(C,[]).append(B)
        for C,vals in groups.items():
            P,Q=2**C,3**r
            for alphabet in list(combinations(vals,2))+list(combinations(vals[:5],3)):
                for m in (2,3,4):
                    for bs in product(alphabet,repeat=m):
                        if len(set(bs))<2:continue
                        k,b,l=check(P,Q,bs)
                        total+=1;steps+=k;binary+=b;low+=l
    # Generic affine controls, not asserted to be Collatz valuation blocks.
    controls=0; control_low=0
    for P in range(2,12):
        for Q in range(1,P):
            if gcd(P,Q)!=1:continue
            for m in range(2,9):
                for ds in product((1,2),repeat=m):
                    if len(set(ds))<2:continue
                    _,_,l=check(P,Q,ds)
                    controls+=1;control_low+=l
    print(f'collatz_mixed_words={total}; boundary_state_checks={steps}; binary_words={binary}; low_binary_words={low}')
    print(f'generic_binary_controls={controls}; low_binary_controls={control_low}')
    print('All exact integer assertions passed; words not deduplicated by rotation or period.')

if __name__=='__main__':main()
