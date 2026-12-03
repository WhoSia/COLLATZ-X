"""Exact finite-cylinder prime reuse diagnostics; not a convergence test."""
from itertools import product
from collections import Counter
from fractions import Fraction
from math import gcd, prod


def affine(w):
    rows=[(1,0,1)]
    a,b,d=rows[0]
    for v in w:
        a,b,d=3*a,3*b+d,d*2**v
        rows.append((a,b,d))
    return rows


def roots(w,m):
    return [(-b*pow(a,-1,m))%m for a,b,d in affine(w)]


def factors(n):
    out=set();p=2
    while p*p<=n:
        if n%p==0:
            out.add(p)
            while n%p==0:n//=p
        p+=1
    if n>1:out.add(n)
    return out


def collision_data(w):
    rows=affine(w); primes=set()
    for i,(a,b,d) in enumerate(rows):
        for c,e,f in rows[i+1:]:
            delta=abs(a*e-c*b)
            assert delta>0
            primes.update(factors(delta))
    data={}
    for p in sorted(primes-{2,3}):
        bad={r for r,v in Counter(roots(w,p)).items() if v>=2}
        if bad:data[p]=bad
    return data


def start_residue(w):
    a,b,d=affine(w)[-1]
    return ((d-b)*pow(a,-1,2*d))%(2*d),2*d


def replay(x,w):
    xs=[x]
    for a in w:
        y=3*x+1;v=(y&-y).bit_length()-1
        assert v==a
        x=y>>a;xs.append(x)
    assert all(x>0 and x%2 for x in xs)
    return xs


def crt(r,m,s,p):
    assert gcd(m,p)==1
    return r+m*((s-r)*pow(m,-1,p)%p),m*p


def main():
    words=checks=zero=nonzero=prime_power=0
    for L in range(1,6):
        for w in product((1,2,3),repeat=L):
            data=collision_data(w); r,m=start_residue(w)
            density=prod((Fraction(p-len(bad),p) for p,bad in data.items()),start=Fraction(1))
            zero+=density==0; nonzero+=density>0;words+=1
            # Sample actual progression, independently compare all pair gcds to root formula.
            for t in range(32):
                x=r+m*t;xs=replay(x,w)
                assert all(d*y==a*x+b for (a,b,d),y in zip(affine(w),xs))
                pred=all(x%p not in bad for p,bad in data.items())
                assert pred==all(gcd(a,b)==1 for i,a in enumerate(xs) for b in xs[i+1:]);checks+=1
                for p in (5,7,11):
                    for e in (1,2):
                        mod=p**e
                        assert [i for i,z in enumerate(xs) if z%mod==0]==[i for i,v in enumerate(roots(w,mod)) if x%mod==v]
                        prime_power+=1
            # CRT existence, check representative for positive density.
            if density:
                for p,bad in data.items():
                    r,m=crt(r,m,next(v for v in range(p) if v not in bad),p)
                xs=replay(r or m,w)
                assert all(gcd(a,b)==1 for i,a in enumerate(xs) for b in xs[i+1:])
    print(f'words={words}; positive_density={nonzero}; zero_density={zero}; exact_pairwise_checks={checks}; prime_power_checks={prime_power}')
    # Minimal p=5 full cover at shortest possible length: 10 roots, 9 edges.
    best=None; count=0
    for prefix in product(range(1,5),repeat=8):
        w=prefix+(1,); rr=roots(w,5)
        if len(set(rr))==5 and all(v>=2 for v in Counter(rr).values()):
            count+=1; cand=(sum(w),w,rr)
            if best is None or cand<best:best=cand
    cost,w,rr=best
    print(f'p5_min_length_cover_count={count}; minimum_cost={cost}; word={w}; roots={rr}')
    assert cost==14 and w==(1,1,2,2,3,1,1,2,1)
    # All prefixes survive homogeneous growth after two initial ones.
    v=(1,1)+w;A=0
    for j,a in enumerate(v,1):
        A+=a;assert 3**j>2**A
    assert 3**len(w)>2**sum(w)
    r,m=start_residue(w)
    for t in range(5):
        xs=replay(r+m*t,w)
        assert sum(x%5==0 for x in xs)==2
    # Same length and total cost, pairwise-coprime realizations possible.
    v=(1,)*8+(6,)
    assert len(v)==len(w) and sum(v)==sum(w)
    data=collision_data(v)
    density=prod((Fraction(p-len(bad),p) for p,bad in data.items()),start=Fraction(1))
    assert density>0
    print(f'same_length_cost_control={v}; pairwise_coprime_density={density}')
    # Arbitrarily many private primes, prescribed valuations, and rank certification.
    private_checks=0
    for w in ((1,)*k for k in (2,4,8,16,32)):
        L=len(w); D=prod(3**j-2**j for j in range(1,L+1))
        # q must be a multiple of every collision factor and odd: D itself is odd.
        q=D
        x=2**(L+1)*q-1;xs=replay(x,w)
        assert all(gcd(a,b)==1 for i,a in enumerate(xs) for b in xs[i+1:])
        assert all(a<b for a,b in zip(xs,xs[1:]))
        private_checks+=len(xs)*(len(xs)-1)//2
    print(f'all_one_pairwise_checks={private_checks}; max_edges=32')
    # Prescribe 3 large private primes per state for every small word.
    def nextprime(p):
        p+=1
        while factors(p)!={p}:p+=1
        return p
    assignments=0
    for L in range(1,5):
        for w in product((1,2,3),repeat=L):
            rows=affine(w); bound=max(abs(a*e-c*b) for i,(a,b,d) in enumerate(rows) for c,e,f in rows[i+1:])
            p=max(3,bound); r,m=start_residue(w); assigned=[]
            for i,(a,b,d) in enumerate(rows):
                for _ in range(3):
                    p=int(nextprime(p)); r,m=crt(r,m,(-b*pow(a,-1,p))%p,p); assigned.append((i,p))
            xs=replay(r+m,w)
            for i,p in assigned:
                assert [j for j,x in enumerate(xs) if x%p==0]==[i]
                assignments+=1
    print(f'private_prime_assignments={assignments}')

if __name__=='__main__':main()
