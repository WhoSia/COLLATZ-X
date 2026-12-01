from fractions import Fraction as F
from math import gcd

def log_interval(x, n=100):
    t=F(x-1,x+1)
    s=2*sum((t**(2*k+1)/ (2*k+1) for k in range(n)),F(0))
    tail=2*t**(2*n+1)/((2*n+1)*(1-t*t))
    return s,s+tail

def cf_interval(a,b):
    p0,p1,q0,q1=0,1,1,0
    while a.numerator//a.denominator == b.numerator//b.denominator:
        k=a.numerator//a.denominator
        p0,p1=p1,k*p1+p0
        q0,q1=q1,k*q1+q0
        yield p1,q1
        a,b=1/(b-k),1/(a-k)

def numerator(w):
    B=0
    for i,b in enumerate(w):
        if b=='1': B=3*B+2**i
    return B

def main():
    lo2,hi2=log_interval(2);lo3,hi3=log_interval(3)
    assert lo2>F(1,2) and hi2<1 and hi3<2
    lo,hi=lo3/hi2,hi3/lo2
    cap=4*10**12
    for p,q in cf_interval(lo,hi):
        if q>cap:break
    err=max(abs(F(p,q)-lo),abs(F(p,q)-hi))
    assert gcd(p,q)==1 and q>cap and cap*err< F(1,2*q)
    # delta=ell log 2-K log 3 >1/(4q); integer assumption gives delta<3*2^-m.
    # therefore 2^m <12q
    mmax=(12*q-1).bit_length()-1
    # check exact integer relation (12q can be non-power, both integers).
    assert 2**mmax<12*q<=2**(mmax+1)
    print(f'certified approximation p/q={p}/{q}; denominator cap={cap}; m<= {mmax}')
    candidates=0;minq=None;worst=None;integer=0; tested=positive=0; full_integer=0
    for m in range(4,mmax+1):
        for r in range((m-3)//4+1):
            if not m>4*r+2:continue
            tested+=1
            L,K=12*r+6+m,4*r+2+m
            d=2**L-3**K
            if d<=0:continue
            positive+=1
            u=('000000011101')*r+'0000'+'1'*m+'00'
            v=('011101000000')*r+'0'+'1'*(m+3)+'01'
            w=u+v
            D=2**(2*L)-3**(2*K)
            b=numerator(w)
            qred=D//gcd(b,D)
            # second exact expression for X+1 at long odd run
            X=F(b,D)
            for bit in u[:12*r+4]:X=(3*X+1)/2 if bit=='1' else X/2
            T=2**(12*r+6)-3**(4*r+2)
            assert X+1==F(2**m*63*T,55*d)
            assert X.denominator==qred
            full_integer+=qred==1
            # necessary small epsilon after independent full denominator check
            if 3*d*(2**m-1)>=4*2**L:continue
            candidates+=1
            integer+=qred==1
            if minq is None or qred<minq:minq=qred;worst=(r,m)
            print(f'candidate r={r}, m={m}, L={L}, K={K}, q={qred}')
    print(f'parameter_pairs={tested}; positive_denominators={positive}; full_integer={full_integer}')
    print(f'candidates={candidates}; integer={integer}; min_q={minq}; witness={worst}')
    assert integer==full_integer==0 and candidates==0

if __name__=='__main__':main()
