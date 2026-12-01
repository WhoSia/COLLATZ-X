"""Uniform orbit packing via exact recursive image-range counting (E61-E63)."""
from math import comb
from fractions import Fraction
import argparse


def bounds(depth):
    """P[k] bounds all distinct values of an injective U-orbit in any interval
    of 2**k consecutive positive integers. O[k] bounds odd orbit values
    in the aligned block (q*2**k, (q+1)*2**k]."""
    P, O = [1], [1]
    for k in range(1, depth + 1):
        p, o = 1, 0  # unique all-even word; no odd start in that word
        p3 = 1
        for s in range(1, k + 1):
            p3 *= 3
            L = p3 + p3 // (1 << s) - 1
            units = (2 * L + 2) // 3
            l = (L - 1).bit_length()
            z = min(units, P[l]) if l < k else units
            p += min(comb(k, s), 2 * z)
            o += min(comb(k - 1, s - 1), z)
        P.append(min(1 << k, p))
        O.append(min(1 << (k - 1), o))
    return P, O


def independent_bounds(depth):
    """Independent Pascal-row and direct interval unit-count construction."""
    P, O = [1], [1]
    row = [1]
    for k in range(1, depth + 1):
        previous = row
        row = [1] + [a+b for a,b in zip(previous, previous[1:])] + [1]
        p, o = 1, 0
        for s in range(1, k+1):
            L = (3**s * (2**s+1))//2**s - 1
            q,r = divmod(L,3)
            z = 2*q + min(r,2)
            # Search by exact interval capacities, not bit-length.
            l = next((j for j in range(k) if 2**j >= L), None)
            if l is not None: z = min(z,P[l])
            p += min(row[s],2*z)
            o += min(previous[s-1],z)
        P.append(min(2**k,p)); O.append(min(2**(k-1),o))
    return P,O


def U(n):
    return (3*n+1)//2 if n&1 else n//2


def audit_small(depth, P, O):
    # Verify aligned image range and unit restrictions, and parity-word counts.
    checks=0
    for k in range(1,depth+1):
        counts=[0]*(k+1); odds=[0]*(k+1)
        for r in range(1,2**k+1):
            y=r;s=0
            for _ in range(k):
                s+=y&1;y=U(y)
            counts[s]+=1;odds[s]+=r&1
            L=3**s+3**s//2**s-1
            assert 1<=y<=L
            assert s==0 or y%3!=0
            for q in (1,3):
                x=q*2**k+r
                for _ in range(k):x=U(x)
                assert x==q*3**s+y
                checks+=1
        assert counts==[comb(k,s) for s in range(k+1)]
        assert odds==[0]+[comb(k-1,s-1) for s in range(1,k+1)]
    return checks


def main():
    p=argparse.ArgumentParser();p.add_argument('--depth',type=int,default=600);a=p.parse_args()
    K=a.depth
    assert K>=600
    P,O=bounds(K)
    assert (P,O)==independent_bounds(K)
    checks=audit_small(12,P,O)
    # Rigorous analytic tail: O[k] <= 4 * 2**(97*k/100).
    # Low odd counts s<=61k/100 contribute <3*2**(.97k).
    # High counts bounded by (5/2)^k/(3/2)**(.61k)<2**(.97k).
    assert 3**61 < 2**97
    assert 5**100 < 2**136*3**61
    # 1-2**(-3/100) > 1/64, verified with integer powers.
    assert 2**3*63**100 > 64**100
    # For k>600, sum 4*2**(-.03k) < 256*2**(-18)=1/1024.
    tail=Fraction(1,1024)
    subtotal=sum((Fraction(O[k],2**k) for k in range(71,K+1)),Fraction(0))
    assert subtotal+tail<Fraction(19,20)<1
    # Exact additional cutoff for the older bound P<2 (not needed for main result).
    print(f'independent integer recurrence entries: {2*(K+1)}')
    print(f'aligned affine replay checks: {checks}')
    print('k,all_interval_bound,odd_aligned_bound,odd_fraction')
    for k in (10,20,30,50,71,100,200,300,400,500,600):
        print(f'{k},{P[k]},{O[k]},{float(Fraction(O[k],2**k)):.12g}')
    print(f'finite reciprocal bound: {float(subtotal):.12f}')
    print(f'analytic tail bound: {tail}')
    print(f'combined upper bound: {float(subtotal+tail):.12f}')
    print('exact assertion: combined bound < 19/20 < 1')
    print('exact numerator:',subtotal.numerator)
    print('exact denominator:',subtotal.denominator)

if __name__=='__main__':main()
