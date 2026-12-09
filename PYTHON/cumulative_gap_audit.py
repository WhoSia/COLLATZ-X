"""Finite regression for cumulative-clock gap and signed-anchor precision.
The proofs are not inferred from this finite census.
"""
from fractions import Fraction
import json


def orbit(n, k):
    ys = [n]; clocks = [0]
    for _ in range(k):
        a = 3*n+1; e = (a & -a).bit_length()-1
        n = a >> e; ys.append(n); clocks.append(clocks[-1]+e)
    return ys, clocks


def bounds(k, l, d):
    G = (3**(k+l)*(d+1)).bit_length()
    T = (k+l-1)*G
    K = max(k,l)
    Y = 2**K*(2*3**abs(k-l)*(d+1)+1)
    if k == l:
        Y = ((d+2)*3**k-1)//2**k
    N = (2**T*Y-1)//3**min(k,l)
    return T,Y,N


def audit():
    K=8; limit=20001; shifts=list(range(2,32,2))
    data={n:orbit(n,K) for n in range(1,limit+max(shifts)+1,2)}
    checked=0; sync=0; async_=0; aligned_periodic=0; unequal_sync=0
    max_ratio=Fraction(0); counts={}
    for d in shifts:
        for n in range(1,limit+1,2):
            x,A=data[n];z,B=data[n+d]
            for k in range(1,K+1):
                for l in range(1,K+1):
                    if x[k]!=z[l]:continue
                    checked+=1
                    if k==l and A[k]==B[l]:sync+=1;continue
                    T,Y,N=bounds(k,l,d)
                    assert x[k]<=Y
                    aligned=any(x[i]==z[i] and A[i]==B[i] for i in range(1,min(k,l)+1))
                    if aligned:
                        assert k!=l
                        yy,_=orbit(x[k],abs(k-l));assert yy[-1]==x[k]
                        aligned_periodic+=1;continue
                    assert min(A[k],B[l])<=T and n<=N
                    max_ratio=max(max_ratio,Fraction(min(A[k],B[l]),T))
                    if k==l:unequal_sync+=1
                    else:async_+=1
    # unbounded family after an earlier aligned merge. 2^e=52 mod81.
    e0=next(e for e in range(1,55) if pow(2,e,81)==52)
    witnesses=[]
    for e in range(e0+54,e0+54*11,54):
        y=(2**e-1)//3; t=(y-17)//18
        assert y==17+18*t and t>=0
        n=469+512*t;x,A=orbit(n,3);z,B=orbit(n+14,4)
        assert x[2]==z[2]==y and A[2]==B[2]==8 and x[3]==z[4]==1
        witnesses.append(n.bit_length())
    # full-depth fixed negative shadow: exact residue forces 3^r<=q*y+p.
    shadow_hits=0; shadow_checks=0
    for n in range(1,1000,2):
        x,A=orbit(n,12)
        for r in range(1,13):
            Z=Fraction(2**A[r]*x[r],3**r)
            for p,q in [(1,1),(5,1),(7,1),(13,1),(7,5),(11,5)]:
                shadow_checks+=1
                if (q*x[r]+p)%3**r==0:
                    shadow_hits+=1
                    assert 2**A[r]*(3**r-p)<=q*Z*3**r
    return dict(limit=limit,shifts=shifts,max_depth=K,mergers=checked,equal_clock_same_depth=sync,unaligned_unequal_clock_same_depth=unequal_sync,unaligned_unequal_depth=async_,aligned_periodic_unequal_depth=aligned_periodic,max_clock_ratio=str(max_ratio),periodic_family_exponent=e0,periodic_family_root_bits=witnesses,shadow_checks=shadow_checks,shadow_hits=shadow_hits,example_bound_bits=bounds(3,3,2)[2].bit_length())

if __name__=='__main__':print(json.dumps(audit(),indent=2))
