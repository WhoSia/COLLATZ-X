"""Exact rational cycle filter, coefficient-record and 3-adic transport checks."""
from fractions import Fraction
from itertools import product
from collections import Counter


def U(x):
    return (3*x+1)/2 if x.numerator%2 else x/2


def cycle(word):
    B=s=0
    for j,b in enumerate(word):
        if b:s+=1;B=3*B+2**j
    x=Fraction(B,2**len(word)-3**s)
    y=x
    for b in word:
        assert y.denominator%2==1 and y.numerator%2==b
        y=U(y)
    assert y==x
    return x,s


def v3(x):
    if not x:return None
    assert x.denominator%3
    n=abs(x.numerator);h=0
    while n%3==0:n//=3;h+=1
    return h


def odd_step(n):
    z=3*n+1;a=(z&-z).bit_length()-1
    return z>>a,a


def ballot_classes(depth):
    # Reverse exponents a_1,...,a_t, all prefix slopes <1.
    # Endpoint y=(3^t m+D)/2^A; D is updated on appending a block at the ancestor end.
    rows=[(0,0)] # A,D, D for numerator 2^A*y- D
    print('t,ballot_words,residues,min_positive_residue')
    for t in range(1,depth+1):
        cap=(3**t).bit_length()-1
        rows=[(A+a,2**a*D+3**(t-1)) for A,D in rows for a in range(1,cap-A+1)]
        m=3**t
        residues={D*pow(2,-A,m)%m for A,D in rows}
        assert all(r%3 for r in residues)
        assert m-1 in residues
        print(t,len(rows),len(residues),min(residues),sep=',')


def verify():
    counts=Counter()
    for p in range(1,11):
        for w in product((0,1),repeat=p):
            x,s=cycle(w);counts['periodic_words']+=1
            if 3**s>2**p:
                assert x<0
                counts['expanding_words']+=1
                # Every repetition obeys exact transport at the rational fixed point.
                for h in (1,2,4):
                    z=Fraction(1);y=z
                    for b in w*h:y=(3*y+1)/2 if b else y/2
                    assert y-x==Fraction(3**(h*s),2**(h*p))*(z-x)
                    assert v3(y-x)==h*s+v3(z-x)
                    counts['transport_checks']+=1
            elif s:assert x>0
    # All coefficient records from a genuine positive start satisfy every reverse-prefix slope constraint.
    for n in range(3,10002,2):
        y=n;A=0;best_num=best_den=1;history=[]
        for s in range(1,61):
            y,a=odd_step(y);history.append(a);A+=a
            q=3**s;d=2**A
            if q*best_den>best_num*d:
                best_num,best_den=q,d
                a_sum=0;x=y
                for t,b in enumerate(reversed(history),1):
                    a_sum+=b
                    assert 2**a_sum<3**t
                    z=(2**b*x-1);assert z%3==0
                    x=z//3;assert x<y
                    counts['record_suffix_checks']+=1
                assert x==n
                counts['record_events']+=1
            if y==1:break
    print(dict(counts))

if __name__=='__main__':
    verify();ballot_classes(14)
