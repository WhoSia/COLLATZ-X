"""Exact direct descent certificates after a long negative-cycle prefix.
No density-to-pointwise inference; the two-sibling coverage is finite depth.
"""
from fractions import Fraction
from math import gcd
import json


def affine(w):
    A = C = 0
    for e in w:
        C = 3*C + 2**A
        A += e
    return len(w), A, C


def cylinder(w):
    d, A, C = affine(w)
    M = 2**(A+1)
    return (2**A-C)*pow(3**d, -1, M)%M, M


def replay(n,w):
    for e in w:
        a = 3*n+1
        assert n>0 and n%2 and (a&-a)==2**e
        n = a>>e
    assert n>0 and n%2
    return n


def compositions(s,h):
    if h==0:
        if s==0: yield ()
        return
    for e in range(1,s-h+2):
        for w in compositions(s-e,h-1):
            yield (e,)+w


def certificates(H):
    rows=[]
    for c in (1,5):
        for h in range(1,H+1):
            mod=3**h
            cap=((mod-1)//2).bit_length()-1
            for s in range(h,cap+1):
                for w in compositions(s,h):
                    if any(2**(1+sum(w[:j]))<3**j for j in range(1,h)):
                        continue
                    a,b=2,c
                    for j,e in enumerate(w):
                        a,b=a*2**e,b*2**e-3**j
                    assert a<mod and gcd(a,mod)==1
                    r=(-b*pow(a,-1,mod))%mod
                    if r%3==0: rows.append(dict(c=c,w=w,h=h,mod=mod,r=r,a=a,b=b))
    return rows


def audit():
    assert affine((2,)*5)==(5,10,781)
    assert affine((1,1,2,3,4))==(5,11,347)
    rows=certificates(6)
    coverage=[]
    for H in range(2,7):
        sets={c:set() for c in (1,5)}
        for r in rows:
            if r['h']<=H: sets[r['c']].update(range(r['r'],3**H,r['mod']))
        assert all(x%3==0 for x in sets[1]|sets[5])
        assert 0 not in sets[1]|sets[5]
        coverage.append([H,len(sets[1]),len(sets[5]),len(sets[1]|sets[5]),3**(H-1)])
    assert coverage[-1]==[6,12,92,93,243]
    pairs=0; sample=None
    for m in (1,2,13,20,40):
        for t in (5,6,9):
            w=(1,2)*m+(2,)*t
            v5=(1,2)*m+(1,1,2,3,4)+(2,)*(t-5)
            v1=(1,1,w[2]+2)+w[3:]
            r,M=cylinder(w)
            for q in rows:
                n0=r+M*((q['r']-r)*pow(M,-1,q['mod'])%q['mod'])
                for lift in (0,1,7):
                    n=n0+lift*M*q['mod']
                    assert n>15
                    z=2*n+q['c']
                    a,b=q['a'],q['b']
                    assert (a*n+b)%q['mod']==0
                    ancestor=(a*n+b)//q['mod']
                    assert 0<ancestor<n and ancestor%2
                    assert replay(ancestor,q['w'][::-1])==z
                    v=v1 if q['c']==1 else v5
                    assert replay(z,v)==replay(n,w)
                    assert Fraction(2*2**sum(q['w']),3**q['h'])<1
                    pairs+=1
                    if m==13 and t==5 and lift==0 and q['c']==5 and q['h']==2:
                        assert all(3**j>2**sum(w[:j]) for j in range(1,len(w)+1))
                        sample=[n,ancestor,z,replay(n,w)]
    assert pairs==450 and sample==[9300768859357179,8267350097206383,18601537718714363,10204881365558413]
    # Finite sanity check of the all-depth n=0 anchor obstruction.
    # The mathematical proof uses endpoint positivity and the smallest possible ancestor.
    for h in range(1,9):
        cap=((3**h-1)//2).bit_length()-1
        for c in (1,5):
            for s in range(h,cap+1):
                for w in compositions(s,h):
                    x=Fraction(c)
                    for e in w:x=(2**e*x-1)/3
                    assert x.denominator!=1
    return dict(rows=rows,coverage=coverage,positive_replays=pairs,expanding_sample=sample)

if __name__=='__main__': print(json.dumps(audit(),indent=2))
