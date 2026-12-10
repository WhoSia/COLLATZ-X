"""Exact canonical mixed-scale tests. Not a universal Collatz solver."""
from fractions import Fraction


def decode(c, r):
    w = []
    p = 3**(r-1)
    for _ in range(r-1):
        d = c-p
        if d <= 0 or d % 2:
            return None
        e = (d & -d).bit_length()-1
        w.append(e)
        c = d >> e
        p //= 3
    return tuple(w) if c == 1 else None


def canonical(t, e, q):
    rows = []
    for u in range(3):
        for h in range(1, u+t+e):
            k = (h+1)//2
            j = 2*k-h
            a = 3*k-u
            if a < 1 or 3**j >= 2**a:
                continue
            r = h+t+1
            P = u+2*t
            c = 2**(P+2)+q*3**r-6*2**u*3**(t+1)
            w = decode(c, r)
            if w is not None and sum(w) < P+e:
                rows.append((a,j,w+(P+e-sum(w),)))
    return rows


def affine(w):
    A=C=0
    for e in w:
        C=3*C+2**A
        A+=e
    return len(w),A,C


def run(n,w):
    for e in w:
        v=3*n+1
        assert n>0 and n%2 and (v&-v)==2**e
        n=v>>e
    return n


def audit():
    assert canonical(1,5,5)==[(3,1,(3,3,1)),(4,1,(1,4,2,1,1))]
    assert canonical(1,5,7)==[(2,0,(4,2,1,1)),(1,0,(2,3,3,1))]
    assert not canonical(11,5,5) and not canonical(11,5,7)
    checks=0
    for q in (5,7):
        for a,j,v0 in canonical(1,5,q):
            k=(a+2)//3
            for m in (k+1,k+5,60):
                for e in (5,6,13):
                    w=(1,2)*m+(2,e)
                    r,A,C=affine(w)
                    v=((1,2) if q==5 else (2,1))*(m-k)+v0[:-1]+(v0[-1]+e-5,)
                    rr,B,D=affine(v)
                    assert rr==r-j and B==A-a
                    assert 5*3**r-q*3**rr*2**a+D*2**a==C
                    M=2**(A+1)
                    n0=(2**A-C)*pow(3**r,-1,M)%M
                    for lift in (0,1,7):
                        n=n0+lift*M
                        b=Fraction(3**j*(n+5),2**a)-q
                        assert b.denominator==1 and 0<b<n and b%2
                        assert run(n,w)==run(int(b),v)
                        checks+=1
    # Complete bounded parameter test, no arbitrary scale cutoff.
    tested=sum(u+11+5-1 for u in range(3))*2
    print('t=1,e=5: exact canonical certificates',canonical(1,5,5),canonical(1,5,7))
    print('t=11,e=5: no certificate, candidate (q,u,h) count',tested)
    print('positive exact replays',checks)
    for t in (1,11):
        m=1
        while 9**m*3**(t+1)<=8**m*4**t*32:
            m+=1
        print('first all-homogeneous-prefix-expanding m for t=',t,':',m)

if __name__=='__main__':audit()
