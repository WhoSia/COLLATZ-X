"""Exact modular potential and finite diagnostics for actual shortcut paths."""
from fractions import Fraction as F

M=27
P={1:0,2:1,4:0,5:0,7:0,8:1,10:0,11:1,13:2,14:0,16:0,17:2,19:0,20:3,22:1,23:0,25:0,26:3}

def edge(r,b):
    return ((3*r+1 if b else r)*14)%27

def U(x):
    return (3*x+1)//2 if x%2 else x//2

def main():
    edges=0
    for r in P:
        for b in (0,1):
            t=edge(r,b)
            assert t in P
            loop=int(r==26 and b==1)
            assert 2*b-1 <= P[t]-P[r]+2*int(r==20)+loop
            edges+=1
    assert edge(26,0)==13 and edge(13,0)==edge(13,1)==20
    assert F(10,3)**3*F(5,6)**20<1
    assert F(10,3)**5*F(5,6)**34<1
    assert F(5,3)**3<5 and F(5,3)**5<13
    # Independently count the maximal adjusted discrepancy on walks by DP.
    scores={r:0 for r in P}; walks=0
    for k in range(1,129):
        nxt={r:-10**9 for r in P}
        for r,v in scores.items():
            for b in (0,1):
                t=edge(r,b); w=2*b-1-2*int(r==20)-int(r==26 and b==1)
                nxt[t]=max(nxt[t],v+w); walks+=1
        assert max(nxt.values())<=3
        scores=nxt
    counts=[0,0]; max_clock=[0,0]; longest=[None,None]; loop_runs=0; steps=0; max_loops=0
    for n in range(4,100001):
        if n%3==0:continue
        ret=int(n%27==20); c=3+2*ret; cap=20+14*ret; scale=5+8*ret
        x=n;k=s=visits=loops=0; start_loop=None; closed_loop=False
        while True:
            b=x&1; y=U(x); assert y%27==edge(x%27,b)
            if y<n or y%27==20:break
            if x%27==26 and b:
                assert not closed_loop
                if start_loop is None:
                    start_loop=x; loop_runs+=1
                    assert k<cap and x<scale*n
                loops+=1
                assert 27*2**loops<=start_loop+1
            elif start_loop is not None:
                closed_loop=True
            visits+=x%27==20;s+=b;k+=1;x=y;steps+=1
            assert visits<=ret
            assert 2*s-k <= P[x%27]-P[n%27]+2*visits+loops
            if loops==0:assert k<cap
            else:
                assert k<=cap+( (scale*n+1)//27).bit_length()-1
            assert k<=cap+max(0,((scale*n+1)//27).bit_length()-1)
        counts[ret]+=1;max_loops=max(max_loops,loops)
        if k>max_clock[ret]:max_clock[ret]=k;longest[ret]=(n,x,k,loops)
    print(f'potential_edges={edges}; dp_edges={walks}; graph certificates pass')
    print(f'actual_starts={sum(counts)}; ordinary={counts[0]}; return20={counts[1]}; survival_steps={steps}; loop_runs={loop_runs}; max_loops={max_loops}')
    print(f'max_survival_clock={max_clock}; longest_examples={longest}')
    print('All exact assertions passed. No convergence or uniform fixed-depth hitting claim.')

if __name__=='__main__':main()
