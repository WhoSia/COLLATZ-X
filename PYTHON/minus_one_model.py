"""3x-1 as the sharp comparison model for the single-basin routes (Claude, 2026-12-23).

T(x) = x/2 (even), (3x-1)/2 (odd) on positive integers: |q| = 1 like 3x+1, so consecutive
integers can merge at equal clocks, but there are three cycles (minima 1, 5, 17).
Prints, with exact integer arithmetic:
  A. basin defect delta_k = 2^-k #{n in [2^k,2^(k+1)): L(2n+1) != L(n)} and basin shares;
  B. the 5/7 analog statistics for odd Q < X coprime to 3;
  C. the share of n in [2^k,2^(k+1)) whose pair (2n, 2n+1) does NOT merge as affine families
     within the k+1 steps that the class fixes, for q = +1 and q = -1 (an upper bound for delta_k
     obtainable from residues mod 2^(k+1) alone).
Usage: python3 -I PYTHON/minus_one_model.py
"""
import sys
from math import sqrt
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
from five_seven_qmodel_labels import labeller, model

label, cyc = labeller(-1)
print("A. 3x-1 basin defect")
for k in range(6, 21, 2):
    lo, hi = 2 ** k, 2 ** (k + 1)
    d = sum(1 for n in range(lo, hi) if label(2 * n + 1) != label(n)) / 2 ** k
    share = {}
    for n in range(lo, hi):
        share[cyc[label(n)]] = share.get(cyc[label(n)], 0) + 1
    print("  k=%d delta_k=%.4f delta_k*sqrt(k)=%.3f shares %s" % (
        k, d, d * sqrt(k), {c: round(v / 2 ** k, 3) for c, v in sorted(share.items())}))
cycles_seen = sorted(set(cyc))

print("B. 3x-1, 5/7 analog, odd Q < 300000 coprime to 3")
_, _, tot, rows = model(-1, 300000)
for cmin, sh, both, hit, sq in rows:
    print("  cycle_min %d share %.3f P(L(Q)=C | L(5Q)=L(7Q)=C) %.3f lift %.2f support %d signed-square violations %.4f"
          % (cmin, sh, hit / both, hit / both / sh, both, sq))


def merges(n, k, q):
    def step(f):
        a, s = f
        return ((3 * a + q) // 2, 3 * s // 2) if a % 2 else (a // 2, s // 2)
    x, y = (2 * n, 2 ** (k + 1)), (2 * n + 1, 2 ** (k + 1))
    sx, sy = {x}, {y}
    while True:
        if x in sy or y in sx:
            return True
        moved = False
        if x[1] % 2 == 0:
            x = step(x); sx.add(x); moved = True
        if y[1] % 2 == 0:
            y = step(y); sy.add(y); moved = True
        if x in sy or y in sx:
            return True
        if not moved:
            return False


print("C. share of non-merging pairs (2n, 2n+1) within the fixed 2-adic horizon")
for q in (1, -1):
    row = []
    for k in range(6, 19, 2):
        f = sum(1 for n in range(2 ** k, 2 ** (k + 1)) if not merges(n, k, q)) / 2 ** k
        row.append("k=%d %.4f (x sqrt k %.2f)" % (k, f, f * sqrt(k)))
    print("  q=%+d: %s" % (q, "; ".join(row)))
ok = cycles_seen == [1, 5, 17]
print("ALL PASS" if ok else "FAIL: unexpected cycle set %s" % cycles_seen)
sys.exit(0 if ok else 1)
