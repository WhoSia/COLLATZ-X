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
