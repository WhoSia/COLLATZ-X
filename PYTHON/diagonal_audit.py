from fractions import Fraction as F
from collections import defaultdict
import json

def accelerated(x):
    a=3*x+1; e=(a&-a).bit_length()-1
    return a>>e,e

def shortcut(x): return (3*x+1)//2 if x%2 else x//2

def replay(x,k):
    q=0
    for _ in range(k):
        q+=x%2; x=shortcut(x)
    return x,q

def audit(cap=10000, n=27):
    # Include nonunit odd sources, stop at 1; only edges within the cap.
    vertices=set(range(1,cap+1,2)); parents=defaultdict(list)
    for z in vertices-{1}:
        y,e=accelerated(z)
        if y in vertices: parents[y].append((z,e))
    orbit=[n]; hs=[F(1)]
    while orbit[-1]!=1:
        y,e=accelerated(orbit[-1]); assert y in vertices and y not in orbit
        orbit.append(y);hs.append(hs[-1]*F(2**e,3))
    # Independent forward enumeration of first meetings with reference orbit.
    positions={x:i for i,x in enumerate(orbit)}; data={}
    for z in vertices:
        x=z; d=0; lam=F(1); seen=set()
        while x not in positions and x in vertices and x not in seen:
            seen.add(x);y,e=accelerated(x);lam*=F(2**e,3);d+=1;x=y
        if x in positions:
            i=positions[x];data[z]=(i,i-d,(hs[i]/lam)**2)
    last={}; comparisons=0
    for r,y in enumerate(orbit):
        profile=defaultdict(F); tree=[(y,0,F(1))]; seen=set()
        while tree:
            z,d,lam=tree.pop();assert z not in seen;seen.add(z)
            profile[r-d]+=(hs[r]/lam)**2
            tree.extend((p,d+1,lam*F(2**e,3)) for p,e in parents[z])
        expected=defaultdict(F)
        for i,k,w in data.values():
            if i<=r:expected[k]+=w
        assert dict(profile)==dict(expected)
        assert all(profile[k]>=v for k,v in last.items())
        assert profile[0]>=1
        last=dict(profile);comparisons+=len(seen)
    # 229v1 explicit affine lift: verify complete parity counts on examples.
    lifts=[]
    for s in (0,3,9,27):
        target=27+2**64*s; visitor=13+2*3**39*s
        y,q=replay(target,64);v,p=replay(visitor,1)
        assert (y,q)==(20+3**40*s,40) and (v,p)==(y,1)
        if s: assert 2*visitor+1<target
        lifts.append(dict(s=s,n=target,z=visitor,y=y,strict=2*visitor+1<target))
    return dict(cap=cap,vertices=len(vertices),reference_orbit_length=len(orbit),joined_sources=len(data),ancestor_checks=comparisons,final_profile_levels=len(last),lifts=lifts)
if __name__=='__main__':print(json.dumps(audit(),indent=2))
