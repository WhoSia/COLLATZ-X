from itertools import product
from fractions import Fraction as F
from math import gcd


def affine(w):
    A=B=0
    for a in w:
        B=3*B+2**A
        A+=a
    return A,B


def fixed(w):
    A,B=affine(w)
    return F(B,2**A-3**len(w))


def move(x,w):
    A,B=affine(w)
    return (3**len(w)*x+B)/2**A


def valuation(x,p):
    if not x:return None
    x=F(x); n,d=x.numerator,x.denominator; v=0
    while n%p==0:n//=p;v+=1
    while d%p==0:d//=p;v-=1
    return v


def replay(w,x):
    for a in w:
        assert valuation(3*x+1,2)==a
        x=(3*x+1)//2**a
        assert x>0 and x%2
    return x


def start(w):
    A,B=affine(w); m=2**(A+1)
    return ((2**A-B)*pow(3**len(w),-1,m))%m+m


def main():
    words=[w for r in (1,2) for w in product((1,2,3),repeat=r)]
    seams=[(),(1,),(2,),(3,),(1,2),(2,1)]
    count=distinct=equal=0
    for w,v,u in product(words,seams,words):
        qm=move(fixed(w),v); qp=fixed(u)
        for r,h in product((1,2,4),repeat=2):
            full=w*r+v+u*h; x=start(full)
            y=replay(w*r+v,x); z=replay(u*h,y)
            Cw,_=affine(w); Cv,_=affine(v); Cu,_=affine(u)
            assert y-qm==F(3**(len(w)*r+len(v)),2**(Cw*r+Cv))*(x-fixed(w))
            assert z-qp==F(3**(len(u)*h),2**(Cu*h))*(y-qp)
            a=valuation(y-qp,2); b=valuation(y-qm,3)
            assert a is None or a>=Cu*h+1
            assert b is None or b>=len(w)*r+len(v)
            if a is not None and b is not None:
                assert F(y,2**a*3**b)<=F(y,2**(Cu*h+1)*3**(len(w)*r+len(v)))
            count+=1
            distinct+=qm!=qp; equal+=qm==qp
    print(f'seams={count}; distinct_targets={distinct}; equal_targets={equal}')
    # Sharpness: a block of r ones, one valuation 2, then h ones.
    for r,h in product(range(1,31),repeat=2):
        m=2**(h+1); n=3**(r+1)
        residue=(-pow(2,-1,n))%n
        y=m-1+m*((residue-(m-1))*pow(m,-1,n)%n)+m*n
        assert m*n<=y<2*m*n
        x=2**(r+1)*((2*y+1)//n)-1
        assert (2*y+1)%n==0 and x>0 and x%2
        assert replay((1,)*r+(2,),x)==y
        replay((1,)*h,y)
        assert x+1>2**(r+h) and x+1<2**(r+h+4)
    print('sharpness_controls=900; all exact assertions passed')

if __name__=='__main__':main()
