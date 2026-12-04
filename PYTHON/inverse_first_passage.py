"""First-contracting inverse words: certified union bound, not orbit statistics."""
from fractions import Fraction
from itertools import combinations


def first_hit_counts(n):
    cap = (3**n).bit_length()-1
    prev = [1]+[0]*cap
    hits = []
    for r in range(1,n+1):
        nxt = [0]*(cap+1)
        acc = 0
        for c in range(1,cap+1):
            acc += prev[c-1]
            nxt[c] = acc
        cut = (3**r).bit_length()-1
        hits.append(sum(nxt[:cut+1]))
        nxt[:cut+1] = [0]*(cut+1)
        prev = nxt
    return hits


def first_words(r):
    cap = (3**r).bit_length()-1
    for cost in range(r,cap+1):
        for cuts in combinations(range(1,cost),r-1):
            if any(2**c < 3**j for j,c in enumerate(cuts,1)):
                continue
            bounds = (0,)+cuts+(cost,)
            yield tuple(b-a for a,b in zip(bounds,bounds[1:]))


def residue(word):
    # Inverse chronological order. 3^r*x = 2^cost*y - D.
    A = D = 0
    for j,a in enumerate(word):
        D = 2**a*D+3**j
        A += a
    m = 3**len(word)
    return (D*pow(2**A,-1,m))%m


def main():
    n = 256
    hits = first_hit_counts(n)
    partial = sum((Fraction(k,3**r) for r,k in enumerate(hits,1)),Fraction(0))
    # Chernoff: x=3/8, log_2(3)<46/29, (8/3)^(46/29)/5 <19/20.
    assert 3**29 < 2**46
    assert 8**46*4**29 < 3**46*19**29
    tail = 20*Fraction(19,20)**(n+1)
    upper = partial+tail
    assert upper < Fraction(2586,5000)
    safe_unit = 1-Fraction(3,2)*upper
    assert safe_unit > Fraction(1121,5000)
    print(f'N={n}; partial={float(partial):.12f}; tail_bound={float(tail):.12f}; upper={float(upper):.12f}')
    print(f'unit_safe_lower={float(safe_unit):.12f}; certified > 22.42%')
    # Independent exhaustive small-word count, exact residue union and legal replay.
    depth = 12
    residues = set()
    words = edges = 0
    for r in range(1,depth+1):
        mod = 3**r
        ws = list(first_words(r))
        assert len(ws)==hits[r-1]
        for w in ws:
            v = residue(w)
            assert v%3
            residues.add((r,v))
            y = v+mod
            if y%2==0: y+=mod
            x = y
            for a in w:
                old = x
                z = 2**a*old-1
                assert z%3==0
                x=z//3
                step=3*x+1
                assert x>0 and x%2 and step==2**a*old
                assert step & -step == 2**a
                edges+=1
            assert x<y
            words+=1
    m = 3**depth
    covered = set()
    for r,v in residues:
        covered.update(range(v,m,3**r))
    assert all(v%3 for v in covered)
    print(f'exhaustive_depth={depth}; first_words={words}; residue_cylinders={len(residues)}; actual_inverse_edges={edges}')
    print(f'finite_union={len(covered)}/{m}; unit_safe={2*m//3-len(covered)}/{2*m//3}')
    first_partial = sum((Fraction(k,3**r) for r,k in enumerate(hits[:depth],1)),Fraction(0))
    refined = upper-first_partial+Fraction(len(covered),m)
    refined_safe = 1-Fraction(3,2)*refined
    assert refined_safe > Fraction(2837,10000)
    print(f'overlap_corrected_upper={float(refined):.12f}; unit_safe_lower={float(refined_safe):.12f}; certified > 28.37%')
    print('All exact assertions passed. Infinite Haar bound is not a natural-density theorem.')

if __name__=='__main__':main()
