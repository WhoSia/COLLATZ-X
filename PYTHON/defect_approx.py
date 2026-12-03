"""Exact finite checks for E86. No divergent integer orbit assumed."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def affine(w):
    A=B=0
    for a in w:
        B=3*B+2**A
        A+=a
    return A,B


def v_p(n,p):
    assert n!=0
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v


def abs_p(n,p):
    return F(1,p**v_p(n,p)) if n else F(0)


def actual_segment(w):
    A,B=affine(w)
    modulus=2**(A+1)
    x=((2**A-B)*pow(3**len(w),-1,modulus))%modulus+modulus
    xs=[x]; As=[0]
    for a in w:
        u=3*x+1
        assert v_p(u,2)==a
        x=u//2**a
        xs.append(x); As.append(As[-1]+a)
    return xs,As


def main():
    transport=product_checks=primitive_checks=truncation=0
    words=0
    for r in range(1,7):
        for w in product((1,2,3),repeat=r):
            A,B=affine(w); D=3**r-2**A
            if D<=0:continue
            target=F(B,D)
            assert target.denominator%2 and target.denominator%3
            words+=1
            for h in (1,2,3,5):
                # Include a nontrivial prefix to test the same fixed-amplitude identity
                prefix=(2,1,3,1)
                full=prefix+w*h
                xs,As=actual_segment(full)
                s=len(prefix); T=len(full)
                for tail in (F(3,2), F(7,3),target,target+1):
                    # Artificial finite terminal defect, not evidence of infinite divergence.
                    Phi=F(2**As[T],3**T)*(xs[T]+tail)
                    delta=Phi*F(3**s,2**As[s])-xs[s]
                    lam_inv=F(2**A,3**r)
                    assert delta-target==lam_inv**h*(tail-target)
                    transport+=1
                    for q in (target,F(1),F(7,5),F(4,9)):
                        a,b=q.numerator,q.denominator
                        X=b*3**s; Y=2**As[s]*(b*xs[s]+a)
                        assert X and Y and b%2==1
                        error=abs(delta-q)
                        assert abs(Phi*X-Y)==b*2**As[s]*error
                        prod=abs(X*(Phi*X-Y))*abs_p(X,2)*abs_p(Y,2)*abs_p(X,3)*abs_p(Y,3)
                        assert prod<=b*b*error
                        assert v_p(Y,2)-v_p(X,2)>=As[s]
                        product_checks+=1
                        g=gcd(X,Y); x,y=X//g,Y//g
                        reduced=abs(x*(Phi*x-y))*abs_p(x,2)*abs_p(y,2)*abs_p(x,3)*abs_p(y,3)
                        assert reduced<=prod
                        assert v_p(y,2)-v_p(x,2)==v_p(Y,2)-v_p(X,2)
                        primitive_checks+=1
                    # Ordinary finite truncation: exact odd denominator, no gain from the simple criterion.
                    At,Bt=affine(w*h); rr=F(Bt,3**(r*h))
                    assert rr.denominator==3**(r*h)
                    assert delta-rr==F(2**At,3**(r*h))*tail
                    assert rr.denominator**2*(delta-rr)>=(6**(r*h))
                    truncation+=1
    print(f'expanding_words={words}; repeated_transport_checks={transport}; product_checks={product_checks}; primitive_checks={primitive_checks}; truncation_checks={truncation}')
    print('All exact rational/integer assertions passed; terminal defects are finite artificial controls.')


if __name__=='__main__':main()
