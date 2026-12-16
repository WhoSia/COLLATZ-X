"""Exact independent-clock affine intersection, and independent bounded replay."""
H=10
Q=2**H
M=(1,5,7,35)
PAIRS=((1,5),(1,7),(5,7),(1,35))

def states(x,h):
    v=[x]
    for _ in range(h):
        x=(3*x+1)//2 if x&1 else x//2
        v.append(x)
    return v

def affine(m,q,h):
    # T^t(m*q) = (a*q+b)/2^t on the whole cylinder.
    a,b,x=m,0,m*q
    out=[(a,b)]
    for t in range(h):
        if x&1:
            a,b,x=3*a,3*b+2**t,(3*x+1)//2
        else:
            x//=2
        out.append((a,b))
        assert a*q+b==2**(t+1)*x
        assert 0<=b<3**(t+1)
    return out

def run():
    solutions={p:set() for p in PAIRS}; checks=0
    for q in range(1,Q,2):
        a={m:affine(m,q,H) for m in M}
        for m,n in PAIRS:
            for i,(u,v) in enumerate(a[m]):
                for j,(s,t) in enumerate(a[n]):
                    d=min(i,j)
                    den=u*2**(j-d)-s*2**(i-d)
                    num=t*2**(i-d)-v*2**(j-d)
                    assert den!=0 and abs(num)<3**H
                    checks+=1
                    if num%den==0:
                        x=num//den
                        if x>0 and x%Q==q:
                            assert x<3**H
                            assert states(m*x,H)[i]==states(n*x,H)[j]
                            solutions[m,n].add(x)
    brute={p:set() for p in PAIRS}
    for x in range(1,3**H,2):
        v={m:set(states(m*x,H)) for m in M}
        for m,n in PAIRS:
            if v[m]&v[n]:brute[m,n].add(x)
    assert brute==solutions
    print('H=',H,'affine intersection checks=',checks,'brute odd starts=',(3**H)//2)
    for p,sol in solutions.items():
        print(p,'count=',len(sol),'max=',max(sol,default=0),'above cylinder period=',sum(x>=Q for x in sol))
    print('PASS: exact solution sets agree; no infinite convergence inference')
if __name__=='__main__':run()
