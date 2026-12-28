#!/usr/bin/env python3
"""E104: translation barrier for completion bounds on the bottom window.

Setting.  D = 2^L.  R_L is the set of residues r mod 2^L whose length-L
shortcut parity word lies in Pi_L (3^(a_j) >= 2^j for all j <= L, a_j the
number of odd letters among the first j).  By Terras' bijection R_L has
|Pi_L| elements, and the integers 2 <= n < 2^t with n mod 2^L in R_L are the
integers below 2^t whose first L iterates never drop below the start through
a coefficient descent.  The divergence target asks for a distributional
statement "R_L misses the bottom window I_t = [0, 2^t)" for L >> t.

Completion.  With S(a) = sum_{r in R} e(a r/D) and J_I(a) = sum_{x in I} e(-a x/D),
  #(R cap I) = |R||I|/D + (1/D) sum_{a != 0} S(a) J_I(a).                (1)
The L1 bound  B1 = |R||I|/D + (1/D) sum_{a != 0} |S(a)| |J_I(a)|  and the
uniform bound  Bu = |R||I|/D + (1/D) max_{a != 0}|S(a)| sum_{a != 0}|J_I(a)|
depend on I only through |J_I(a)|, which is unchanged by I -> I + x.

Proposition (translation barrier).  For nonempty R and I in Z/D, every bound
that is valid for #(R cap (I+x)) for all x and depends on I only up to
translation satisfies  B >= max_x #(R cap (I+x)) >= max(1, ceil(|R||I|/D)).
In particular Bu >= B1 >= 1: no bound on the moduli |S(a)| proves that R
misses I.  The same holds for bounds that see R only up to translation.
E103 parts 2-3 are the case |I| = 1.

The script checks (1), Parseval, the inequality chain
  Bu >= B1 >= max_x #(R cap (I+x)) >= 1
and records the actual bottom count #(R cap [2, 2^t)) on R_L for t <= 12,
L <= 22, using numpy's FFT, an exact enumeration of R_L, and an independent
big-integer stopping-time simulation for the bottom count.

Usage:
  python3 -I PYTHON/translation_window_barrier.py --self-test
  python3 -I PYTHON/translation_window_barrier.py --max-l 22
"""
import argparse
import sys

import numpy as np


def amin_table(l_max: int) -> list:
    """amin[j] = least a with 3^a >= 2^j (exact integers)."""
    out = []
    a = 0
    for j in range(l_max + 1):
        while 3 ** a < 2 ** j:
            a += 1
        out.append(a)
    return out


def residues_pi(L: int, amin: list) -> np.ndarray:
    """Indicator of R_L in [0, 2^L) by vectorised iteration of the shortcut map."""
    D = 1 << L
    x = np.arange(D, dtype=np.int64)
    a = np.zeros(D, dtype=np.int64)
    ok = np.ones(D, dtype=bool)
    for j in range(1, L + 1):
        odd = (x & 1) == 1
        a += odd
        x = np.where(odd, (3 * x + 1) >> 1, x >> 1)
        ok &= a >= amin[j]
    return ok


def sigma_exceeds(n: int, L: int, amin: list) -> bool:
    """Independent path: word of the integer n itself (Python big ints)."""
    a = 0
    for j in range(1, L + 1):
        if n & 1:
            a += 1
            n = (3 * n + 1) // 2
        else:
            n //= 2
        if 3 ** a < 2 ** j:
            return False
    return True


def survives_multiplier(n: int, L: int, m: int) -> bool:
    """Coefficient survival for the m x + 1 shortcut map: m^(a_j) >= 2^j, j <= L."""
    a = 0
    for j in range(1, L + 1):
        if n & 1:
            a += 1
            n = (m * n + 1) // 2
        else:
            n //= 2
        if m ** a < 2 ** j:
            return False
    return True


def window_kernel(D: int, w: int) -> np.ndarray:
    """|J(a)| for the window [0, w) in Z/D."""
    a = np.arange(D, dtype=np.float64)
    out = np.empty(D)
    out[0] = w
    s = np.sin(np.pi * a[1:] / D)
    out[1:] = np.abs(np.sin(np.pi * a[1:] * w / D) / s)
    return out


def max_translate(ind: np.ndarray, w: int) -> int:
    D = ind.size
    ext = np.concatenate([ind, ind[: w - 1]]).astype(np.int64)
    cs = np.concatenate([[0], np.cumsum(ext)])
    return int((cs[w:w + D] - cs[:D]).max())


def bounds(ind: np.ndarray, w: int):
    D = ind.size
    N = int(ind.sum())
    S = np.fft.fft(ind.astype(np.float64))  # sum_r e(-a r/D); moduli as for e(+a r/D)
    absS = np.abs(S)
    J = window_kernel(D, w)
    parseval = float((absS ** 2).sum())
    # completion identity: #(R cap [0,w)) = (1/D) sum_a S(a) conj-kernel
    Jc = np.fft.fft(np.concatenate([np.ones(w), np.zeros(D - w)]))
    count_fourier = float(np.real((S * np.conj(Jc)).sum()) / D)
    b1 = N * w / D + float((absS[1:] * J[1:]).sum()) / D
    bu = N * w / D + float(absS[1:].max()) * float(J[1:].sum()) / D
    return N, parseval, count_fourier, b1, bu


