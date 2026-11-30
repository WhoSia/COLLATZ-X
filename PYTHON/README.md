# Reproduction

Python 3.8+ (no external packages).

```text
python PYTHON/coefficient_survival.py
python PYTHON/verify_crt_barrier.py
python PYTHON/affine_descent.py --depth 9
```

The sieve enumerates affine branch domains, applies congruence guards, and marks classes with strict descent for sufficiently large positive inputs. It does not prove universal convergence. It is memory-exponential in depth. The standard-library port reproduced all nine historical rows on 2026-11-30.

## Counted coalescence

`python PYTHON/counted_coalescence.py --depth 18` reproduces E34/E35. Independent actual-orbit checks run through depth 12; symbolic enumeration through the requested depth. Memory grows exponentially. See `EVIDENCE/counted_coalescence.csv`.

## Cross-count and variable-length coalescence

`python PYTHON/cross_count.py --depth 18 --direct 7` and `python PYTHON/variable_length.py --depth 18 --direct 7` reproduce E36/E37. The symbolic ternary residue-tree union avoids enumerating all 6^k classes. Direct checks enumerate an entire lifted residue interval through depth 7.

## Inverse odd-count cost

`python PYTHON/inverse_cost.py --depth 12 --check 5` generates `EVIDENCE/inverse_cost.csv`; `python PYTHON/reverse_cover.py` independently checks all costs through depth 10 (236192 matches). `python PYTHON/cost_size.py` runs 1440 finite ordering comparisons. For contraction-class counts, iterate `table(12)` from inverse_cost and count finite costs <= `(3**t).bit_length()-1`; compare to `math.comb(K,t)`. The starred mode requires the last ancestor to be coprime to 3. All computations are exact integers except the displayed mean, and no Rust or Lean execution is claimed.

## Geodesic and paired-prefix certificates

`python PYTHON/geodesic.py --limit 100001 --depth 10` reproduces the finite E42 comparison; the first line and ten data rows are in `EVIDENCE/geodesic.csv`. All 1,788 recovered smaller ancestors were replayed with the forward odd map. `python PYTHON/paired_prefix.py` verifies E45 over 250,000 starts n=3 mod 4 through 1,000,001: 124,999 excluded by the explicit identity, 125,001 permitted by this condition. Exact integer arithmetic. The mathematical arguments are separate from the finite checks.
