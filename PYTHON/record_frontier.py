"""E93: exact finite actual-integer inverse contraction classification via forward records."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd
import argparse


def forward_records(n, cap=100000):
    """Return (first coefficient failure depth, [(endpoint, odd depth, cost)]).
    The cap is fail-closed; no result if the first coefficient failure is not found.
    """
    x=n; cost=0; power=1; best_power=None; best_cost=0; records=[]
    for s in range(1,cap+1):
        z=3*x+1; a=(z&-z).bit_length()-1
        x=z>>a; cost+=a; power*=3
        if power < 1<<cost:
            return s,records
        assert power > 1<<cost
        if best_power is None or (power<<best_cost)<(best_power<<cost):
            best_power=power; best_cost=cost
            assert x>n and 2*power<=3*(1<<cost)
            records.append((x,s,cost))
    raise RuntimeError(f'uncertified source {n} at cap={cap}')


def classify(limit,cap=100000):
    depths={}; stop=Counter(); records=0; max_depth=0; witness=None
    for n in range(1,limit+1,2):
        k,rs=forward_records(n,cap)
        stop[k]+=1
        for y,s,cost in rs:
            if y>limit:continue
            records+=1
            if s<depths.get(y,cap+1):depths[y]=s
            if s>max_depth:max_depth=s;witness=(n,y,s,cost)
    return depths,stop,records,witness


def independent_reverse(y,cap):
    """Enumerate all first hits up to cap on this target, no forward-record test."""
    frontier=[(y,0)]
    for r in range(1,cap+1):
        new=[]; final_cap=(3**cap).bit_length()-1
        for x,cost in frontier:
            # Need at least one cost per remaining step; any larger cost cannot hit by cap.
            for a in range(1,final_cap-cost+1):
                if ((1<<a)*x-1)%3:continue
                z=((1<<a)*x-1)//3; c=cost+a
                assert z>0 and z%2 and 3*z+1==(1<<a)*x
                if (1<<c)<3**r:return r
                if c+(cap-r)<=final_cap:new.append((z,c))
        frontier=new
    return None


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--power',type=int,default=12);parser.add_argument('--cap',type=int,default=100000);args=parser.parse_args()
    X=2*3**args.power
    depths,stop,records,witness=classify(X,args.cap)
    print(f'X={X}; odd_sources={sum(stop.values())}; max_stop={max(stop)}; total_first_hit_records_in_range={records}; unsafe_targets={len(depths)}; deepest_record={witness}; max_minimum_hit={max(depths.values())}')
    for k in range(4,args.power+1):
        bound=2*3**k; units=2*3**(k-1)
        unsafe=sum(y<=bound for y in depths)
        finite12=sum(y<=bound and r<=12 for y,r in depths.items())
        deep=sum(y<=bound and r>12 for y,r in depths.items())
        print(f'k={k}; X={bound}; units={units}; safe={units-unsafe}; safe_fraction={float(Fraction(units-unsafe,units)):.9f}; unsafe_depth_le12={finite12}; unsafe_only_deeper={deep}')
    # Every possible first hit to y from any positive odd source has source<y.
    # Independent inverse DFS over a bounded depth tests the forward-record enumeration.
    checks=0
    for y in range(1,min(X,2001)+1,2):
        if y%3==0:continue
        r=independent_reverse(y,12)
        expected=depths.get(y)
        assert r==(expected if expected is not None and expected<=12 else None),(y,r,expected)
        checks+=1
    print(f'independent_inverse_depth12_checks={checks}; all passed')
    print('Finite interval classification is exact because all sources reached a coefficient failure. No asymptotic density claim.')

if __name__=='__main__':main()