def row(L: int, t: int, amin: list, ind=None):
    if ind is None:
        ind = residues_pi(L, amin)
    w = 1 << t
    D = 1 << L
    N, parseval, cf, b1, bu = bounds(ind, w)
    bottom = int(ind[:w].sum())
    mt = max_translate(ind, w)
    return dict(L=L, t=t, N=N, D=D, parseval=parseval, count_fourier=cf,
                bottom=bottom, max_translate=mt, b1=b1, bu=bu)


def check_row(r: dict, amin: list, brute: bool) -> list:
    errs = []
    D, N, w = r["D"], r["N"], 1 << r["t"]
    if abs(r["parseval"] - D * N) > 1e-6 * D * N + 1e-6:
        errs.append("parseval")
    if abs(r["count_fourier"] - r["bottom"]) > 1e-4 * max(1, N):
        errs.append("completion identity")
    tol = 1e-7 * max(1.0, r["bu"])
    if not (r["bu"] + tol >= r["b1"] and r["b1"] + tol >= r["max_translate"]):
        errs.append("chain Bu >= B1 >= max translate")
    if N >= 1 and r["max_translate"] < max(1, -(-N * w // D)):
        errs.append("max translate below ceil average")
    if brute:
        b = sum(1 for n in range(2, w) if sigma_exceeds(n, r["L"], amin))
        if b != r["bottom"]:
            errs.append("bottom count vs integer simulation")
    return errs


KNOWN_PI = {8: 19, 12: 226, 16: 2114, 20: 27328}


def self_test() -> int:
    amin = amin_table(24)
    passed = 0
    # Terras counts
    for L, c in KNOWN_PI.items():
        assert int(residues_pi(L, amin).sum()) == c, (L, c)
        passed += 1
    # independent path: residue word equals integer word for every r < 2^L, L = 10
    ind = residues_pi(10, amin)
    for r in range(1 << 10):
        assert bool(ind[r]) == sigma_exceeds(r, 10, amin), r
    passed += 1
    # rows: identity, Parseval, chain, bottom vs simulation
    for L in range(6, 17, 2):
        for t in range(2, min(L, 9) + 1, 2):
            r = row(L, t, amin)
            e = check_row(r, amin, brute=True)
            assert not e, (L, t, e)
            passed += 1
    # random families: chain must hold; exact DFT for small D
    rng = np.random.default_rng(104)
    for D_exp in (5, 6, 7):
        D = 1 << D_exp
        for _ in range(20):
            ind = rng.random(D) < rng.uniform(0.02, 0.5)
            if not ind.any():
                ind[rng.integers(D)] = True
            for w in (1, 2, 5, D // 4):
                N, par, cf, b1, bu = bounds(ind, w)
                mt = max_translate(ind, w)
                k = np.arange(D)
                exact = [abs(sum(np.exp(2j * np.pi * a * k[ind] / D))) for a in range(D)]
                assert abs(sum(x * x for x in exact) - D * N) < 1e-6 * D * N
                assert abs(cf - int(ind[:w].sum())) < 1e-6
                assert bu + 1e-9 >= b1 >= mt - 1e-9 >= 0
                assert b1 >= 1 - 1e-9
                passed += 1
    # negative controls: a translation-sensitive "bound" (the true count) may be 0,
    # and a claimed translation-invariant bound below max translate is rejected.
    ind = residues_pi(12, amin)
    r = row(12, 3, amin, ind)
    assert r["bottom"] == 0 and r["max_translate"] >= 1  # bottom [0,8) empty at L=12
    passed += 1
    fake = dict(r)
    fake["b1"] = 0.5
    assert "chain Bu >= B1 >= max translate" in check_row(fake, amin, brute=False)
    passed += 1
    fake = dict(r)
    fake["bottom"] = r["bottom"] + 1
    assert "completion identity" in check_row(fake, amin, brute=False)
    passed += 1
    # boundary: |I| = 1 reduces to E103 part 3 (B1 >= 1)
    r1 = row(12, 0, amin, ind)
    assert r1["b1"] >= 1 - 1e-9 and r1["max_translate"] == 1
    passed += 1
    # model test: 5x+1 keeps 5 (cycle 13,33,83) and 7 in [2,8) up to L = 80;
    # 3x+1 empties [2,16) from L = 7 (7 and 15 survive L = 6).
    assert [n for n in range(2, 8) if survives_multiplier(n, 80, 5)] == [5, 7]
    passed += 1
    assert not any(survives_multiplier(n, 7, 3) for n in range(2, 16))
    assert [n for n in range(2, 16) if survives_multiplier(n, 6, 3)] == [7, 15]
    passed += 1
    print(f"PASS: {passed} translation-barrier controls")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--max-l", type=int, default=22)
    ap.add_argument("--brute-t", type=int, default=12)
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    amin = amin_table(args.max_l)
    fails = 0
    print("L t |R_L| bottom maxtranslate avg=N2^t/D B1 Bu B1/sqrt(N)")
    for L in range(8, args.max_l + 1, 2):
        ind = residues_pi(L, amin)
        for t in (2, 4, 6, 8, 10, 12):
            if t > L:
                continue
            r = row(L, t, amin, ind)
            e = check_row(r, amin, brute=(t <= args.brute_t and L <= 22))
            fails += bool(e)
            print(f"{L} {t} {r['N']} {r['bottom']} {r['max_translate']} "
                  f"{r['N'] * (1 << t) / r['D']:.4g} {r['b1']:.4g} {r['bu']:.4g} "
                  f"{r['b1'] / max(1, r['N']) ** 0.5:.3f}" + (f" FAIL {e}" if e else ""))
    print(f"ROWS FAIL {fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
