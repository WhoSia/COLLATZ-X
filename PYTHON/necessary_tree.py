"""Exact maximal/geodesic prefix tree for the minimum-Collatz-counterexample sieve."""
from collections import defaultdict, Counter
import argparse
import csv


def all_word_min_lengths(depth):
    """Shortest U-word length for each (odd count, endpoint mod 3^s)."""
    states=[(0,0)]
    mins={}
    for k in range(depth+1):
        inv2=[0]+[pow(2,-k,3**s) for s in range(1,k+1)]
        for s,B in states:
            r=(B*inv2[s])%(3**s) if s else 0
            key=(s,r)
            if k<mins.get(key,10**9):
                mins[key]=k
        if k<depth:
            shift=1<<k
            nxt=[]
            for s,B in states:
                nxt.append((s,B))
                nxt.append((s+1,3*B+shift))
            states=nxt
    return mins


def endpoint_residue(k,s,B):
    return (B*pow(2,-k,3**s))%(3**s) if s else 0


def start_residue(k,s,B):
    return (-B*pow(3**s,-1,1<<k))%(1<<k)


def replay_word(n,k):
    w=s=B=0
    for j in range(k):
        if n&1:
            w=(w<<1)|1
            s+=1
            B=3*B+(1<<j)
            n=(3*n+1)//2
        else:
            w<<=1
            n//=2
    return w,s,B


def direct_one_step_geodesics(k,maximal_states):
    """Independent check: no length-(k-1), same-odd-count comparator."""
    comp=defaultdict(set)
    states=[(0,0)]
    for j in range(k-1):
        shift=1<<j
        nxt=[]
        for s,B in states:
            nxt.append((s,B))
            nxt.append((s+1,3*B+shift))
        states=nxt
    for s,B in states:
        comp[s].add((2*B)%(3**s) if s else 0)
    good=[]
    for w,s,B in maximal_states:
        r=B%(3**s) if s else 0
        if r not in comp[s]:
            good.append((w,s,B))
    return good


def run(depth=20, survivor_path=None):
    mins=all_word_min_lengths(depth)
    maximal=[(0,0,0)]
    good_parents={0}
    rows=[]
    final_good=[]
    for k in range(1,depth+1):
        maxima={}
        for w,s,B in maximal:
            for bit in (0,1):
                ss=s+bit
                BB=3*B+(1<<(k-1)) if bit else B
                key=(ss,BB%(3**ss) if ss else 0)
                if BB>maxima.get(key,-1):
                    maxima[key]=BB
        new_max=[]
        new_good=[]
        inv2=[0]+[pow(2,-k,3**s) for s in range(1,k+1)]
        for w,s,B in maximal:
            for bit in (0,1):
                ss=s+bit
                BB=3*B+(1<<(k-1)) if bit else B
                ww=(w<<1)|bit
                key=(ss,BB%(3**ss) if ss else 0)
                if BB!=maxima[key]:
                    continue
                new_max.append((ww,ss,BB))
                if w in good_parents:
                    r=(BB*inv2[ss])%(3**ss) if ss else 0
                    if mins[(ss,r)]==k:
                        new_good.append((ww,ss,BB))
        maximal=new_max
        good_parents={w for w,_,_ in new_good}
        candidate_count=sum(1 for w,_,_ in new_good if k>=2 and (w>>(k-2))==3)
        rows.append((k,len(maximal),len(new_good),candidate_count))
        if k==depth:
            final_good=new_good

    # Independent one-step test at the final depth.
    direct=direct_one_step_geodesics(depth,maximal)
    direct_words={w for w,_,_ in direct}
    good_words={w for w,_,_ in final_good}
    assert direct_words==good_words,(len(direct_words),len(good_words))

    survivors=[]
    for w,s,B in final_good:
        if depth<2 or (w>>(depth-2))!=3:
            continue
        n0=start_residue(depth,s,B)
        assert n0%4==3
        assert replay_word(n0 if n0 else 1<<depth,depth)==(w,s,B)
        survivors.append((n0,s,B,w))
    assert len(survivors)==rows[-1][3]

    print("depth,maximal_words,joint_good_words,n_mod4_eq3_classes")
    for row in rows:
        print(*row,sep=",")
    if depth==20:
        crt=len(survivors)*2
        total=3*(1<<depth)
        print(f"depth20 survivors={len(survivors)}; CRT classes after n!=2 mod 3={crt}/{total}; fraction={crt/total:.10f}")
    if survivor_path:
        with open(survivor_path,"w",newline="") as f:
            out=csv.writer(f)
            out.writerow(["n_mod_2k","odd_count","B","parity_word"])
            for n0,s,B,w in sorted(survivors):
                out.writerow([n0,s,B,format(w,f"0{depth}b")])


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--depth",type=int,default=20)
    p.add_argument("--survivors",default=None)
    a=p.parse_args()
    run(a.depth,a.survivors)
