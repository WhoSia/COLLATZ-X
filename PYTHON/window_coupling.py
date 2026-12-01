"""Exact CRT window coupling tests. No hypothetical orbit is simulated."""
from collections import defaultdict
from math import gcd
from fractions import Fraction


def step(n):
    z=3*n+1
    a=(z&-z).bit_length()-1
    return z>>a,a


def affine(word):
    A=B=0
    for a in word:
        B=3*B+2**A
        A+=a
    return A,B


def anchor_class(past,future):
    A,B=affine(past); r=len(past)
    C,D=affine(future); t=len(future)
    P=3**r; Q=2**(C+1)
    u=B*pow(2**A,-1,P)%P if P>1 else 0
    v=(2**C-D)*pow(3**t,-1,Q)%Q
    z=u+P*((v-u)*pow(P,-1,Q)%Q)
    return z,P*Q


def rational_step(n):
    z=3*n+1
    assert z.denominator%2 and z
    a=(abs(z.numerator)&-abs(z.numerator)).bit_length()-1
    return z/2**a,a


def audit():
    groups=defaultdict(set); anchors=0; paths=0
    for n in range(1,2002,2):
        xs=[n]; word=[]
        for _ in range(160):
            y,a=step(xs[-1]);xs.append(y);word.append(a)
            if y==1:
                break
        assert xs[-1]==1
        # Include known cycle tail so all windows have complete successors.
        xs.extend([1]*8);word.extend([2]*8)
        for r,t in ((0,1),(1,0),(1,1),(2,2),(4,4),(5,1),(1,5)):
            for i in range(r,len(xs)-t):
                past=tuple(word[i-r:i]);future=tuple(word[i:i+t])
                z,M=anchor_class(past,future)
                x=xs[i]
                assert x%M==z
                groups[past,future].add(x)
                anchors+=1
        paths+=1
    pair_checks=0; repeated=0
    for (past,future),values in groups.items():
        z,M=anchor_class(past,future)
        values=sorted(values)
        if len(values)>1:repeated+=1
        for x,y in zip(values,values[1:]):
            assert (y-x)%M==0 and y-x>=M
            pair_checks+=1
    print('actual initial values:',paths)
    print('integer CRT anchor checks:',anchors)
    print('distinct two-sided word classes:',len(groups))
    print('classes with distinct anchors:',repeated)
    print('adjacent distinct anchors checked:',pair_checks)
    # Test signed rational fixed points separately, with a common denominator.
    # The p-adic classes then apply to the rational coordinate via b inverse.
    from itertools import product
    cycles=checks=0
    for r in range(1,8):
        for w in product((1,2,3),repeat=r):
            A,B=affine(w);x=Fraction(B,2**A-3**r)
            xs=[x]; b=x.denominator
            assert gcd(b,6)==1
            for a in w:
                y,c=rational_step(xs[-1]);assert c==a
                xs.append(y)
            assert xs[-1]==x
            for i in range(r):
                p=tuple(w[(i+j)%r] for j in range(-r,0))
                f=tuple(w[(i+j)%r] for j in range(r))
                z,M=anchor_class(p,f)
                v=xs[i]; assert (v.numerator-z*v.denominator)%M==0
                checks+=1
            cycles+=1
    print('signed rational periodic words checked:',cycles)
    print('rational CRT anchor checks:',checks)

if __name__=='__main__':audit()
