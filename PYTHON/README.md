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
