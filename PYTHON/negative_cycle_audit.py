from fractions import Fraction as F
import json
from time import perf_counter


def inv(y,e):
    return (2**e*y-1)/3


def three_integral(y):
    return y.denominator%3!=0


def affine(w):
    A=B=0
    for e in w:
        B=3*B+2**A; A+=e
    return len(w),A,B


def residue(w):
    r,A,B=affine(w); M=2**(A+1)
    return ((2**A-B)*pow(3**r,-1,M))%M,M


def replay(n,w):
    for e in w:
        a=3*n+1
        assert n>0 and n%2 and (a&-a)==2**e
        n=a>>e
    return n


def enumerate_at(y,d,cap):
    # Words in REVERSE chronological order, final 3-integrality allowed.
    # At least one valuation per remaining step; no intermediate cost restriction.
    nodes=0; hits=[]
    def walk(x,s,word):
        nonlocal nodes
        nodes+=1
        rem=d-len(word)
        if rem==0:
            hits.append((s,word,x)); return
        for e in range(1,cap-s-rem+2):
            z=inv(x,e)
            if three_integral(z):walk(z,s+e,word+(e,))
    if cap>=d:walk(F(y),0,())
    return hits,nodes


def audit(max_m=16, negative_depth=16):
    visited=0; cases=0; endpoint_checks=0
    for q in (-5,-7):
        for d in range(1,negative_depth+1):
            cap=(3*d+(1 if q==-5 else 0))//2
            hits,nodes=enumerate_at(q,d,cap); visited+=nodes
            expected=tuple((2 if (i+(q==-7))%2==0 else 1) for i in range(d))
            assert len(hits)==1 and hits[0][:2]==(cap,expected)
    table=[]
    for e in (2,3,4):
        for m in range(max_m+1):
            w=(1,2)*m+(e,); r,A,B=affine(w)
            orig=F(2**A,3**r); shadow=F(-7,2**(e-1))
            expected=min(orig,F(1),F(2**(e-2),3) if e>=3 else F(1))
            # Complete enumeration for inverse slope <= original at any d<=r.
            hits=[]
            if 1<=orig:hits.append((F(1),(),shadow))
            for d in range(1,r+1):
                # 2^s/3^d <= 2^A/3^r iff 2^s*3^(r-d)<=2^A.
                cap=(2**A//3**(r-d)).bit_length()-1
                hh,nodes=enumerate_at(shadow,d,cap);visited+=nodes
                for s,rev,zq in hh:hits.append((F(2**s,3**d),rev,zq))
            assert min(h[0] for h in hits)==expected,(e,m,hits,expected)
            if orig==expected:
                assert hits==[(orig,w[::-1],F(-5))],(e,m,hits)
            # Verify each returned candidate against actual positive representatives.
            n0,M=residue(w)
            for t in (0,1,7):
                n=n0+t*M; y=replay(n,w)
                for lam,rev,zq in hits:
                    z=F(y)
                    for f in rev:z=inv(z,f)
                    assert z.denominator==1 and z>0 and z%2==1
                    assert replay(int(z),rev[::-1])==y
                    endpoint_checks+=1
            table.append(dict(e=e,m=m,r=r,minimum=str(expected),original_unique=orig==expected,candidates=len(hits)))
            cases+=1
    return dict(max_m=max_m,negative_depth=negative_depth,cases=cases,visited_nodes=visited,positive_replays=endpoint_checks,table=table)


if __name__=='__main__':
    start=perf_counter();r=audit();r['elapsed_s']=perf_counter()-start
    print(json.dumps(r,indent=2))
