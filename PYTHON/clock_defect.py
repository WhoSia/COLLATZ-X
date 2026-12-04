"""Exact diagnostics for the terminating-clock invariant; no convergence claim."""

def step(x):
    return (3*x+1)//2 if x&1 else x//2


def path(n, k):
    x=n; s=B=0
    for j in range(k):
        if x&1:
            s+=1; B=3*B+2**j
        x=step(x)
    assert (1<<k)*x==3**s*n+B
    assert (1<<k)*x<=4**s*n
    return x,s,B


def first_one(n,cap=10000):
    x=n; s=0
    for k in range(cap+1):
        if x==1:
            assert (1<<k)<=4**s*n
            return k,s
        s+=x&1; x=step(x)
    raise RuntimeError(f'uncertified source {n}')


def eta(k,s):return k-2*s


def align(a,b,u,v,ka,sa,kb,sb):
    # Slope of b as a function of a is 2^u*3^v (here integer).
    if eta(kb,sb)-eta(ka,sa)!=u+2*v:return None
    d=v-(sa-sb)
    i=max(d,0);j=max(-d,0)
    k,l=ka+2*i,kb+2*j
    xa,s,A=path(a,k);xb,t,B=path(b,l)
    assert xa==xb==1 and l-k==u and s-t==v
    # Check the actual affine expressions on an entire common cylinder.
    M=1<<max(k,l)
    aa=a+M;bb=b+2**u*3**v*M
    assert path(aa,k)==(xa+3**s*(M>>k),s,A)
    assert path(bb,l)==(xb+3**t*((2**u*3**v*M)>>l),t,B)
    assert path(aa,k)[0]==path(bb,l)[0]
    return k,l


def main():
    totals={}
    for mode in ('tripling','affine'):
        tested=matched=0;first_non=None
        for a in range(1,4097):
            if mode=='tripling':
                if a%4!=1 and a%16!=3:continue
                b,u,v=3*a,0,1
            else:
                if a%3!=1 and a%9!=2:continue
                b,u,v=6*a-1,1,1
            ka,sa=first_one(a);kb,sb=first_one(b)
            result=align(a,b,u,v,ka,sa,kb,sb)
            tested+=1;matched+=result is not None
            if result is None and first_non is None:first_non=(a,b,eta(ka,sa),eta(kb,sb))
        totals[mode]=(tested,matched,first_non)
    print('finite exact characterization',totals)
    counts=[0,0];actual=[0,0];max_gap=[0,0]
    for h in range(3,257):
        for typ in (0,1):
            if typ==0 and h%2==0:q=(2**h-1)//3; delay=0
            elif typ==1 and h%6==3:q=(2**(h+2)-5)//9; delay=2
            else:continue
            assert q%4==1 if typ==0 else q%16==3
            k,s=first_one(q);assert eta(k,s)==h-2
            x,t,_=path(3*q,delay+h)
            assert x==3**h-1 and t==h+delay//2
            D=2*h-(x.bit_length()-1);assert D>0
            counts[typ]+=1
            # Only replay the whole target path for a small finite control set.
            if h<=24:
                l,t=first_one(3*q)
                gap=2-(eta(l,t)-eta(k,s));assert gap>=D
                assert align(q,3*q,0,1,k,s,l,t) is None
                actual[typ]+=1;max_gap[typ]=max(max_gap[typ],gap)
    print('explicit prefix controls',counts,'full finite joins to 1',actual,'maximum observed defects',max_gap)
    print('All exact assertions passed; no claim of convergence for the infinite families.')

if __name__=='__main__':main()
