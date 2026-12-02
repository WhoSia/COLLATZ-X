from fractions import Fraction as F
from math import gcd
from functools import lru_cache

N = 2**71
CAP = 10**12
P,Q = 8573543875303,5409303924479

@lru_cache(maxsize=None)
def log_interval(x,n=100):
    t=F(x-1,x+1)
    lo=2*sum((t**(2*j+1)/(2*j+1) for j in range(n)),F(0))
    return lo,lo+2*t**(2*n+1)/((2*n+1)*(1-t*t))

def candidates(N,D,cap=CAP,p=P,q=Q):
    l2,u2=log_interval(2);l3,u3=log_interval(3)
    alo,ahi=l3/u2,u3/l2
    err=max(abs(F(p,q)-alo),abs(F(p,q)-ahi))
    assert gcd(p,q)==1 and cap<q
    # k log2-s log3 = R-log(y/x) in [-D/N,(D+s/3)/N].
    # hence e=Qk-Ps lies inside an explicit finite interval.
    J=int(q*(F(D,N)+F(cap,3*N))/l2+q*cap*err)+1
    inv=pow(p,-1,q);out=[];lattice=0
    for e in range(-J,J+1):
        s=(-e*inv)%q
        if s>cap:continue
        k=(p*s+e)//q
        if not k>=max(1,s):continue
        assert q*k-p*s==e
        lattice+=1
        lo=k*l2-s*u3; hi=k*u2-s*l3
        if hi < -F(D,N) or lo > F(D,N)+F(s,3*N):continue
        out.append((s,k,e,lo,hi))
    out.sort()
    return J,lattice,out

def main():
    for D in (0,1,2**10,2**20,2**30,2**40):
        J,lattice,out=candidates(N,D)
        print(f'D={D} determinant_cap={J} lattice_pairs={lattice} retained={len(out)}')
        if out:
            s,k,e,lo,hi=out[0]
            print(f'  first_odd_count={s} first_shortcut_length={k} det={e} gap={float(lo):.12g}')
            assert lo>0 or hi<0
            assert k==min(t[1] for t in out)
            assert k<CAP # s>CAP implies k>CAP, cannot lower minimum
    # Independent direct enumeration of k,s on small synthetic ranges.
    l2,u2=log_interval(2);l3,u3=log_interval(3);cases=0
    for N0 in (2,8,32,128,1024,4096):
        for D0 in (0,1,5,20):
            for cap in (10,25,50):
                p,q=485,306 # small reduced convergent, denominator > cap
                J,count,out=candidates(N0,D0,cap,p,q)
                brute=[]
                # alpha<2, log(2)>1/2: any eligible k<=2s+2(D+s/3)/N.
                kmax=2*cap+int(2*(F(D0,N0)+F(cap,3*N0)))+2
                for s in range(cap+1):
                    for k in range(max(1,s),kmax+1):
                        lo=k*l2-s*u3;hi=k*u2-s*l3
                        if hi>=-F(D0,N0) and lo<=F(D0,N0)+F(s,3*N0):
                            brute.append((s,k,q*k-p*s,lo,hi))
                assert out==sorted(brute)
                cases+=1
    print('independent_small_lattice_cases=',cases)
    # Verify necessary intervals on actual finite segments (cycles allowed).
    checks=0
    for N0 in (1,2,4,8,16,32,128,1024,4096):
        for D0 in (0,1,5,20,100):
            for x0 in range(N0,N0+64):
                x=x0;s=0
                for k in range(1,41):
                    if x%2:s+=1;x=(3*x+1)//2
                    else:x//=2
                    if x<N0:break
                    if abs(x-x0)>D0:continue
                    lo=k*l2-s*u3;hi=k*u2-s*l3
                    assert hi>=-F(D0,N0) and lo<=F(D0,N0)+F(s,3*N0)
                    checks+=1
    print('actual_segment_interval_checks=',checks)
if __name__=='__main__':main()
