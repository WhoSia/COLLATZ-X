"""E94: finite exact slope-optimal ancestors and orbit-union packing checks.
Finite observations only. The density-transfer proof is in BARRIERS/E94.md.
"""
from fractions import Fraction
from itertools import combinations
from math import isqrt
from collections import Counter
import argparse


def U(n):
    return (3*n+1)//2 if n & 1 else n//2


def better(k,s,m,old):
    j,t,n=old
    left=(1<<k)*3**t; right=(1<<j)*3**s
    return left<right or (left==right and m<n)


def optimal(limit,cap):
    # Empty path always legal. A strict slope minimizer is odd, smaller than
    # its target, and every nonempty forward prefix has coefficient >1.
    best=[(0,0,y) for y in range(limit+1)]
    max_stop=updates=checks=0
    for m in range(1,limit+1,2):
        y=m; p=1; s=0
        for k in range(1,cap+1):
            if y&1:s+=1;p*=3
            y=U(y)
            if p < 1<<k:
                max_stop=max(max_stop,k);break
            assert p > 1<<k and y>m
            if y<=limit:
                checks+=1
                if better(k,s,m,best[y]):
                    best[y]=(k,s,m);updates+=1
        else:raise RuntimeError(f'uncertified coefficient stop for {m}')
    return best,max_stop,updates,checks


def numerical_minima(limit,cap):
    # Process sources in increasing order. Upon hitting the already explored
    # forward-closed set, no later state can acquire a smaller owner.
    owner={}
    for m in range(1,limit+1,2):
        y=m
        for _ in range(cap):
            if y in owner:break
            owner[y]=m;y=U(y)
        else:raise RuntimeError(f'uncertified orbit closure for {m}')
    assert all(U(y) in owner for y in owner)
    return owner


def orbit_union(seeds,cap=10000):
    seen=set();last=set()
    for n in seeds:
        if n in seen:continue
        y=n
        for _ in range(cap):
            if y in seen:break
            seen.add(y);z=y;y=U(y)
        else:raise RuntimeError('finite diagnostic orbit did not close')
        last.add(z)
    assert len(last)<=len(seeds)
    assert len({U(y) for y in seen-last})==len(seen-last)
    assert all(U(y) in seen for y in seen)
    return seen


def main():
    p=argparse.ArgumentParser();p.add_argument('--power',type=int,default=10);p.add_argument('--cap',type=int,default=100000);a=p.parse_args()
    X=2*3**a.power
    best,max_stop,updates,checks=optimal(X,a.cap)
    owner=numerical_minima(X,a.cap)
    units=[y for y in range(1,X+1,2) if y%3]
    safe=[y for y in units if best[y][0]==0]
    num_safe=[y for y in units if owner[y]==y]
    assert set(num_safe)<=set(safe)
    print(f'X={X}; odd_sources={X//2}; all_coefficient_stops_found; max_shortcut_stop={max_stop}; prefix_checks={checks}; updates={updates}; closed_forward_union={len(owner)}')
    print(f'odd_units={len(units)}; slope_safe={len(safe)}; actual_ancestor_minimal={len(num_safe)}; difference={len(safe)-len(num_safe)}')
    # For every nonempty optimum, replay all prefix endpoints and compare
    # the exact stored optimum whenever the endpoint lies within the scan.
    replay=inside=outside=0
    for y,(k,s,m) in enumerate(best[1:],1):
        if k==0:continue
        z=m;t=0
        for j in range(1,k+1):
            t+=z&1;z=U(z);replay+=1
            assert 3**t>1<<j
            if z<=X:
                assert best[z]==(j,t,m),(y,j,z,best[z],(j,t,m))
                inside+=1
            else:outside+=1
        assert z==y and t==s
    print(f'optimal_prefix_replay={replay}; independent_table_checks={inside}; outside_scan={outside}')
    # Explicit all-one target cylinder forces an optimal path of >= L odd steps.
    for L in range(1,min(a.power,8)+1):
        targets=[y for y in units if (y+1)%3**L==0]
        sources=set();max_clock=0;min_odds=None
        for y in targets:
            z=y
            for _ in range(L):
                assert (2*z-1)%3==0
                z=(2*z-1)//3;assert z>0 and z&1
            k,s,m=best[y]
            assert (1<<k)*3**L <= (1<<L)*3**s
            assert s>=L and m<y
            sources.add(m);max_clock=max(max_clock,k)
            min_odds=s if min_odds is None else min(min_odds,s)
        print(f'L={L}; forced_targets={len(targets)}; distinct_optimal_sources={len(sources)}; min_odd_depth={min_odds}; max_clock={max_clock}')
    # Pure finite map diagnostics including overlapping orbits and the 1,2 cycle.
    packing=0
    for K in (1,2,3,4):
        for seeds in combinations((1,2,3,5,7,9,11,27,31),K):
            O=orbit_union(seeds)
            for X0 in (16,64,256):
                F={v for v in O if v<=X0};G=set(F)
                for j in range(1,13):
                    G={U(v) for v in G}
                    assert len(F)<=len(G)+j*K
                    packing+=1
    for k in range(1,15):
        G=set(range(1,2**k+1))
        for _ in range(k):G={U(v) for v in G}
        assert max(0,len(G)-1)**100 <= 4**100*2**(97*k)
    assert 3**5<2**8
    assert Fraction(5,4)**8<Fraction(49,50)**8*Fraction(3,2)**5
    assert 3**61<2**97 and 5**100<2**136*3**61
    print(f'finite_orbit_union_checks={packing}; image_shell_checks=14; exact_entropy_inequalities=4; all passed')
    print('No infinite forward orbit constructed; no claim of finite proof of convergence.')

if __name__=='__main__':main()
