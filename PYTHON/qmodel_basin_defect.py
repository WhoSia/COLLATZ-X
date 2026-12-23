"""Basin defect delta_k of RESEARCH/DYADIC_DENSITY_RIGIDITY.md in the 3x+q models (Claude, 2026-12-23).

delta_k = 2^-k #{n in [2^k, 2^(k+1)): L(2n+1) != L(n)}, L = cycle reached under T_q.
The dyadic rigidity route needs sum_k delta_k < infinity for q = 1. Exact counts, all n in range.
Usage: python3 -I PYTHON/qmodel_basin_defect.py   (imports the labeller of five_seven_qmodel_labels.py)
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from five_seven_qmodel_labels import labeller

fails = 0
for q in (1, 11, 17, 103, 121, 127):
    label, cyc = labeller(q)
    row = []
    for k in range(8, 19, 2):
        lo, hi = 2 ** k, 2 ** (k + 1)
        row.append(sum(1 for n in range(lo, hi) if label(2 * n + 1) != label(n)) / 2 ** k)
    print("q=%d cycles=%d delta_k (k=8,10,...,18):" % (q, len(cyc)), " ".join("%.4f" % d for d in row))
    if q == 1 and any(row):
        fails += 1
    if q > 1 and min(row) < 0.2:
        fails += 1
print("ALL PASS" if not fails else "FAIL")
sys.exit(1 if fails else 0)
