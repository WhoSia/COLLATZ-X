from math import comb, gcd
from fractions import Fraction

def C(n): return n//2 if n%2==0 else 3*n+1
def U(n): return n//2 if n%2==0 else (3*n+1)//2

def pair(n,m,h):
    a=b=0
    for _ in range(h):
        a+=n%2; b+=m%2
        n,m=U(n),U(m)
    return n==m and a==b

def first(n,y,T):
    for j in range(T+1):
        if n==y: return j
        n=C(n)
    return None

def run():
    X,L,h=1048576,4096,8
    Q=2**h
    ys=(1,5,7,11)
    T=230
    times={y:[first(n,y,T) for n in range(X,X+L)] for y in ys}
    assert X//(2**(2*h))>max(ys)
    adj=[not pair(n,n+1,h) for n in range(X,X+L-1)]
    period=[not pair(n,n+1,h) for n in range(Q)]
    assert all(v==period[(X+i)%Q] for i,v in enumerate(adj))
    assert sum(adj)<=Fraction(L-1,Q)*sum(period)+Q
    pairchecks=success=labelchecks=blockchecks=monochrome=0
    apchecks=0
    for q in (1,3,5,7,9,15,32):
        for a in range(q):
            start=X+((a-X)%q); N=(X+L-start)//q
            if not N:continue
            for d in range(q):
                fails=sum(not pair(i,i+d,h) for i in range(Q))
                bad=0
                for i in range(start,start+N*q,q):
                    good=pair(i,i+d,h);pairchecks+=1;bad+=not good
                    if good:
                        success+=1
                        for y in ys:
                            assert times[y][i-X]==times[y][i+d-X];labelchecks+=1
                g=gcd(q,Q)
                assert bad<=N*min(Fraction(1),Fraction(g*fails,Q))+Q//g
                apchecks+=1
    for q in (2,3,5,8,16,32):
        for a in range(q):
            start=X+((a-X)%q); N=(X+L-start)//q
            badblocks=0
            for i in range(start,start+N*q,q):
                j=i-X;bad=any(adj[j:j+q-1]);badblocks+=bad;blockchecks+=1
                if not bad:
                    monochrome+=1
                    for y in ys: assert len(set(times[y][j:j+q]))==1
            assert badblocks<=sum(adj)
    # Count certificates with at most R odd steps (odd start, first hit 1).
    # For n<=X, total divisions A satisfies 2^A <= n*4^r.
    N=20000; K=N.bit_length()-1; R=5; counts=[0]*(R+1); checked=0
    forward=[set() for _ in range(R+1)]
    z=Fraction(2,3); w=Fraction(702,665); v=Fraction(6,5)
    assert (1+z*z)*z/(1-z**6)==w and z/(1-z*z)==v
    assert 3**5<2**8 and (1/z)**41*w**10<2**25
    for n in range(1,N+1,2):
        x=n;r=A=0
        while x!=1 and r<=R:
            x=3*x+1;val=(x&-x).bit_length()-1; A+=val;x>>=val;r+=1
        if x==1 and r<=R:
            assert 2**A<=n*4**r
            assert 2**A<=n*3**r*(r+1)
            forward[r].add((n,A))
            counts[r]+=1;checked+=1
    for r,cnt in enumerate(counts): assert cnt<=comb(K+2*r,r)
    # Independent reverse enumeration, allowing a nonunit only at the final leaf.
    def reverse(y, r, remaining):
        if r==0:
            yield y,0
            return
        for e in range(1,remaining-r+2):
            num=(y<<e)-1
            if num%3: continue
            n=num//3
            if n<=1 or (r>1 and n%3==0): continue
            for x,a in reverse(n,r-1,remaining-e): yield x,a+e
    for r in range(1,R+1):
        back={(n,A) for n,A in reverse(1,r,K+2*r) if n<=N}
        assert back==forward[r]
        assert sum((z**A for n,A in back),Fraction()) <= v*w**(r-1)
    for y in (1,2,4,5,7,8):
        for emax in (6,12,24):
            all_legal=Fraction(); unit_legal=Fraction()
            for e in range(1,emax+1):
                num=(y<<e)-1
                if num%3:continue
                all_legal+=z**e
                if num%9:unit_legal+=z**e
            assert all_legal<=v and unit_legal<=w
    print('pair checks',pairchecks,'successful pairs',success,'timed label checks',labelchecks,'AP discrepancy checks',apchecks)
    print('block checks',blockchecks,'synchronized blocks',monochrome,'failed adjacent edges',sum(adj),'period failures',sum(period))
    print('odd first-hit <=5 certificate counts',counts,'total',checked,'composition cap',sum(comb(K+2*r,r) for r in range(R+1)))
    print('reverse/forward equality at depths 1..5; 18 modular row controls; exact exponent inequality PASS')
if __name__=='__main__':run()
