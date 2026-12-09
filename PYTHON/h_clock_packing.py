from fractions import Fraction as F
from functools import lru_cache
import json

@lru_cache(None)
def count(k):
    return 1 if k <= 0 else count(k-2)+count(k-3)

def crossing(k):
    # First B, then every word which first reaches total clock >= k.
    def rec(w,p,q,c):
        if p>=k:
            yield w,p,q,c
        else:
            yield from rec(w+'A',p+2,q*3,c*3)
            yield from rec(w+'B',p+3,q*9,c*9+2**p)
    yield from rec('B',3,9,1)

def step(z):
    if z%4==0: return 3*z//4,'A',2
    if z%8==7: return (9*z+1)//8,'B',3
    return None

def shell_candidates(k):
    found=set(); nwords=0
    for w,p,q,c in crossing(k):
        nwords+=1; M=2**p
        r=(-c*pow(q,-1,M))%M
        z=r+((2**k-r+M-1)//M)*M
        if z>=2**(k+1):continue
        x=z;s=0
        for letter in w:
            t=step(x);assert t is not None and t[1]==letter
            x,_,a=t;s+=a
        assert s==p and q*z+c==M*x and z not in found
        found.add(z)
    assert nwords==count(k-3)
    return found,nwords

def audit():
    # Independent direct clock-based scan for all shells through k=16.
    rows=[]; subtotal=F(0); words=0; actual=0
    for k in range(2,21):
        found,nwords=shell_candidates(k);words+=nwords;actual+=len(found)
        if k<=16:
            direct=set()
            for z in range((2**k//8)*8+7,2**(k+1),8):
                if z<2**k:continue
                x=z;p=0
                while p<k:
                    t=step(x)
                    if t is None:break
                    x,_,a=t;p+=a
                if p>=k:direct.add(z)
            assert direct==found
        subtotal+=sum((F(1,z) for z in found),F(0))
        rows.append(dict(k=k,words=nwords,candidates=len(found)))
    # Analytic tail from f(k-3) <= (3/4)(4/3)^k.
    tail=F(9,4)*F(2,3)**21
    exact_bound=subtotal+tail
    finite_bound=exact_bound+F(1,12)
    assert exact_bound<F(7,10) and finite_bound<F(47,60)
    assert exact_bound<F(8,25) and finite_bound<F(2,5)
    # Reproduce paper 319v1 survival floors, with first exit or eight B steps.
    floors=[None]*8; capped=0; max_steps=0
    for z in range(7,4000008,8):
        x=z;b=0
        for i in range(400):
            t=step(x)
            if t is None:break
            x,L,_=t
            if L=='B':
                b+=1
                if floors[b-1] is None:floors[b-1]=z
                if b==8:break
        else:capped+=1
        max_steps=max(max_steps,i+1)
    assert floors==[7,63,319,4095,6471,77671,262143,977215] and capped==0
    return dict(rows=rows,words=words,candidates=actual,weighted_prefix=float(subtotal),tail=float(tail),infinite_or_cycle_bound=float(exact_bound),finite_bound=float(finite_bound),log_correction_bound=float(finite_bound/9),floors=floors,capped=capped,starts=500001,max_steps_to_exit_or_8_B=max_steps)

if __name__=='__main__':print(json.dumps(audit(),indent=2))
