"""Independent carry enumeration of first proportional four-arm returns."""
from hashlib import sha256
from pathlib import Path


def decode(c, r):
    clock = 0
    for j in range(r-1, 0, -1):
        d = c - 3**j
        if d <= 0 or d % 2:
            return None
        a = (d & -d).bit_length()-1
        clock += a
        c = d >> a
    return clock if c == 1 else None


def enumerate_first(h):
    first = {}
    for S in range(1,h+1):
        hits=set()
        for mask in range(1 << (S-1)):
            # mask encodes proper cumulative valuation clocks.
            r=mask.bit_count()+1
            c=3**(r-1)
            j=r-2
            for i in range(1,S):
                if mask & (1 << (i-1)):
                    c += 3**j * 2**i
                    j -= 1
            a = decode(5*c,r)
            if a is None or a>=S: continue
            a = decode(7*c,r)
            if a is None or a>=S: continue
            a = decode(35*c,r)
            if a is None or a>=S: continue
            modulus=2**(S+1)
            q=((2**S-c)*pow(3**r,-1,modulus)) % modulus
            assert q%2
            assert q not in hits
            hits.add(q)
        first[S]={q for q in hits if not any(q%2**(t+1) in xs for t,xs in first.items())}
    return first


def run():
    first=enumerate_first(18)
    got={t:len(x) for t,x in first.items() if x}
    expected={12:1,13:1,14:1,15:1,16:2,17:3,18:3}
    assert got==expected,(got,expected)
    print('all proper clock subsets through 18:',2**18-1)
    print('first-return cylinder counts:',got)
    print('PASS: independent carry enumeration matches forward simulation')
    print('SHA256:',sha256(Path(__file__).read_bytes()).hexdigest())

if __name__=='__main__':
    run()
