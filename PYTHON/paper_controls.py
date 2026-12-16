"""Independent finite controls for Dec 16 literature; no global proof claim."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def T(n):
    return (3*n+1)//2 if n&1 else n//2


def S(n):
    assert n>0 and n&1
    z=3*n+1
    return z//(z&-z)


def forward_word(n, word):
    for b in word:
        if b=='1':
            assert (2*n-1)%3==0
            n=(2*n-1)//3
            assert n>0 and n&1
        else:
            assert n%2==(b=='O')
            n=T(n)
    return n


def inv(n, es):
    for e in es:
        q=2**e*n-1
        assert q%3==0
        q//=3
        assert q>0 and q&1 and S(q)==n
        n=q
    return n


def crt(a,m,b,n):
    return a+m*((b-a)*pow(m,-1,n)%n)

# Paper 343 section 2 concrete affine cofactor.
base=crt(511,1024,635,729)
for k in range(100):
    n=base+k*1024*729
    q=(32768*n+9401)//243
    assert 243*q==32768*n+9401 and q==inv(T(n),(7,1,1,1,5,1))
    a,b=5*q,7*q
    for _ in range(20): a=T(a)
    for _ in range(22): b=T(b)
    assert a*32==45*n+13 and b*128==189*n+61
    a,b=inv(a,(1,)),inv(b,(1,))
    assert 16*a==15*n-1 and 64*b==63*n-1
    assert 0<a<n and 0<b<n and a%3 and b%3
print('343 explicit affine certificate: 100 CRT lifts')

# Paper 341 section 3; the smaller marked endpoints are not base-component descent.
for k in range(100):
    n=151551+331776*k
    q=inv(T(n),(3,2,2,4))
    assert 27*q==1024*n+135
    a=forward_word(5*q,'OEOOEEOOEOOEEOEEEEEE1')
    b=forward_word(7*q,'OOEEEEOEEEEOEE1')
    assert 512*a==405*n-107 and 8*b==7*n-1
    assert 0<a<n and 0<b<n and a%3 and b%3
print('341 explicit marked routes: 100 CRT lifts')

# Valbuena's finite stationary law. Group geometric exponents modulo ord(2,3**k).
p={0:F(1)}
for k in range(1,6):
    m=3**k; h=2*3**(k-1); den=2**h-1
    pnew={}
    for x,px in p.items():
        for a in range(1,h+1):
            y=(3*x+1)*pow(pow(2,a,m),-1,m)%m
            pnew[y]=pnew.get(y,F(0))+px*F(2**(h-a),den)
    assert sum(pnew.values())==1 and all(x%3 for x in pnew) and len(pnew)==2*m//3
    if k>1:
        projection={}
        for x,px in pnew.items():projection[x%(m//3)]=projection.get(x%(m//3),F(0))+px
        assert projection==p
    energy=m*sum(px*px for px in pnew.values())
    assert energy<=24*k+8*k*k
    if k==1: assert pnew=={1:F(1,3),2:F(2,3)} and energy==F(5,3)
    print('stationary depth',k,'unit count',len(pnew),'energy',round(float(energy),8),'min normalized mass',round(float(m*min(pnew.values())),8))
    p=pnew

# 218 general nonunit-shift proof: exact rational combinatorial bound.
# F=floor((M-1)/s), M>=s+1; e(g)<=g/4 and alpha<2.
checks=0
for M in range(3,180):
    for s in range(2,M,2):
        z=(M-1)//s
        for g in (1,2,3,7,32,101):
            n=g*M; e=F((g//2)*((g+1)//2),g)
            assert g*z-2*e>=F(n,4*s)
            checks+=1
assert 3**2>2**3 and 3<4 and 9>8 and 601<2**10
assert 4*(25+42+600)<4096
print('218 all-shift recentering inequality:',checks,'exact controls')

# 346 a balanced relation of weight five at two valuation-one steps.
# For q=3, e=1 twice: subtract 3*x_i-2*x_(i+1)=-1 for the two edges.
for x in range(7,4000,8):
    a,b,c=x,S(x),S(S(x))
    assert (3*a+1)==2*b and (3*b+1)==2*c
    assert 3*a+2*c==5*b
print('346 repeated-minimum affine relation: 500 exact controls')

# 370: equal-depth/equal-clock rival and exhaustive lower-budget search.
A=(1,2); B=(2,1); V=A*3+B*9+A*2+B*2
Q=tuple(map(int,'11111111121141112114111211211513'))
def carry(word):
    c=s=0
    for e in word:
        c=3*c+2**s; s+=e
    return c,s
cv,sv=carry(V); cq,sq=carry(Q)
assert len(V)==len(Q)==32 and sv==sq==48
assert cv==9708393276562565 and cq==2296312521155201
assert cv-cq==4*3**32
nodes=0
def search(y,j,budget):
    global nodes
    nodes+=1
    if not j:return True
    for e in range(1,budget-j+2):
        v=2**e*y-1
        if v%3==0 and search((v//3)%3**(j-1),j-1,budget-e):return True
    return False
assert not search(cv*pow(2**48,-1,3**32)%3**32,32,47)
assert nodes==2189
for n in range(11):
    w=A*n+V; c,s=carry(w)
    x=((2**s-c)*pow(3**len(w),-1,2**(s+1)))%2**(s+1)
    y=(x+5)//2**n-1
    assert x>0 and y>0 and (x+5)%2**n==0
    def replay(x,w):
        for e in w:
            assert x>0 and x&1 and (3*x+1)&-(3*x+1)==2**e
            x=S(x)
        return x
    assert replay(x,w)==replay(y,(1,)*(2*n)+Q)
print('370 minimum-budget search:',nodes,'nodes; 11 exact rival replays')
