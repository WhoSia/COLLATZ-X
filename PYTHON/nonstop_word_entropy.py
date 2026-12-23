"""Growth rate of parity words that never stop (Claude, 2026-12-23).
Counts words of length t whose every prefix keeps 3^u > 2^t; by Terras these are the
residue classes mod 2^t with stopping time > t. Exact integers; prints log2(count)/t."""
# count residues r mod 2^k (k>=1) whose first k shortcut parity steps keep coefficient 3^u/2^t >= 1 (never "stopped")
# DP over (t,u) path counts: each residue class mod 2^k <-> parity word of length k (bijection, Terras)
from math import log2
th=1/log2(3)
def H(x): return -x*log2(x)-(1-x)*log2(1-x)
prev=None
cnt={0:1}   # u -> number of words of length t with all prefixes having 3^u >= 2^t (strict for t>=1)
for t in range(1,401):
    new={}
    for u,c in cnt.items():
        for du in (0,1):
            v=u+du
            if 3**v > 2**t: new[v]=new.get(v,0)+c
    cnt=new
    if t%50==0:
        N=sum(cnt.values())
        print(t, N.bit_length(), round(log2(N)/t,5))
print("H(1/log2 3) =", round(H(th),5), " 1-eta(Lagarias) = 0.94996")
