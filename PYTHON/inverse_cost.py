"""Exact shortest inverse cost: a block of a shortcut steps contains one odd predecessor."""
from collections import Counter
from itertools import product
import argparse


def table(depth, unit=False):
    # unit=True requires the final predecessor also be coprime to 3.
    prev = [None, 0, 0] if unit else [0]
    for t in range(1, depth+1):
        M = len(prev)*3
        curr = [None]*M
        # Uniform cost upper bound: each nonfinal block <=4, final <=2 (or <=4).
        bound = 4*t if unit else 4*t-2
        # Search only lengths a with a + (t-1) <= bound.
        powers = [pow(2,a,M) for a in range(bound-t+2)]
        for r in range(1,M):
            if r%3==0:continue
            best=bound
            for a in range(1,bound-t+2):
                if a+t-1>=best:break
                z=(powers[a]*r-1)%M
                if z%3:continue
                c=prev[z//3]
                if c is not None:best=min(best,a+c)
            curr[r]=best
        prev=curr
        yield t,curr


def direct(y,t,unit=False):
    # Enumerate compositions of total cost via concrete inverse blocks, independent of residue DP.
    best=4*t if unit else 4*t-2
    def dfs(x,left,cost):
        nonlocal best
        if not left:
            if not unit or x%3:best=min(best,cost)
            return
        for a in range(1,best-cost-left+2):
            v=(1<<a)*x-1
            if v%3==0:dfs(v//3,left-1,cost+a)
    dfs(y,t,0)
    return best


def run(depth,check):
    print('mode,t,modulus,max,min,mean,argmax_count,argmax_first')
    for unit in (False,True):
        for t,arr in table(depth,unit):
            if t<=check:
                for r,c in enumerate(arr):
                    if c is not None:assert c==direct(r,t,unit),(t,r,c,direct(r,t,unit))
            c=Counter(v for v in arr if v is not None)
            mx=max(c);mn=min(c)
            print(f'{int(unit)},{t},{len(arr)},{mx},{mn},{sum(v*n for v,n in c.items())/sum(c.values()):.8f},{c[mx]},{arr.index(mx)}',flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--depth',type=int,default=10);p.add_argument('--check',type=int,default=5);a=p.parse_args();run(a.depth,a.check)
