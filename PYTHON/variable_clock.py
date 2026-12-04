"""Exact diagnostics for E91 variable-clock congruence phases."""
from functools import reduce
from itertools import product
from math import gcd


def affine(word):
    A = B = 0
    for a in word:
        B = 3*B + 2**A
        A += a
    return A, B


def states(word):
    A, B = affine(word)
    D = 2**A - 3**len(word)
    if D <= 0:
        return None
    c = gcd(D, B)
    q, z = D//c, B//c
    start = z
    zs = []
    for a in word:
        assert z > 0 and z % 2 and gcd(z, q) == 1
        zs.append(z)
        n = 3*z + q
        assert n & -n == 2**a
        z = n//2**a
    assert z == start
    return q, zs, D, c, B


def check(word):
    result = states(word)
    if result is None or len(set(word)) == 1:
        return None
    q, zs, D, c, B = result
    r = len(word)
    base = min(word)
    d = reduce(gcd, (a-base for a in word))
    M = 2**d-1
    P = 2**base
    us = [(P-3)*z-q for z in zs]
    g = gcd(M, us[0])
    L = M//g
    assert all(gcd(M,u) == g for u in us)
    assert gcd(L, 6) == 1
    assert (P**r-3**r) % L == 0
    assert (c*us[0]) % M == 0
    assert g % (M//gcd(M,c)) == 0
    # Compute the order only along the actual word, whose length is a multiple.
    h = next(k for k in range(1,r+1) if (P**k-3**k)%L == 0)
    assert r%h == 0
    assert len(set(u%M for u in us)) == h
    for i,(z,u,a) in enumerate(zip(zs,us,word)):
        j=(i+1)%r
        assert 2**a*us[j] == 3*u+q*(P-2**a)
        assert (P*us[j]-3*u)%M == 0
        for k in range(1,r+1):
            v=us[(i+k)%r]
            assert gcd(M,v-u) == gcd(M,(3**k-P**k)*u)
            assert (v-u)%M == 0 if k%h == 0 else (v-u)%M != 0
    # Special case: positive mixed one-valuation cycles.
    if base == 1:
        G = reduce(gcd,(z+q for z in zs))
        gap = reduce(gcd,(z-zs[0] for z in zs))
        assert G == gap == 2*g
        assert G % 4 == 2 and gcd(G,q) == 1
        assert (B+D) % (2*M) == 0
        distinct = len(set(zs))
        span = max(zs)-min(zs)
        assert distinct%h == 0
        assert span >= 2*g*(distinct-1)
        assert span >= 2*M*(distinct//h-1)
    return r, base == 1, d>1, h>1


def main():
    n=steps=one=nontrivial=phase=0
    # Exhaust all words up to length 7 over valuations 1..4.
    for r in range(2,8):
        for word in product(range(1,5),repeat=r):
            out=check(word)
            if out is None:continue
            k,b,d,h=out
            n+=1;steps+=k;one+=b;nontrivial+=d;phase+=h
    print(f'mixed_words={n}; states={steps}; base_one={one}; d_gt_one={nontrivial}; phase_order_gt_one={phase}')
    # One high-surplus word per d and period; these are rational controls.
    controls=[]
    for d in range(2,25):
        for r in range(2,13):
            word=(1,)*(r-1)+(d+1,)
            out=check(word)
            if out is not None:controls.append((d,r))
    print(f'large_surplus_controls={len(controls)}')
    # Exact finite integer segments, not periodic: prescribed word replay.
    count=0
    for d in range(1,9):
        for base in range(1,4):
            for bits in product((0,1),repeat=5):
                w=tuple(base+d*b for b in bits)
                A,B=affine(w); mod=2**(A+1)
                x=((2**A-B)*pow(3**len(w),-1,mod))%mod+mod
                u=(2**base-3)*x-1; u0=u; M=2**d-1
                for k,a in enumerate(w,1):
                    y=3*x+1
                    assert y&-y==2**a
                    x=y//2**a
                    v=(2**base-3)*x-1
                    assert (2**base*v-3*u)%M==0
                    assert (2**(base*k)*v-3**k*u0)%M==0
                    u=v;count+=1
    print(f'finite_integer_edges={count}')
    print('All exact assertions passed. Rational cycle words are not deduplicated or claimed integer.')

if __name__=='__main__':main()
