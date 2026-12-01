"""Exact cycle-rotation numerator gcd checks; finite diagnostics only."""
from itertools import product
from math import gcd


def affine(w):
    A=B=0
    for a in w:
        B=3*B+2**A; A+=a
    return A,B


def prefix(w):
    out=[0]
    for a in w:out.append(out[-1]+a)
    return out


def check_pair(w,v,d):
    p=len(w); A,B=affine(w); C,E=affine(v)
    assert A==C
    u=prefix(w);z=prefix(v)
    dif=[j for j in range(1,p) if u[j]!=z[j]]
    assert len(dif)==1
    j=dif[0];assert abs(u[j]-z[j])==d
    assert abs(B-E)==3**(p-1-j)*2**min(u[j],z[j])*(2**d-1)
    D=abs(2**A-3**p);g=gcd(D,B)
    assert gcd(D,E)==g and (2**d-1)%g==0
    if d==1:assert g==1
    return D,g


def mechanical(p,h,b,d,phase):
    return tuple(b+d*(((j+1)*h+phase)//p-(j*h+phase)//p) for j in range(p))


def audit():
    checked=positive=0
    for p in range(2,81):
        for h in range(1,p):
            if gcd(p,h)!=1:continue
            for b,d in ((1,1),(2,1),(3,1),(1,2),(1,5),(2,8)):
                w=mechanical(p,h,b,d,0);v=mechanical(p,h,b,d,1)
                # In reduced mechanical words a phase increase of 1 is a rotation.
                assert v==w[pow(h,-1,p):]+w[:pow(h,-1,p)]
                D,g=check_pair(w,v,d)
                if 2**sum(w)>3**p and d==1:
                    assert D>1 and g==1;positive+=1
                checked+=1
    print('mechanical rotation pairs checked:',checked)
    print('positive rational, unit-spacing primitive words excluded as integers:',positive)
    count=0
    for p in range(2,9):
        for w in product((1,2,3),repeat=p):
            if any(w==w[j:]+w[:j] for j in range(1,p)):continue
            seq=prefix(w+w)
            if any(max(seq[i+l]-seq[i] for i in range(p))-min(seq[i+l]-seq[i] for i in range(p))>1 for l in range(1,p+1)):continue
            A,B=affine(w);assert gcd(A,p)==1
            D=abs(2**A-3**p)
            assert gcd(B,D)==1
            if 2**A>3**p:assert D>1
            count+=1
    print('independently enumerated primitive balanced words:',count)

if __name__=='__main__':audit()
