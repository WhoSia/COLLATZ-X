"""Exact checks for E68-E71. No simulation of a divergent integer is claimed."""
from fractions import Fraction as F
from itertools import product


def odd_step(x):
    z = 3*x+1
    a = (abs(z.numerator) & -abs(z.numerator)).bit_length()-1
    assert z != 0 and z.denominator % 2
    return z/(2**a) if isinstance(z,F) else z//(2**a), a


def check_integers(limit=10001):
    prefix_checks = 0
    converged = 0
    for n in range(1,limit+1,2):
        x=n; A=0; s=0; D=F(0); E=F(0); R=F(1)
        while x != 1:
            assert s<1000
            old=x; x,a=odd_step(x)
            D += R/3
            E += (2**a-2)*R/3
            R *= F(2**a,3); A+=a; s+=1
            assert n+D==R*x
            assert D+R==1+E
            assert (n+D).numerator % (2**A)==0
            assert (n+D).numerator % (2**(A+1))!=0
            assert old>0 and x>0
            prefix_checks+=1
        # The analytic rational continuation at z=1/3 is NOT the real sum.
        # After reaching 1, a=2 forever, so F(z) has a geometric tail.
        assert 3*D + R/(1-F(4,3)) == -3*n
        converged+=1
    print('positive odd starts reaching 1:',converged)
    print('exact finite prefix identities:',prefix_checks)
    print('rational continuation values equal -3n:',converged)


def check_cycles(depth=8):
    total=expanding=0
    for r in range(1,depth+1):
        for word in product((1,2,3),repeat=r):
            A=0;B=0
            for a in word:
                B=3*B+2**A;A+=a
            q=F(B,2**A-3**r);x=q
            for a in word:
                x,b=odd_step(x);assert a==b
            assert x==q
            if 2**A<3**r:
                delta=F(B,3**r-2**A)
                assert q<0 and delta==-q and delta>=1
                expanding+=1
            total+=1
    print('periodic words replayed:',total)
    print('expanding words with identical real and 2-adic rational sums:',expanding)


def sparse_diagnostic(K=10):
    # a_i=2 at positive powers of 2 and 1 elsewhere.
    # The long all-one runs contradict the integer/rational height bound.
    A=0;D=F(0);E=F(0);R=F(1)
    for i in range(2**K):
        a=2 if i>0 and i&(i-1)==0 else 1
        D+=R/3;E+=(2**a-2)*R/3;R*=F(2**a,3);A+=a
        assert D+R==1+E
        assert 2**A<=2*(i+1)*2**(i+1)
    # Ratio 2^(h+1)/(3/2)^s grows without bound; exact growth witness.
    for k in range(2,K):
        s=2**k+1;h=2**k-1
        assert 2**(h+1+s)>3**s
    print('sparse word prefix identities:',2**K)
    print('sparse word: first checked gaps k=2..',K-1,sep='')
    print('sparse word is an analytic model, not an integer orbit')


if __name__=='__main__':
    check_integers();check_cycles();sparse_diagnostic()
