"""Exact multiplicative phase-net controls for four-arm localization."""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path


def normalize(d, H):
    den = 81**d
    t = (den.bit_length()-1)//H
    while (1 << (H*t)) < den:
        t += 1
    return Fraction(1 << (H*t), den)


def gap_certificate(H, D):
    pts = sorted(normalize(d,H) for d in range(D+1))
    Q = 1 << H
    assert pts[0] == 1 and pts[-1] < Q
    return max([b/a for a,b in zip(pts,pts[1:])] + [Q/pts[-1]])


def run():
    for H,delta in [(54,Fraction(1)),(162,Fraction(1)),(162,Fraction(1,2))]:
        D=1
        while D<=16384:
            gap=gap_certificate(H,D)
            if gap<1+delta/4:
                print(f'H={H}, delta={delta}: D={D}, gap={float(gap):.9f} (exact bound checked)')
                break
            D*=2
        else:
            raise AssertionError('cap exhausted')
    print('SHA256:',sha256(Path(__file__).read_bytes()).hexdigest())


if __name__=='__main__':
    run()
