from fractions import Fraction as F
from math import gcd
from hashlib import sha256

def log_interval(x,n=100):
    t=F(x-1,x+1)
    s=2*sum((t**(2*k+1)/(2*k+1) for k in range(n)),F(0))
    return s,s+2*t**(2*n+1)/((2*n+1)*(1-t*t))

def cf_interval(a,b):
    p0,p1,q0,q1=0,1,1,0
    while a.numerator//a.denominator==b.numerator//b.denominator:
        k=a.numerator//a.denominator
        p0,p1=p1,k*p1+p0;q0,q1=q1,k*q1+q0
        yield p1,q1
        a,b=1/(b-k),1/(a-k)

def max_total(r):
    # max M with L=12r+6+M, K=4r+2+M, 2^L>3^K
    lo,hi=0,1
    while 2**(12*r+6+hi)>3**(4*r+2+hi):lo,hi=hi,2*hi
    while hi-lo>1:
        m=(lo+hi)//2
        if 2**(12*r+6+m)>3**(4*r+2+m):lo=m
        else:hi=m
    return lo

def words(r):
    M=max_total(r); T=M-4
    assert r>0
    if not 9*r<=T<=10*r:return None
    ms=[(i+1)*T//r-i*T//r for i in range(r)]
    assert all(m in (9,10) for m in ms) and sum(ms)==T
    u=''.join('0000'+'1'*m+'00'+'011101' for m in ms)+'0000111100'
    v=''.join('0'+'1'*(m+3)+'01'+'000000' for m in ms)+'0'+'1'*7+'01'
    assert len(u)==len(v)==12*r+6+M
    return u,v,M

def numerator(w):
    B=0
    for i,b in enumerate(w):
        if b=='1': B=3*B+(1<<i)
    return B

def check(r):
    obj=words(r)
    if obj is None:return None
    u,v,M=obj; w=u+v; L=len(u); K=4*r+2+M; d=2**L-3**K; D=2**(2*L)-3**(2*K)
    assert d>0 and 2**(L+1)<3**(K+1) and u.count('1')==K-2 and v.count('1')==K+2
    runs=[len(s) for s in w.split('0') if s]
    assert runs.count(7)==1 and max(runs)<=13 and w[0]=='0'
    B=numerator(w); g=gcd(B,D);q=D//g;x=B//g; X=x; ys=[]
    for b in w:
        assert x%2==int(b) and x>0
        ys.append(x);num=3*x+q if b=='1' else x
        assert num%2==0;x=num//2
    assert x==X and len(set(ys))==2*L
    assert B%(2**L+3**K)==0
    h=2; z=-2
    for i,(a,b) in enumerate(zip(w,w[L:]+w[:L])):
        a,b=int(a),int(b)
        assert 3**max(h,0)*ys[(i+L)%(2*L)]-3**max(-h,0)*ys[i]==q*z
        assert abs(h)<=2 and 0<abs(z)<=2
        h1=h+a-b;e=a+max(-h1,0)-max(-h,0)
        num=3**e*z+b*3**max(h1,0)-a*3**max(-h1,0)
        assert num%2==0
        h,z=h1,num//2
    assert (h,z)==(2,-2)
    assert max(ys)<2**54*min(ys)
    n=max(1,(2*L-151)//5)
    # empirical complexity checks at several scales, no inference to general bound
    ww=w+w;checks=0
    for l in sorted({1,2,5,10,21,22,min(n,2*L),min(n+1,2*L)}):
        C=len({ww[j:j+l] for j in range(2*L)})
        assert C<=44*((l+20)//21+2)+2*(l+9)<=5*l+150
        checks+=1
        if 5*l+150<2*L:
            assert max(ys)-min(ys)>=2**l
    return L,q,F(min(ys),q),F(max(ys),q),checks

def main():
    lo2,hi2=log_interval(2);lo3,hi3=log_interval(3); lo,hi=lo3/hi2,hi3/lo2
    cap=10**13
    for p,q in cf_interval(lo,hi):
        if q>cap and cap*max(abs(F(p,q)-lo),abs(F(p,q)-hi))<F(1,2*q):break
    assert q>cap and gcd(p,q)==1
    assert cap*max(abs(F(p,q)-lo),abs(F(p,q)-hi))<F(1,2*q)
    # delta>1/(4q), H<2^54 * L/(3 delta)<2^56 cap q
    Hcap=2**56*cap*q
    ncap=Hcap.bit_length()-1
    # n=floor((2L-151)/5); n<=ncap gives 2L<5(ncap+1)+151
    Lcap=(5*(ncap+1)+150)//2
    print(f'approximation={p}/{q}; L_initial_cap={cap}; H_cap_bits={Hcap.bit_length()}; L_final_cap={Lcap}')
    pairs=valid=integer=sites=checks=0
    for r in range(1,Lcap//21+1):
        pairs+=1; res=check(r)
        if res is None:continue
        L,q,low,high,c=res
        if L>Lcap:continue
        valid+=1;integer+=q==1;sites+=2*L;checks+=c
    assert integer==0
    print(f'r_checked={pairs}; within_bound={valid}; integer={integer}; sites={sites}; complexity_checks={checks}')
    # separate rational-model diagnostics at larger r, including arbitrarily high-floor candidates
    count=sites=checks=0; best=None
    for r in range(1,151):
        res=check(r)
        if res is None:continue
        L,q,low,high,c=res;count+=1;sites+=2*L;checks+=c
        if best is None or low>best[0]:best=(low,r,L,q.bit_length(),high/low)
    print(f'controls={count}; sites={sites}; complexity_checks={checks}; best_r={best[1]}; period={2*best[2]}; min={float(best[0]):.8f}; q_bits={best[3]}; height_ratio={float(best[4]):.8f}')
if __name__=='__main__':main()
