"""All-clock census of unequal-clock fixed-shift equal-depth mergers.
Completeness uses the proved cumulative-clock gap and landing bound.
"""
from itertools import combinations
from collections import defaultdict
import json
from time import perf_counter


def forward(n,k):
    a=0;word=[];path=[n]
    for _ in range(k):
        x=3*n+1;e=(x&-x).bit_length()-1
        n=x>>e;a+=e;word.append(e);path.append(n)
    return n,a,word,path


def cap(k,d):
    T=(2*k-1)*(3**(2*k)*(d+1)).bit_length()
    Y=((d+2)*3**k-1)//2**k
    return T,Y


def census(k,ds):
    ds=sorted(ds);bounds={d:cap(k,d) for d in ds}
    T,Y=cap(k,max(ds));assert all(t<=T and y<=Y for t,y in bounds.values())
    cache={};answers={d:{} for d in ds};nodes=0;leaves=0
    def visit(y,x,depth,total):
        nonlocal nodes,leaves
        nodes+=1
        if depth==k:
            leaves+=1
            for d in ds:
                tmax,ymax=bounds[d]
                if total>tmax or y>ymax:continue
                for z in (x-d,x+d):
                    if z<1:continue
                    key=(z,k)
                    if key not in cache:cache[key]=forward(z,k)
                    w,b,_,_=cache[key]
                    if w!=y or b==total:continue
                    n=min(x,z)
                    if n in answers[d]:continue
                    left=forward(n,k);right=forward(n+d,k)
                    assert left[0]==right[0]==y and left[1]!=right[1]
                    assert min(left[1],right[1])<=tmax
                    answers[d][n]={'n':n,'y':y,'A':left[1],'B':right[1],'a':left[2],'b':right[2],'left':left[3],'right':right[3]}
            return
        if x%3==0:return
        lo=2 if x%3==1 else 1
        for e in range(lo,T-total-(k-depth-1)+1,2):
            v=((x<<e)-1)//3
            assert v>0 and v%2 and ((x<<e)-1)%3==0
            visit(y,v,depth+1,total+e)
    for y in range(1,Y+1,2):visit(y,y,0,0)
    # independent small-source scan as a regression; not the completeness proof.
    for d in ds:
        for n in range(1,20001,2):
            a=forward(n,k);b=forward(n+d,k)
            if a[0]==b[0] and a[1]!=b[1]:assert n in answers[d]
        assert all(forward(n,k)[0]==forward(n+d,k)[0] for n in answers[d])
    rows={str(d):sorted(answers[d].values(),key=lambda r:r['n']) for d in ds}
    return {'k':k,'global_clock_cap':T,'global_landing_cap':Y,'nodes':nodes,'leaves':leaves,'count':sum(map(len,rows.values())),'rows':rows}


def main():
    ds=list(range(2,32,2));result=[census(k,ds) for k in (1,2,3)]
    for r in result:
        pairs=[(int(d),v) for d,vs in r['rows'].items() for v in vs]
        lower=[(d,v) for d,v in pairs if v['B']<v['A']]
        m=max(pairs,key=lambda t:t[1]['n']/t[0])
        print('k',r['k'],'nodes',r['nodes'],'leaves',r['leaves'],'pairs',r['count'],'B<A',len(lower),'max_ratio',m,flush=True)
        if lower:print('first B<A',lower[0],flush=True)
    with open('fixed_horizon_census.json','w') as f:json.dump(result,f,indent=2)

if __name__=='__main__':main()
