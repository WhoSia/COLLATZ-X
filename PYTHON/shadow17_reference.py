"""Exact reference checks for the signed shadow argument. Run without -O."""
if not __debug__:
    raise RuntimeError("assertions required")
from fractions import Fraction as F
from math import prod
T=lambda x: (3*x+1)//2 if x%2 else x//2
C=[17,25,37,55,82,41,61,91,136,68,34]
assert [-T(-x) for x in C]==C[1:]+C[:1]
for x in set(range(1,21))-{17}:
 for _ in range(50):
  assert x not in C
  x=-T(-x)
 assert x in [1,5,7,10]
xs=[x for x in range(21,72,2) if x not in C]
assert len(xs)==21 and sum(-(-10**6//(3*x)) for x in xs)==171438
assert F(2048,2187)**3<F(207,250)<prod(F(3*x-1,3*x) for x in xs)
count=0
for k in range(25,90):
 for u in range(1,32):
  n=(1<<k)*u-17
  if n%3==0:continue
  for m,f,a,y in [(5,19,8,1),(7,25,13,5)]:
   x=m*n
   for _ in range(f):x=T(x)
   assert x==m*3**a*(n+17)//2**f-y<n
  x=n
  for _ in range(k):
   x=T(x)
   assert x>n
  count+=1
print(count)
# removing the depth constraint: previous period enters n
n=2**25*3**7-17
z=2**36-17
x=z
for _ in range(11):x=T(x)
assert x==n and z<n
print(n,z)

# All possible first entries into the magnitude cycle for h=1.
M = lambda x: -T(-x)
matches = []
for v in range(17,42):
    x, b, p = v, 0, 0
    seen = set()
    while x not in C and x not in seen:
        seen.add(x)
        b += x % 2
        x = M(x)
        p += 1
    if x not in C:
        continue
    if p == 0:
        b, x, p = x % 2, M(x), 1
    y = 17
    for _ in range(p-1):
        b -= y % 2
        y = M(y)
    if x == y and b == 0:
        matches.append((v,p-1))
assert matches == [(33,6),(34,0)]
for r in (2,4,8):
    q = next(2**25*u-17 for u in range(1,10) if (2**25*u-17)%9==r)
    if r == 2:
        assert T((2*q-1)//3) == q
    else:
        w = 2*q + (r == 8)
        z = (4*w-5)//9
        assert T(T(z)) == w and z < q
        for _ in range(7):
            w = T(w)
        for _ in range(6):
            q = T(q)
        assert w == q
print(matches)
