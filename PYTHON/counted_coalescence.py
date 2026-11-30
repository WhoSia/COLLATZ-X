"""Exact same-length, same-odd-count coalescence sieve (E34/E35)."""
from collections import defaultdict
import argparse


def step(n):
    return (3*n+1)//2 if n%2 else n//2


def symbolic(depth):
    # (chronological word in low bits, odd count, affine numerator, coefficient survivor)
    rows = [(0, 0, 0, True)]
    for k in range(1, depth+1):
        nxt, maxima = [], {}
        p3 = [3**s for s in range(k+1)]
        for w,s,b,live in rows:
            for bit in (0,1):
                t = s+bit
                c = 3*b+2**(k-1) if bit else b
                v = w|(bit<<(k-1))
                keep = live and p3[t]>=2**k
                nxt.append((v,t,c,keep))
                key = (t,c%p3[t])
                maxima[key] = max(c,maxima.get(key,-1))
        rows = nxt
        survivors = [row for row in rows if row[3]]
        kept = [row for row in survivors if row[2]==maxima[row[1],row[2]%p3[row[1]]]]
        yield k, len(survivors), len(kept)


def direct(k):
    # Independent actual-orbit method: record endpoint residue modulo 3^s and
    # smallest source in that output fibre at a common lifted endpoint.
    M = 2**k
    groups = defaultdict(list)
    for n in range(M,2*M):
        x,s,live = n,0,True
        for j in range(1,k+1):
            s += x%2
            x = step(x)
            live = live and 3**s>=2**j
        # Each source n+t*M maps to x+t*3^s. Compare all at a common endpoint.
        q,r = divmod(x,3**s)
        groups[s,r].append((n-q*M,live))
    total=kept=0
    for group in groups.values():
        minimum=min(v for v,_ in group)
        total+=sum(live for _,live in group)
        kept+=sum(live and v==minimum for v,live in group)
    return k,total,kept


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--depth',type=int,default=18)
    a=p.parse_args()
    for row in symbolic(a.depth):
        if row[0]<=12:
            assert row==direct(row[0]), (row,direct(row[0]))
        print(*row,sep=',')
