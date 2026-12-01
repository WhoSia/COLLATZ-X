"""Exact checks for weighted canonical-defect windows; no cycle existence claim."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import gcd


def profile_counts(beta):
    # keys (height, number of positive sites); counts exact profiles
    states = {(0,0): 1}
    for b in beta:
        nxt = defaultdict(int)
        for (h,t),v in states.items():
            for k in range(h+b):
                nxt[k,t+int(k>0)] += v
        states = nxt
    return states


def brute_profiles(beta):
    def visit(i,h,t):
        if i==len(beta):
            yield (h,t)
        else:
            for k in range(h+beta[i]):
                yield from visit(i+1,k,t+int(k>0))
    out=defaultdict(int)
    for ht in visit(0,0,0): out[ht]+=1
    return dict(out)


def numerator(w):
    b=s=0
    for a in w:
        b=3*b+(1<<s);s+=a
    return b


def primitive(w):
    return all(w!=w[:j]*(len(w)//j) for j in range(1,len(w)) if len(w)%j==0)


def main():
    zs=[Fraction(1,32),Fraction(1,8),Fraction(1,3),Fraction(1,2)]
    checks=brute=0
    for L in range(11):
        for beta in product((1,2),repeat=L):
            states=profile_counts(beta)
            if L<=6:
                assert dict(states)==brute_profiles(beta);brute+=1
            for z in zs:
                F=sum(v*z**t*2**h for (h,t),v in states.items())
                assert F<=(1+2*z)**beta.count(2)
                checks+=1
    cycles=windows=capacity=crt=0
    # Rational-cycle controls: not hypothetical integer cycles. Reduced denominator q
    # scales the states to actual integer numerators, so the capacity uses qH.
    for p in range(2,8):
        for w in product((1,2,3),repeat=p):
            A=sum(w);D=2**A-3**p
            if D<=0 or A>=2*p or not primitive(w):continue
            H=[0]
            for a in w:H.append(H[-1]+p*a-A)
            j=max(range(p),key=H.__getitem__)
            w=w[j:]+w[:j];C=[0]
            for a in w:C.append(C[-1]+a)
            d=[i*A//p-C[i] for i in range(p)]
            assert min(d)==0
            B=[numerator(w[i:]+w[:i]) for i in range(p)]
            g=gcd(D,B[0]);q=D//g;Y=[v//g for v in B]
            assert all(v%g==0 for v in B) and len(set(Y))==p
            assert all(v%2 for v in Y)
            clean=[i for i in range(p) if d[i]==0]
            # exact clean-height bound; use actual maximum in finite tests
            H0=max(Y[i] for i in clean)+1
            cycles+=1
            for L in (1,2,3,p,p+1):
                groups=defaultdict(list)
                for i in clean:
                    beta=tuple(((i+j+1)*A//p)-((i+j)*A//p) for j in range(L))
                    profile=tuple(d[(i+j)%p] for j in range(1,L+1))
                    assert all(0<=v<=h+b-1 for v,h,b in zip(profile,(0,)+profile,beta))
                    actual=tuple(w[(i+j)%p] for j in range(L))
                    assert actual==tuple(b+h-v for b,h,v in zip(beta,(0,)+profile,profile))
                    groups[actual].append(Y[i]);windows+=1
                for a,ys in groups.items():
                    mod=2**(sum(a)+1)
                    assert all((y-ys[0])%mod==0 for y in ys);crt+=1
                for R in (0,L//3,L):
                    N=sum(sum(d[(i+j)%p]>0 for j in range(1,L+1))<=R for i in clean)
                    assert N>=p-sum(x>0 for x in d)-Fraction(L*sum(x>0 for x in d),R+1)
                    # use z=1/3 for exact rational bound
                    z=Fraction(1,3);s=(L*(A-p)+p-1)//p
                    F=(L+1)*(1+Fraction(H0,3**L))*z**(-R)*(1+2*z)**s
                    assert N<=F;capacity+=1
    print(f'weighted_dp_checks={checks}; brute_profile_tables={brute}')
    print(f'primitive_rational_word_controls={cycles}; clean_windows={windows}; congruence_groups={crt}; finite_capacity_checks={capacity}')
    # Every control has a rational periodic word; rotations may repeat a cycle across controls.

if __name__=='__main__':main()
