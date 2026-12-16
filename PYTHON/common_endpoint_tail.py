"""Exact 3-adic union-bound certificate; not a natural-density estimate."""
from fractions import Fraction as F
from math import comb
M, H, L = 1000, 24, 256
assert (3*M+1)**5 < 2**8*M**5
checks=0
for t in range(1,H+1):
    for r in range(1,t+1):
        if 3**r < 2**t:
            assert (3*M+1)**r < 2**t*M**r
            checks+=1
u=F(11,9)**8
b=(1+u/3)/F(11,9)**5
assert 0<b<1
finite=sum((F(comb(t-1,r-1),3**r)
    for t in range(H+1,L+1) for r in range(1,t+1)
    if (3*M+1)**r >= 2**t*M**r),F(0))
tail=u/(3+u)*b**(L+1)/(1-b)
assert finite+tail < F(5,8)
print(f'short margins={checks}; finite={float(finite):.12f}; tail={float(tail):.12f}; total={float(finite+tail):.12f}')
print('PASS: union bound < 5/8, complement > 3/8 (unit Haar only)')
