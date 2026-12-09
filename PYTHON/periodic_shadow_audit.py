from fractions import Fraction as F
from collections import defaultdict
import json

def affine(w):
    A=0;B=0
    for e in w:B=3*B+2**A;A+=e
    return len(w),A,B

def residue(w):
    d,A,B=affine(w);mod=2**(A+1)
    return ((2**A-B)*pow(3**d,-1,mod))%mod,mod

def replay(n,w):
    for e in w:
        a=3*n+1
        assert n>0 and n%2==1 and (a&-a)==2**e
        n=a>>e
    assert n>0 and n%2==1
    return n

def shadow(q,w):
    x=F(q)
    for e in w:x=(3*x+1)/2**e
    return x

def exits(e):
    # Strip all complete (1,2) cycles at -5. First noninteger must
    # leave -5, -7, or -10. Thereafter denominator exponent increases.
    t=e-1; target=F(-7,2**t); hits=[]; count=0
    def go(x,w,c):
        nonlocal count
        count+=1
        assert x.denominator>1 and x.denominator&(x.denominator-1)==0
        if x==target:
            p=(len(w)-1)//2 if len(w)%2 else None
            D=e-c+3*p if p is not None else None
            hits.append((w,D,p))
        for j in range(1,t+1-(x.denominator.bit_length()-1)):
            go((3*x+1)/2**j,w+(j,),c+j)
    for j in range(2,t+2):go(F(-14,2**j),(j,),j)
    for j in range(3,t+3):go(F(-20,2**j),(1,j),1+j)
    for j in range(1,t+1):go(F(-29,2**j),(1,1,j),2+j)
    return hits,count

def check(w,v,q,D):
    assert len(w)==len(v) and sum(w)-sum(v)==D and shadow(q,w)==shadow(q,v)
    r,M=residue(w); assert r>0
    for t in (0,1,11):
        n=r+M*t; z=F(q)+F(n-q,2**D)
        assert z.denominator==1 and 0<z<n
        assert replay(n,w)==replay(int(z),v)
    return r,int(F(q)+F(r-q,2**D)),replay(r,w)

def opt(D,J):
    best=J+1; wins=[]; tested=0
    for w in range(1,(2**J-1)//3**D+1,2):
        tested+=1; v=w; L=0
        for _ in range(D):
            a=3*v+1;e=(a&-a).bit_length()-1;L+=e;v=a>>e
        for fexp in range(1,J-L+1):
            if not v+1<=2**fexp<=3*v+1:continue
            B=2**fexp-v;x=B; f=0
            for _ in range(4*fexp+2):
                if x==1:break
                if x%2:x=(3*x-1)//2
                else:x//=2;f+=1
            if x!=1 or fexp-f not in (0,1):continue
            cost=L+fexp
            if cost<best:best=cost;wins=[]
            if cost==best:wins.append((w,v,L,fexp,B,f))
    assert wins
    c=[]
    for rho in (1,2):
        k=0
        while rho*2**(best+k)>=3**(D+k):k+=1
        c.append(D+k)
    return dict(D=D,budget=J,starts=tested,J=best,winners=wins,surplus=c)

def audit():
    U=(1,2); V=(2,1); checks=0
    for m in range(1,31):
        for e in range(5,13):
            check(U*m+(e,),U*(m-1)+(1,5,e-4),-5,1); checks+=3
            check(V*m+(2,e),V*m+(5,e-4),-7,1); checks+=3
            if e>=7:
                check(U*m+(e,),U*(m-1)+(4,2,e-6),-5,3);checks+=3
                check(V*m+(e,),V*(m-1)+(5,1,e-6),-7,3);checks+=3
    small={}
    for e in range(2,11):
        hits,visits=exits(e)
        cheaper=[(w,D,p) for w,D,p in hits if D is not None and D>0]
        if e<=4:assert not cheaper
        else:assert ((1,5,e-4),1,1) in cheaper
        small[e]=dict(nodes=visits,hits=hits,cheaper=cheaper)
    m=21;e=5;w=U*m+(e,);v=U*(m-1)+(1,5,e-4)
    # all original prefix slopes strictly expanding
    a=0
    for j,g in enumerate(w,1):a+=g;assert 3**j>2**a
    sample=check(w,v,-5,1)
    return dict(positive_replays=checks,small=small,expanding_example=dict(m=m,e=e,n=sample[0],z=sample[1],y=sample[2]),paper_230=[opt(d,j) for d,j in ((1,3),(4,9),(20,40),(40,69))])
if __name__=='__main__':print(json.dumps(audit(),indent=2))
