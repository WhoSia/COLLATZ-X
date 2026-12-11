"""Exact interval-and-residue ancestor transport; no Collatz assumption."""
from fractions import Fraction as F
from functools import lru_cache

@lru_cache(None)
def constants(delta, s):
    assert 0 < delta <= 1 and s >= 1
    # Normalized inverse powers of 3 on the multiplicative circle [1,2).
    phases = [F(1)]
    p = 1
    while True:
        ordered = sorted(phases)
        gaps = [b/a for a,b in zip(ordered,ordered[1:])] + [2*ordered[0]/ordered[-1]]
        if max(gaps) < 1+delta/4:
            L = len(phases)-1
            break
        p *= 3
        phases.append(F(2**p.bit_length(),p))
    H = 2*3**(s+1)
    M = (F(12)/delta).__ceil__()
    C = 2**(7*L+H+2)
    modulus=3**(s+2)
    logs={pow(2,j,modulus):j for j in range(H)}
    assert len(logs)==H
    return L,H,M,C,logs

def ceil_log2(q):
    assert q > 1
    B = q.numerator.bit_length()-q.denominator.bit_length()
    while F(2**B)<q:B+=1
    while B>0 and F(2**(B-1))>=q:B-=1
    return B

def step(x):
    return x//2 if x%2==0 else (3*x+1)//2

def replay(x, k):
    for _ in range(k):x=step(x)
    return x

def route(x, X, delta, s, r):
    L,H,M,C,logs=constants(delta,s)
    assert x%3 and M<=x and C*x<=X
    mod=3**(s+2)
    y=x;E=0;p=9
    for d in range(L+1):
        lo=(1+delta/3)*X*p/x
        B=ceil_log2(lo)
        ideal=F(2**B*x,p)
        if ideal <= (1+2*delta/3)*X:
            A=B-E
            assert A>=H+2
            f0=logs[(pow(2,A,mod)*y-3-9*r)%mod]
            e=(A-f0-1)%H+1;f=A-e
            v=(2**e*y-1)//3
            b=(2**f*v-1)//3
            assert (2**e*y-1)%3==0 and v%2 and v%3
            assert (2**f*v-1)%3==0 and b%2 and b%3**s==r%3**s
            assert X<=b<=(1+delta)*X
            assert replay(b,f)==v and replay(v,e+E)==x
            assert e+E<=H+7*L
            return b, f, e+E, d
        if d<L:
            for e in range(4,8):
                z=(2**e*y-1)
                if z%3==0 and (z//3)%3:
                    assert z//3>=5*y
                    y=z//3; E+=e;break
            else:raise AssertionError('no unit lift')
            p*=3
    raise AssertionError('phase net failed')

def audit():
    total=0
    for delta in (F(1,2),F(1,10),F(1,50)):
        for s in (1,2,3):
            L,H,M,C,_=constants(delta,s)
            seen=set();maxd=0;count=0
            for x in range(M,M+40):
                if x%3==0:continue
                for X in (C*(M+40), C*(M+40)*7//3):
                    for r in range(3**s):
                        b,f,k,d=route(x,X,delta,s,r)
                        seen.add((X,r,b));maxd=max(maxd,d);count+=1
            total+=count
            print('delta',str(delta),'s',s,'L',L,'H',H,'log2C',C.bit_length()-1,'checks',count,'distinct',len(seen),'maxd',maxd,flush=True)
    print('total',total)

if __name__=='__main__':audit()
