"""Exact rational controls for resonant half-window comparison (E80)."""
from fractions import Fraction
from math import gcd
from hashlib import sha256

U = '000000'
V = '011101'


def numerator(w):
    b = 0
    for i, bit in enumerate(w):
        if bit == '1':
            b = 3*b+(1<<i)
    return b


def half_words(r,m):
    return (U+V)*r+'0000'+'1'*m+'00', (V+U)*r+'0'+'1'*(m+3)+'01'


def greatest_m(r):
    # Largest m with 2^ell > 3^K, computed entirely with integer powers.
    ell0,K0=12*r+6,4*r+2
    lo,hi=0,1
    while (1<<(ell0+hi))>3**(K0+hi):
        lo,hi=hi,2*hi
    while hi-lo>1:
        mid=(hi+lo)//2
        if (1<<(ell0+mid))>3**(K0+mid):lo=mid
        else:hi=mid
    return lo


def check(r,m):
    u,v=half_words(r,m);w=u+v;L=len(u);K=u.count('1')+2
    assert len(v)==L and v.count('1')==K+2
    # unique longest cyclic 1-run, hence primitive word
    if m>=4:
        runs=[len(s) for s in w.split('0') if s]
        assert max(runs)==m+3 and runs.count(m+3)==1 and w[0]=='0'
    d=(1<<L)-3**K
    assert d>0
    C=2*3**(K-2)+numerator(u)
    Y=C;X=9*C+2*d
    # independent full cycle numerator formula
    D=(1<<(2*L))-3**(2*K)
    assert X*D==numerator(w)*d
    numerators=[];x=X
    for bit in w:
        assert x>0 and x%3!=0 and x%2==int(bit)
        numerators.append(x)
        y=3*x+d if bit=='1' else x
        assert y%2==0
        x=y//2
    assert x==X and numerators[L]==Y
    h=2;z=-2;zs=[];hs=[]
    for i,(a,b) in enumerate(zip(w,w[L:]+w[:L])):
        x=numerators[i];y=numerators[(i+L)%(2*L)]
        assert 3**max(h,0)*y-3**max(-h,0)*x==d*z
        assert abs(h)<=2 and 0<abs(z)<=2
        hs.append(h);zs.append(z)
        a,b=int(a),int(b);h1=h+a-b
        e=a+max(-h1,0)-max(-h,0)
        assert e==b+max(h1,0)-max(h,0)
        z2=3**e*z+3**max(h1,0)*b-3**max(-h1,0)*a
        assert z2%2==0
        h,z=h1,z2//2
    assert (h,z)==(2,-2) and min(hs)==-2 and max(hs)==2 and min(zs)==-2 and max(zs)==2
    q=d//gcd(X,d)
    assert all(d//gcd(t,d)==q for t in numerators)
    floor=Fraction(min(numerators),d)
    # At first long odd run (after r base cycles and four even steps).
    start=12*r+4; x=Fraction(numerators[start],d)
    assert w[start:start+m]=='1'*m
    # rational version of v2(x+1)>=m
    assert (x.numerator+x.denominator)%(1<<m)==0
    assert q*(x+1)>=1<<m
    # exact bounds with epsilon = 1 - 3^K/2^L; x < 4/(3 epsilon)
    eps=Fraction(d,1<<L)
    assert 3*eps*x<4
    # every odd state >= 1/[3((2^L/3^K)^2-1)]
    assert 3*floor*((Fraction(1<<L,3**K))**2-1)>=1
    assert q*(4+3*eps)>3*eps*(1<<m)
    return len(w),q.bit_length(),floor,eps,q,hs,zs


def main():
    cases=sites=0;best=None
    for r in range(101):
        top=greatest_m(r)
        for m in range(max(4,top-2),top+1):
            n,bits,floor,eps,q,hs,zs=check(r,m)
            assert q>1
            cases+=1;sites+=n
            if best is None or floor>best[0]:best=(floor,r,m,n,bits,eps)
        if r in (0,1,5,20,50,100):
            n,bits,floor,eps,q,hs,zs=check(r,top)
            print(f'r={r} m={top} period={n} denominator_bits={bits} min={float(floor):.8f} eps={float(eps):.8g}')
    f,r,m,n,bits,eps=best
    print(f'cases={cases}; sites={sites}; best_floor={float(f):.8f} at r={r},m={m},period={n},denominator_bits={bits},eps={float(eps):.8g}')
    print('All assertions use exact integer/Fraction arithmetic. Display decimals only.')

if __name__=='__main__':main()
