"""Same endpoint, inverse path length at most k (E37). Exact tail sieve."""
from collections import defaultdict
import argparse
from cross_count import u, inverse


def critical_gap(s,t):
    if t>s:return 0
    if t==s:return 1
    return (3**(s-t)).bit_length()


def symbolic(depth):
    p=[3**i for i in range(depth+1)]
    first=[{} for _ in p]
    first[0][0]=0
    states=[(0,0,True)]
    for k in range(1,depth+1):
        states=[(s+b,3*B+2**(k-1) if b else B,live and p[s+b]>=2**k)
                for s,B,live in states for b in (0,1)]
        inv2=[pow(2**k,-1,p[t]) if t else 0 for t in range(k+1)]
        mx=[{} for _ in range(k+1)]
        for t,B,_ in states:
            r=B*inv2[t]%p[t]
            first[t].setdefault(r,k)
            mx[t][r]=max(B,mx[t].get(r,-1))
        grouped=defaultdict(list)
        for s,B,live in states:
            if live: grouped[s].append(B)
        base=equal=surv=0
        for s,bs in grouped.items():
            base+=len(bs)
            # For t>s any inverse path of length <=k strictly decreases the slope.
            covered={}
            for t in range(k,s,-1):
                for r in first[t]: covered[r]=p[k-t]
                parents=defaultdict(int)
                for r,c in covered.items():parents[r%p[t-1]]+=c
                covered=parents
            for B in bs:
                r=B*inv2[s]%p[s]
                if B!=mx[s][r]:continue
                equal+=1
                # For t<=s, the endpoint residue is fixed. Check shortest inverse word.
                if any((l:=first[t].get(r%p[t])) is not None and l<=k-critical_gap(s,t) for t in range(s+1)):continue
                surv+=p[k]-covered.get(r,0)*p[s]
        yield k,base*p[k],equal*p[k],surv,6**k


def direct(k):
    M=6**k;base=surv=0
    for n in range(M,2*M):
        x=n;s=0;live=True
        for j in range(1,k+1):
            s+=x%2;x=u(x);live=live and 3**s>=2**j
        if not live:continue
        base+=1
        # All inverse depths <=k, without affine assumptions.
        v={x};best=x
        for _ in range(k):
            v={z for y in v for z in ((2*y,(2*y-1)//3) if y%3==2 else (2*y,))}
            best=min(best,min(v))
        if best>=n:surv+=1
    return base,surv

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--depth',type=int,default=18);p.add_argument('--direct',type=int,default=6);a=p.parse_args()
    print('depth,coefficient_count,equal_count,variable_count,modulus')
    for row in symbolic(a.depth):
        if row[0]<=a.direct:assert direct(row[0])==(row[1],row[3]),(row,direct(row[0]))
        print(*row,sep=',',flush=True)
