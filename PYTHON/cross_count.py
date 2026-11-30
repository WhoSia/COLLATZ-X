"""Exact same-depth coalescence with arbitrary odd counts (E36)."""
from collections import defaultdict
from fractions import Fraction
import argparse


def rows(k):
    states=[(0,0,True)]
    for j in range(1,k+1):
        states=[(s+b,3*B+2**(j-1) if b else B, live and 3**(s+b)>=2**j)
                for s,B,live in states for b in (0,1)]
    return states


def symbolic(k):
    p=[3**i for i in range(k+1)]
    states=rows(k)
    marks=[{} for _ in p]
    for s,B,_ in states:
        r=B%p[s]
        marks[s][r]=max(B,marks[s].get(r,-1))
    # Each count is in leaves of depth k of the ternary residue tree.
    strict=[None]*(k+1)
    covered={}
    for s in range(k,-1,-1):
        strict[s]=covered.copy()
        for r in marks[s]:
            covered[r]=p[k-s]
        parents=defaultdict(int)
        if s:
            for r,c in covered.items():
                parents[r%p[s-1]]+=c
        covered=parents
    base=equal=surv=0
    for s,B,live in states:
        if not live: continue
        base+=1
        r=B%p[s]
        if B!=marks[s][r]: continue
        equal+=1
        surv+=p[k]-strict[s].get(r,0)*p[s]
    return k,base*p[k],equal*p[k],surv,6**k


def u(n):
    return (3*n+1)//2 if n%2 else n//2


def inverse(y,k):
    v={y}
    for _ in range(k):
        v={z for x in v for z in ((2*x,(2*x-1)//3) if x%3==2 else (2*x,))}
    return v


def direct(k):
    M=6**k
    base=equal=surv=0
    # n>=M ensures every qualifying affine comparison is in its tail regime.
    for n in range(M,2*M):
        y=n;s=0;live=True
        for j in range(1,k+1):
            s+=y%2;y=u(y)
            live=live and 3**s>=2**j
        if not live: continue
        base+=1
        if min(inverse(y,k))>=n: surv+=1
    return base,surv


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--depth',type=int,default=18);parser.add_argument('--direct',type=int,default=6);a=parser.parse_args()
    print('depth,coefficient_count,equal_count,cross_count,modulus')
    for k in range(1,a.depth+1):
        row=symbolic(k)
        if k<=a.direct:
            assert direct(k)==(row[1],row[3]),(row,direct(k))
        print(*row,sep=',',flush=True)
