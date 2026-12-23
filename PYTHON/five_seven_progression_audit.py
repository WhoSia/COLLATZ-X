#!/usr/bin/env python3
"""Independent Claude audit (2026-12-23) of the hand-checkable progression and the
51/95 constants in RESEARCH/FIVE_SEVEN_ADAPTIVE_COVER.md. Written without reading
PYTHON/five_seven_progression.py. Affine pass: values a+b*k with b even at every
step prove parity independence for all k>=0. Standard library only."""
# Independent affine check (written without reading GPT's code)
from fractions import Fraction as F
n0,h=576671,746496
def run(a,b,steps):
    # value a + b*k, k>=0 integer; require parity independent of k
    for _ in range(steps):
        assert a.denominator==1 and b.denominator==1
        assert b%2==0, "parity depends on k"
        if a%2: a,b=(3*a+1)/2,F(3*b,2)
        else: a,b=a/2,b/2
    return a,b
qa,qb=(F(32768*n0-3433,243),F(32768*h,243))
assert qa.denominator==1 and qb.denominator==1 and qa%3!=0 and qb%3==0
print("q integer coeffs:",qa.denominator==1,qb.denominator==1, "q mod 3:",qa%3, qb%3)
a,b=run(qa,qb,15); assert (a,b)==(n0,h); print("T^15(q) = n ? True")
for mul,st,num,c,den in [(5,19,15,-1,16),(7,25,567,-41,1024)]:
    a,b=run(mul*qa,mul*qb,st)
    ta,tb=F(num*n0+c,den),F(num*h,den)
    assert (a,b)==(ta,tb) and a%3!=0 and b%3==0 and num<den
    print(f"T^{st}({mul}q) matches:",(a,b)==(ta,tb), "unit const:",a%3!=0 and b%3==0, "less than n:", num<den)
# brute check on actual integers for several k
def T(x): return (3*x+1)//2 if x%2 else x//2
def it(x,s):
    for _ in range(s): x=T(x)
    return x
ok=0
for k in range(0,2000,7):
    n=n0+k*h; q=(32768*n-3433)//243
    assert (32768*n-3433)%243==0 and q%2==1
    assert it(q,15)==n and it(5*q,19)==(15*n-1)//16 and it(7*q,25)==(567*n-41)//1024
    assert (15*n-1)%16==0 and (567*n-41)%1024==0 and ((15*n-1)//16)%3 and ((567*n-41)//1024)%3
    ok+=1
print("integer replays ok:",ok)
# negative control: neighbouring residue class should break
n=n0+1; assert (32768*n-3433)%243!=0; print("neighbour divisible? False")
# 51/95 constants
assert 3**62 < 5*2**96 and not 3**62 < 5*2**95
r=max(r for r in range(100) if 5*2**r <= F(3,2)**62)
print("r_max =",r,"; j bound d+r =",62+r)
assert r==33 and 62+r==95
assert 2**14*3**12==8707129344 and 2592*(8707129344//15552)==1451188224
print("mass constants ok; coverage",F(1310016894,1451188224).__float__())
print("ALL PASS")
