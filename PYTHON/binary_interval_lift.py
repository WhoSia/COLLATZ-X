from fractions import Fraction as F
from interval_residue_transport import constants,route,replay

def fixed_word(a,K):
    x=a;A=C=r=0
    while r==0 or A+1<K:
        v=3*x+1;e=(v&-v).bit_length()-1
        C=3*C+2**A;A+=e;r+=1;x=v>>e
    return r,A,C

def audit():
    delta=F(1,5);checks=0
    for K in range(1,6):
        for a in range(1,2**K,2):
            d,A,B=fixed_word(a,K)
            s=1
            _,_,M,C,_=constants(delta/2,d+s)
            X=2**A*C*(M+12)
            Y=(3**d*X+B+2**A-1)//2**A
            assert (1+delta/2)*Y <= (3**d*(1+delta)*X+B)/2**A
            for r in range(3):
                modulus=3**(d+s)
                c=((3**d*r+B)*pow(2**A,-1,modulus))%modulus
                for x in range(M,M+12):
                    if x%3==0:continue
                    y,f,k,_=route(x,Y,delta/2,d+s,c)
                    N,rem=divmod(2**A*y-B,3**d)
                    assert rem==0 and N%2 and N%2**K==a and N%3==r
                    assert X<=N<=(1+delta)*X
                    assert replay(N,A)==y and replay(N,A+f+k)==x
                    checks+=1
    print('binary and ternary cylinder replays:',checks)
if __name__=='__main__':audit()
