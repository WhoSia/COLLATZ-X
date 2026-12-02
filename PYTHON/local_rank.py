"""Exact diagnostics for sliding-window multiplicative independence."""
from math import gcd, prod
from fractions import Fraction
from collections import Counter


def orbit(x, cap=128):
    xs=[x]; aa=[]; seen={x}
    for _ in range(cap):
        y=3*x+1; a=(y&-y).bit_length()-1; y >>= a
        if y in seen: break
        aa.append(a); xs.append(y); seen.add(y); x=y
    return xs,aa


def factor(x):
    out={}; p=3
    while p*p<=x:
        e=0
        while x%p==0:x//=p;e+=1
        if e:out[p]=e
        p+=2
    if x>1:out[x]=1
    return out


def rank(xs):
    fs=list(map(factor,xs)); ps=sorted(set().union(*fs))
    rows=[[Fraction(f.get(p,0)) for p in ps] for f in fs]
    r=0
    for j in range(len(ps)):
        k=next((i for i in range(r,len(rows)) if rows[i][j]),None)
        if k is None:continue
        rows[r],rows[k]=rows[k],rows[r]; pivot=rows[r][j]
        rows[r]=[v/pivot for v in rows[r]]
        for i in range(r+1,len(rows)):
            c=rows[i][j]
            if c:rows[i]=[v-c*w for v,w in zip(rows[i],rows[r])]
        r+=1
        if r==len(rows):break
    return r


def check(xs,aa):
    N=len(xs); assert N==len(aa)+1 and len(set(xs))==N
    assert 2**sum(aa)*xs[-1]<=4**(N-1)*xs[0]
    pairs=windows=certs=rankchecks=countchecks=0
    # Check all affine numerators from a recurrence, independent of gcd formula.
    for i in range(N-1):
        B=A=0
        for j in range(i+1,min(i+10,N)):
            B=3*B+2**A; A+=aa[j-1]; d=j-i
            assert 2**A*xs[j]==3**d*xs[i]+B
            assert B<3**d*2**(A-d)
            assert B%gcd(xs[i],xs[j])==0
            pairs+=1
    for L in range(1,min(8,N-1)+1):
        base=3**(L*(L+1)//2); ceillog=(base-1).bit_length()
        for i in range(N-L):
            w=xs[i:i+L+1]; E=sum(aa[i:i+L])-L
            cap=base*2**(L*E)
            for j,x in enumerate(w):
                G=prod(gcd(x,y) for k,y in enumerate(w) if k!=j)
                assert G<cap
            windows+=1
            if min(w)>=cap:
                certs+=1
                if max(w)<10**9:
                    assert rank(w)==L+1;rankchecks+=1
        # Exact finite exceptional-count bound, for all useful height thresholds.
        for h in (ceillog,ceillog+L,ceillog+2*L,ceillog+4*L):
            b=(h-ceillog)//L
            bad=sum(min(xs[i:i+L+1])<2**h or sum(aa[i:i+L])-L>b for i in range(N-L))
            low=sum(x<2**h for x in xs)
            bound=min(N-L,(L+1)*low+L*sum(a-1 for a in aa)//(b+1))
            assert bad<=bound;countchecks+=1
    return pairs,windows,certs,rankchecks,countchecks


def main():
    totals=Counter(); cases=0
    for x in list(range(3,1002,2))+[2**k-1 for k in range(8,65)]:
        xs,aa=orbit(x)
        out=check(xs,aa)
        totals.update(dict(zip(('affine_pair_checks','window_gcd_checks','certified_windows','exact_rank_checks','exception_count_checks'),out)))
        cases+=1
    print('distinct_prefixes=',cases)
    for k,v in totals.items():print(f'{k}={v}')
    print('All assertions passed. No divergent orbit assumed in finite diagnostics.')

if __name__=='__main__':main()
