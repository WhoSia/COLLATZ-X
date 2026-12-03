from itertools import product
from hashlib import sha256

BLOCKS = ((1,1,1,2,2,2),(1,1,2,1,2,2),
          (1,1,2,2,1,2),(1,2,1,1,2,2))

def marker(i):
    return i.bit_count() % 2

def encode(data):
    return tuple(a for i,b in enumerate(data) for a in BLOCKS[2*marker(i)+b])

def affine(w):
    A=B=0
    for a in w:
        B=3*B+2**A; A+=a
    return A,B

def main():
    for block in BLOCKS:
        assert len(block)==6 and sum(block)==9
        for j in range(1,7):
            assert 2*sum(block[:j])<=3*j
    data=tuple(b for k in range(1,10) for w in product((0,1),repeat=k) for b in w)
    word=encode(data)
    for k in range(1,10):
        seen={tuple(data[j:j+k]) for j in range(len(data)-k+1)}
        assert len(seen)==2**k
        encoded={word[6*j:6*(j+k)] for j in range(len(data)-k+1)}
        assert len(encoded)>=2**k
        print(f'k={k} aligned_factors={len(encoded)} lower={2**k}')
    # Actual integer cylinders: not a single infinite orbit.
    cases=steps=0
    for m in range(1,129):
        w=word[:6*m]; A,B=affine(w); M=2**(A+1)
        n=((2**A-B)*pow(3**len(w),-1,M))%M+M
        assert M<=n<2*M
        x=n; cost=0
        for j,a in enumerate(w,1):
            z=3*x+1; assert (z&-z)==2**a
            x=z//2**a; cost+=a
            assert 2**cost<3**j and x>n
            steps+=1
        assert 2**A*x==3**len(w)*n+B
        cases+=1
    # Verify absence of exponent-23 powers on a finite prefix independently.
    short=word[:6*256]; tests=0
    for p in range(1,len(short)//23+1):
        for j in range(len(short)-23*p+1):
            assert short[j:j+22*p]!=short[j+p:j+23*p]
            tests+=1
    print(f'cylinders={cases} replay_steps={steps} finite_power_checks={tests}')
    print('All exact assertions passed. Infinite power bound uses the Thue-Morse cube-free theorem.')

if __name__=='__main__':main()
