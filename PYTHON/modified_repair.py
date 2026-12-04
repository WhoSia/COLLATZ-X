"""Exact checks for the modified Collatz map and finite repair identities."""
from collections import Counter

P = (6,4,6,2,6,4,3,0,6,4,6,2,6,4,3,0)

def U(x):
    return (3*x+1)//2 if x%2 else x//2

def V(x):
    return (3*x+1)//2 if x%2 and x%16 not in (9,15) else (x+1)//2

def forms(r, d, half=False):
    a,b,k = (1,1,1) if half else (1,0,0)
    out = set()
    while k <= d:
        out.add((a,b,k))
        if k == d:
            break
        if ((a*r+b)//2**k)%2:
            a,b = 3*a,3*b+2**k
        k += 1
    return out

def main():
    for r in range(16):
        b = int(r%2==1 and r not in (9,15))
        t = V(r)%16
        for y in (t,(t+8)%16):
            assert 5*b-3 <= P[y]-P[r]
    assert 3**306*101**500 < 2**500*100**500
    clocks=[]
    for n in range(1,100):
        x=n;k=0
        while x!=1:
            x=V(x);k+=1
            assert k<1000
        clocks.append(k)
    print('potential_edges=32; contraction_exact=True; base=99; max_base_steps='+str(max(clocks)))
    for d in range(4,17):
        counts=Counter()
        for r in range(1,2**d,2):
            if r%16 not in (9,15):
                continue
            good=bool(forms(r,d)&forms(r,d,True))
            counts[r%16,good]+=1
        if d in (4,10,16):
            print('depth',d,'counts',sorted(counts.items()))
    for r,d,form in [(473,10,(81,599,10)),(943,16,(729,33449,16))]:
        assert form in forms(r,d)&forms(r,d,True)
        a,b,k=form
        for t in range(100):
            n=r+2**d*t;x=n;y=(n+1)//2
            for _ in range(d):x=U(x)
            for _ in range(d-1):y=U(y)
            assert x==y==(a*n+b)//2**k
    print('affine_repair_controls=200')
    for d in range(6,129):
        for offset in (1,7):
            x=2**d-offset;y=(x+1)//2
            left=set();right=set()
            for _ in range(d-4):
                left.add(x%16);right.add(y%16)
                x,y=U(x),U(y)
            assert left.isdisjoint(right)
    print('negative_shadow_controls=246; all passed')

if __name__=='__main__':main()
