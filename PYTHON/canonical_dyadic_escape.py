"""Canonical signed-anchor dyadic descent; finite regression, not a universal cover."""
from fractions import Fraction as F
from itertools import combinations
import json


def affine(w):
    A=C=0
    for e in w:
        assert e>=1
        C=3*C+2**A
        A+=e
    return len(w),A,C


def evaluate(x,w):
    for e in w:
        x=(3*x+1)/2**e
    return x


def anchor(k,a):
    return F(6*8**k,9**k*2**a)-5


def hit(k,a,cap):
    x=anchor(k,a); w=[]; seen=set()
    while len(w)<=cap:
        if x==-1:return tuple(w)
        if x in seen or len(w)==cap:return None
        seen.add(x); v=3*x+1
        if v==0:return None
        u=abs(v.numerator);e=(u&-u).bit_length()-1
        assert v.denominator%2==1 and e>=1
        w.append(e);x=v/2**e
    return None


def build(k,a,R,l,e):
    d,C,_=affine(R);t=C-k+a-d-l;L=2*k+t+1-d-l
    assert t>=0 and L>=0 and e>=5 and l in (2,3)
    w=(1,2)*k+(2,)*t+(e,)
    v=R+(1,)*L+((3,e-4) if l==2 else (2,1,e-4))
    r,A,B=affine(w);r2,A2,B2=affine(v)
    assert r==r2 and A2==A-a
    assert 2**a*B2+5*(1-2**a)*3**r==B
    assert evaluate(anchor(k,a),R)==-1
    return t,w,v


def cylinder(w):
    r,A,C=affine(w);M=2**(A+1)
    return (2**A-C)*pow(3**r,-1,M)%M,M


def run(n,r):
    w=[];states=[]
    for _ in range(r):
        assert n>0 and n%2==1
        x=3*n+1;e=(x&-x).bit_length()-1
        w.append(e);n=x>>e;states.append(n)
    return n,tuple(w),states


def verify_pair(w,a,lift=0):
    n0,M=cylinder(w);n=n0+lift*M
    assert (n+5)%2**a==0
    b=(n+5)//2**a-5;assert 0<b<n and b%2==1
    y,u,ys=run(n,len(w));z,v,zs=run(b,len(w))
    assert u==w
    return n,b,y,z,v,ys


def compositions(s):
    for cuts in range(1<<(s-1)):
        parts=[];c=1
        for j in range(s-1):
            if cuts>>j&1:parts.append(c);c=1
            else:c+=1
        yield tuple(parts+[c])


def audit():
    rows=[];replays=expanding=negative_controls=positive_controls=0
    # Canonical scale scan, deliberately bounded. Padding cannot create new t.
    for a in range(1,91):
        k=(a+2)//3;R=hit(k,a,10*k+40)
        if R is None:continue
        d,C,_=affine(R)
        for pad in (1,2,7):
            assert evaluate(anchor(k+pad,a),(1,2)*pad)==anchor(k,a)
            assert hit(k+pad,a,10*(k+pad)+40)==(1,2)*pad+R
        allowed=set()
        for l in (2,3):
            t=C-k+a-d-l;L=2*k+t+1-d-l
            if t<0 or L<0:continue
            allowed.add(t)
            for e in (5,6,9,20):
                t,w,v=build(k,a,R,l,e)
                for pad in (1,5,100):
                    full=(1,2)*pad+w;alt=(1,2)*pad+v
                    for lift in (0,1,7):
                        n,b,y,z,vv,ys=verify_pair(full,a,lift)
                        assert y==z and vv==alt
                        assert sum(full)-sum(vv)==a
                        replays+=1;expanding+=all(x>n for x in ys)
            rows.append(dict(a=a,k=k,t=t,l=l,d=d,C=C,R=list(R)))
        # Test necessity only in its stated exact-prefix regime P>C.
        for t in range(0,61):
            for e in range(1,11):
                P=3*k-a+2*t+(2 if e>=3 else 1)
                if P<=C or 2*k+t+1<d:continue
                w=(1,2)*(k+1)+(2,)*t+(e,)
                n,b,y,z,v,ys=verify_pair(w,a)
                compatible=y==z and sum(w)-sum(v)==a
                expected=e>=5 and t in allowed
                assert compatible==expected,(a,t,e,v)
                if expected:positive_controls+=1
                else:negative_controls+=1
    escape_checks=0
    for e in range(3,13):
        # Once fractional, denominator exponent is total cost minus one.
        found={w for w in compositions(e-1) if w[0]>=2 and evaluate(F(-1),w)==F(1,2**(e-2))}
        expected={(3,e-4),(2,1,e-4)} if e>=5 else set()
        assert found==expected
        escape_checks+=1<<(e-2)
    assert len(rows)==18 and max(r['a'] for r in rows)==30
    return dict(rows=rows,positive_replays=replays,fully_expanding_replays=expanding,
                necessity_positive=positive_controls,necessity_negative=negative_controls,
                escape_compositions=escape_checks,canonical_scales_scanned=90)

if __name__=='__main__':print(json.dumps(audit(),indent=2))
