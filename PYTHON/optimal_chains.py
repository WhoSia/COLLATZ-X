"""E95 finite diagnostics; no infinite orbit or uniform termination assertion."""
from fractions import Fraction
from collections import Counter
from optimal_prefix import U, optimal, better


def replay(n, k):
    x=n; odds=0; word=[]
    for _ in range(k):
        word.append(x&1); odds+=x&1; x=U(x)
    return x,odds,tuple(word)


def main():
    X=2*3**10
    best,stop,_,_=optimal(X,100000)
    roots=[x for x in range(1,X+1) if best[x][0]==0]
    # At most one selected incoming edge, and forward edges cannot branch.
    incoming={}; links=0; cut_outside=0
    for x in range(1,X+1):
        y=U(x)
        if y>X:cut_outside+=1;continue
        k,s,n=best[x]
        if best[y]==(k+1,s+(x&1),n):
            assert y not in incoming
            incoming[y]=x;links+=1
    for y,x in incoming.items():
        assert best[y][0]==best[x][0]+1
    counts=Counter(); larger=[]; common_checks=0
    for n in roots:
        x=n; k=s=0; seen=set()
        while True:
            assert x not in seen;seen.add(x)
            assert best[x]==(k,s,n)
            y=U(x);k+=1;s+=x&1
            if y>X:counts['outside']+=1;break
            j,t,m=best[y]
            if (j,t,m)==(k,s,n):x=y;continue
            assert better(j,t,m,(k,s,n))
            counts['first_loss']+=1
            # Exact original normalized affine value, not a guessed amplitude.
            Z=Fraction(2**k*y,3**s)
            rho=Fraction(2**j*3**s,2**k*3**t)
            assert m<=rho*Z<=Z
            assert y==replay(m,j)[0] and t==replay(m,j)[1]
            if m>n:
                counts['larger_rival']+=1
                assert Fraction(n,Z)<rho<1
                assert m-n<=Z-n
                # A larger competing source must split from the original
                # parity word within log_2(m-n) shared shortcut bits.
                u=replay(n,k)[2];v=replay(m,j)[2]
                p=0
                for a,b in zip(u,v):
                    if a!=b:break
                    p+=1
                assert (m-n)%2**p==0 and 2**p<=m-n
                common_checks+=1
                larger.append((n,m,y,k,s,j,t,p,str(rho),str(Z)))
            elif m<n:counts['smaller_rival']+=1
            else:counts['same_rival']+=1
            break
    print(f'X={X}; roots={len(roots)}; selected_edges_inside={links}; forward_edges_leaving_range={cut_outside}; maximum_certified_coefficient_stop={stop}')
    print('root_scan=',dict(counts),'; larger_rival_common_prefix_checks=',common_checks)
    print('examples_larger_rivals=',larger[:5])
    # Independent exact same-word transport controls. The two sources are
    # distinct but share an actual finite valuation word, by the cylinder law.
    word_checks=0
    for n in range(1,1000,2):
        x=n;A=0;vals=[]
        for r in range(1,11):
            z=3*x+1;a=(z&-z).bit_length()-1
            x=z>>a;A+=a;vals.append(a)
            m=n+2**(A+1);y=m
            for a0 in vals:
                z=3*y+1
                assert z&-z==2**a0
                y=z>>a0
            assert 2**A*(y-x)==3**r*(m-n)
            assert (m-n)%2**(A+1)==0
            word_checks+=1
    print(f'actual_common_valuation_word_checks={word_checks}')
    print('All assertions passed. Paths leaving the range are not classified at their later endpoints.')

if __name__=='__main__':main()
