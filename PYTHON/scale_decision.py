"""Exact carry decoder and effective fixed-scale all-tail classification.
No assumption that positive or negative integer Collatz orbits converge.
"""
from fractions import Fraction as F
import json


def decode(carry, r):
    """Recover all but the final exponent, or certify impossibility."""
    if r < 1 or carry < 1:
        return None
    word = []
    p = 3**(r-1)
    for _ in range(r-1):
        z = carry-p
        if z <= 0 or z % 2:
            return None
        e = (z & -z).bit_length()-1
        word.append(e)
        carry = z >> e
        p //= 3
    return tuple(word) if carry == 1 else None


def certificate(a,t):
    k = (a+2)//3
    u = 3*k-a
    r = 2*k+t+1
    p = u+2*t
    carry = 2**(p+2)+5*3**r-6*2**u*3**(t+1)
    w = decode(carry,r)
    if w is None:
        return None
    return max(1,sum(w)-p+1),w


def first_integer(a):
    k = (a+2)//3
    u = 3*k-a
    x = F(6*2**u,9**k)-5
    d = C = 0
    while x.denominator != 1:
        v = 3*x+1
        if not v:
            assert x == F(-1,3) and d == 2*k-2
            return x,d,C
        num = abs(v.numerator)
        e = (num & -num).bit_length()-1
        assert e >= 1
        x = v/2**e
        assert x.numerator % 2 and x.denominator % 2
        d += 1
        C += e
    assert d == 2*k-1 and x.numerator % 2
    return x,d,C


def tail_decision(a):
    k = (a+2)//3
    x,d,C = first_integer(a)
    if x.denominator != 1:
        return 4*(C+1)+12,False,None
    x = int(x)
    B = C+abs(x).bit_length()
    T = 4*B+12
    J = 4*B+8
    for j in range(J+1):
        if x == 1:
            return T, C+k+a == 2*(d+j), (d+j,C)
        if j == J:
            break
        v = 3*x+1
        e = (abs(v)&-abs(v)).bit_length()-1
        x = v//2**e
        C += e
    return T,False,None


def affine(w):
    A = C = 0
    for e in w:
        C = 3*C+2**A
        A += e
    return len(w), A, C


def run(n,r):
    w = []
    for _ in range(r):
        assert n > 0 and n % 2
        v = 3*n+1
        e = (v&-v).bit_length()-1
        w.append(e)
        n = v>>e
    return n,tuple(w)


def check(a,t,e,pre,pad,lift):
    k = (a+2)//3
    w = (1,2)*(k+pad)+(2,)*t+(e,)
    r,A,C = affine(w)
    M = 2**(A+1)
    n = (2**A-C)*pow(3**r,-1,M)%M+lift*M
    assert (n+5)%2**a == 0
    b = (n+5)//2**a-5
    assert 0<b<n and b%2
    y,actual = run(n,r)
    z,v = run(b,r)
    assert actual == w
    if pre is not None:
        prefix = (1,2)*pad+pre
        expected = prefix+(A-a-sum(prefix),)
        assert min(expected)>0 and v == expected and y == z
        assert sum(v)==A-a
    else:
        assert not (y==z and sum(v)==A-a)


def audit(limit=90):
    result=[]; checks=0; negative=0; bounds=[]; stable=[]; no1=0
    for a in range(1,limit+1):
        T,forever,hit = tail_decision(a)
        bounds.append(T)
        if forever: stable.append(a)
        if hit is None:no1+=1
        for t in range(T+1):
            c=certificate(a,t)
            if t==T:
                assert (c is not None)==forever
                if c:assert c[0]==1
            if c:
                emin,w=c
                result.append(dict(a=a,t=t,emin=emin))
                for e in (emin,emin+1,emin+17):
                    for pad in (1,5):
                        for lift in (0,3):
                            check(a,t,e,w,pad,lift);checks+=1
                if emin>1:
                    check(a,t,emin-1,None,1,0);negative+=1
        # Non-exhaustive tail boundary regression, proof supplies all t.
        for t in (T+1,T+2,2*T+1):
            c=certificate(a,t)
            assert (c is not None)==forever
            if c:assert c[0]==1
        if a%15==0:print('completed',a,flush=True)
    return dict(scales=limit,rows=result,checked_t=sum(t+1 for t in bounds),
                max_T=max(bounds),stable=stable,no1_within_budget=no1,
                positive_replays=checks,negative_replays=negative)

if __name__=='__main__':
    print(json.dumps(audit(),indent=2))
