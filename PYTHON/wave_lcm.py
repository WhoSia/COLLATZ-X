"""Exact wave LCM divisor and prime-count lower bound diagnostics."""
from math import gcd, lcm, prod


def wave(k,q):
    assert k>=2 and q>0 and q%2
    return [3**i*2**(k-i)*q-1 for i in range(1,k+1)]


def prime_set(n):
    s=set(); p=2
    while p*p<=n:
        if n%p==0:
            s.add(p)
            while n%p==0:n//=p
        p=3 if p==2 else p+2
    if n>1:s.add(n)
    return s


def audit():
    # Exact bound: product/lcm divides the product of return differences.
    checks=0; prime_checks=0; min_rows=[]
    for k in range(2,129):
        C=prod(3**d-2**d for d in range(1,k))
        for q in (1,3,5,17,101,1023,2**64+1):
            xs=wave(k,q); L=lcm(*xs); P=prod(xs)
            assert C%(P//L)==0 and P%L==0
            assert all(2*x>=3**i*2**(k-i)*q for i,x in enumerate(xs,1))
            # Proved bound: L > q^k 3^k 2^(k(k-3)/2).
            assert L * 2**max(0,k*(3-k)//2) > (3*q)**k * 2**max(0,k*(k-3)//2)
            checks+=1
        if k<=14:
            min_r=k*100
            for q in range(1,100,2):
                xs=wave(k,q); S=set().union(*(prime_set(x) for x in xs)); r=len(S)
                # k>=3: r > 1 + (k-3) log_3(2)/2.
                if k>=3: assert 3**(2*(r-1))>2**(k-3)
                # All factors of every x_i are in S; L <= max(x_i)^r.
                assert lcm(*xs)<=max(xs)**r
                min_r=min(min_r,r);prime_checks+=1
            min_rows.append((k,min_r))
    print('LCM exact checks:',checks)
    print('prime-count checks:',prime_checks)
    print('k,minimum observed prime count among odd q<=99')
    for k,r in min_rows:print(k,r,sep=',')

if __name__=='__main__':audit()
