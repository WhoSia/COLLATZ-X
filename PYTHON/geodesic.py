"""Exact comparison of forward descent and shorter same-odd-count ancestors."""
from inverse_cost import table
from collections import Counter
import argparse

def odd_step(x):
    z=3*x+1
    a=(z & -z).bit_length()-1
    return z>>a,a

def witness(y,t,tables):
    """Recover a positive ancestor achieving the tabulated shortest length."""
    if t==0:return y,0
    cost=tables[t][y%len(tables[t])]
    assert cost is not None
    for a in range(1,cost-t+2):
        z=(y<<a)-1
        if z%3:continue
        x=z//3
        prev=tables[t-1][x%len(tables[t-1])]
        if prev is not None and a+prev==cost:
            m,l=witness(x,t-1,tables)
            return m,l+a
    raise AssertionError((y,t,cost))

def run(limit,depth):
    tables=[[0]]+[v for _,v in table(depth)]
    stats=[Counter() for _ in range(depth+1)]
    first=None; checks=0
    for n in range(3,limit+1,2):
        y=n;k=0; forward=False; shorter=False
        for t in range(1,depth+1):
            y,a=odd_step(y);k+=a
            forward=forward or y<n
            L=tables[t][y%len(tables[t])]
            assert L is not None and L<=k
            if not forward and L<k and not shorter:
                m,l=witness(y,t,tables)
                assert l==L
                # Confirm the recovered ancestor using independent forward iteration.
                z=m;length=0
                for _ in range(t):
                    z,b=odd_step(z);length+=b
                assert z==y and length==l
                checks+=1
                if t<=2*n:assert m<n,(n,t,k,L,m)
                if m<n:
                    shorter=True
                    if first is None:first=(n,t,k,L,y,m)
            s=stats[t];s['forward']+=forward;s['both']+=forward or shorter;s['shorter_before']+=shorter
    print('odd_steps,starts,forward_certified,union_certified,earlier_shorter_witness')
    for t,s in enumerate(stats[1:],1):print(t,(limit-1)//2,s['forward'],s['both'],s['shorter_before'],sep=',')
    print('first witness:',first,'; independent witness replays:',checks)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--limit',type=int,default=100001);p.add_argument('--depth',type=int,default=10);a=p.parse_args();run(a.limit,a.depth)
