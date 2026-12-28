#!/usr/bin/env python3
"""Terras (1976) coefficient stopping time tau versus actual stopping time sigma.

Terras, Acta Arith. 30 (1976) 241-252, notation (shortcut map T):
  sigma(n) = least k >= 1 with T^k(n) < n        (stopping time, "chi" in the paper)
  tau(n)   = least k >= 1 with 3^(S_k)/2^k < 1   (coefficient stopping time, "tau")
  T^k(n) = 3^(S_k) n / 2^k + rho_k(n), rho_k > 0, S_k = #odd letters among first k.
Facts used (all re-derived or measured here, none assumed):
  (A) tau(n) <= sigma(n), because rho_k > 0 forces 3^(S_k)/2^k < 1 whenever T^k(n) < n.
  (B) tau(n) > L  implies  sigma(n) > L  (same reason, contrapositive of (A) at k <= L).
  (C) The converse, sigma(n) = tau(n), is Terras' Conjecture 2.9 (all n >= 2).  Terras proves
      it only for n above a threshold M(k) (Corollary 2.3, Theorem 2.10) and checks it by
      computer.  This script measures it for 2 <= n < N.
  (C') Remainder bound, derived here: for tau(n) = k the prefixes i < k are active
      (3^(S_i) >= 2^i), so each odd step i contributes 3^(S_k-S_(i+1)) 2^(i-k) =
      lambda_k (2^i/3^(S_i))/3 <= lambda_k/3, hence rho_k <= lambda_k S_k / 3 < S_k/3.
      Terras' Proposition 2.2 (as read from the scan) states the weaker rho_k <= S_k/2.
  (D) Periodicity (Theorem 1.2/Corollary 1.3): n -> parity word of length k is a bijection
      from Z/2^k to {0,1}^k.

Usage:
  python3 -I PYTHON/terras_stopping_check.py --self-test
  python3 -I PYTHON/terras_stopping_check.py --max-log2 22
"""
import argparse
import sys

import numpy as np


def amin_table(j_max):
    out, a = [], 0
    for j in range(j_max + 1):
        while 3 ** a < 2 ** j:
            a += 1
        out.append(a)
    return out


def brute(n):
    """Pure-Python oracle: (sigma, tau, rho_tau, S_tau) with exact integers."""
    x, a, j = n, 0, 0
    tau = None
    rho_num = 0  # rho_j * 2^j, exact
    while True:
        odd = x & 1
        j += 1
        a += odd
        x = (3 * x + 1) // 2 if odd else x // 2
        rho_num = 3 * rho_num + 2 ** (j - 1) if odd else rho_num
        if tau is None and 3 ** a < 2 ** j:
            tau, rho_tau, s_tau = j, rho_num / 2 ** j, a
        if x < n:
            return j, tau, rho_tau, s_tau


def vectorized(N):
    """sigma, tau, rho_tau, S_tau for all 2 <= n < N (numpy, float rho)."""
    amin = amin_table(2000)
    n = np.arange(2, N, dtype=np.int64)
    m = n.size
    sigma = np.zeros(m, dtype=np.int64)
    tau = np.zeros(m, dtype=np.int64)
    rho_tau = np.zeros(m)
    s_tau = np.zeros(m, dtype=np.int64)
    idx = np.arange(m)
    x = n.copy()
    a = np.zeros(m, dtype=np.int64)
    rho = np.zeros(m)
    j = 0
    while idx.size:
        j += 1
        odd = (x & 1).astype(bool)
        a = a + odd
        x = np.where(odd, (3 * x + 1) >> 1, x >> 1)
        rho = np.where(odd, (3 * rho + 1) / 2, rho / 2)
        new_tau = (tau[idx] == 0) & (a < amin[j])
        t_idx = idx[new_tau]
        tau[t_idx] = j
        rho_tau[t_idx] = rho[new_tau]
        s_tau[t_idx] = a[new_tau]
        done = x < n[idx]
        sigma[idx[done]] = j
        keep = ~done
        idx, x, a, rho = idx[keep], x[keep], a[keep], rho[keep]
    return n, sigma, tau, rho_tau, s_tau


def periodicity_ok(k):
    """Theorem 1.2 / Cor 1.3: words of length k of 0..2^k-1 are all distinct."""
    seen = set()
    for r in range(2 ** k):
        x, w = r, 0
        for i in range(k):
            w |= (x & 1) << i
            x = (3 * x + 1) // 2 if x & 1 else x // 2
        seen.add(w)
    # shift by 2^k keeps the word
    for r in range(min(2 ** k, 64)):
        for m in (1, 2, 3):
            x, w = r + m * 2 ** k, 0
            for i in range(k):
                w |= (x & 1) << i
                x = (3 * x + 1) // 2 if x & 1 else x // 2
            xr, wr = r, 0
            for i in range(k):
                wr |= (xr & 1) << i
                xr = (3 * xr + 1) // 2 if xr & 1 else xr // 2
            if w != wr:
                return False
    return len(seen) == 2 ** k


def self_test():
    n = 0
    for k in range(1, 13):
        assert periodicity_ok(k), k
        n += 1
    # known stopping times
    assert brute(3)[0] == 4 and brute(27)[0] == 59 and brute(35655)[0] == 135  # Terras' record 135
    n += 1
    # vectorised path equals the oracle on 2 <= n < 4096
    nn, sg, ta, rt, st = vectorized(4096)
    for i in range(0, nn.size, 7):
        s, t, r, a = brute(int(nn[i]))
        assert (s, t, a) == (sg[i], ta[i], st[i]) and abs(r - rt[i]) < 1e-9, nn[i]
    n += 1
    assert (ta <= sg).all()  # (A)
    n += 1
    lam = 3.0 ** st.astype(float) / 2.0 ** ta.astype(float)
    assert (rt <= lam * st / 3 + 1e-9).all()  # (C')
    n += 1
    assert not (rt * 1.5 <= lam * st / 3).all()  # negative control: a too-small bound fails
    n += 1
    # negative control: a corrupted sigma is caught by (A)
    bad = sg.copy()
    bad[5] = ta[5] - 1
    assert not (ta <= bad).all()
    n += 1
    # a coefficient survivor is an actual survivor, (B): tau > L => sigma > L, L = 6..12
    for L in range(6, 13):
        assert ((ta > L) <= (sg > L)).all()
        n += 1
    print(f"PASS: {n} Terras stopping-time controls")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--max-log2", type=int, default=22)
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    N = 1 << args.max_log2
    nn, sg, ta, rt, st = vectorized(N)
    neq = int((sg != ta).sum())
    print(f"range 2 <= n < 2^{args.max_log2}: {nn.size} integers")
    print(f"tau <= sigma everywhere: {bool((ta <= sg).all())}")
    print(f"sigma != tau (violations of Terras Conjecture 2.9 in range): {neq}")
    i = int(np.argmax(sg))
    print(f"max sigma = {int(sg[i])} at n = {int(nn[i])}; max tau = {int(ta.max())}")
    ratio = rt / np.maximum(st, 1)
    print(f"max rho_tau / S_tau = {ratio.max():.6f} (derived bound < 1/3; Prop 2.2 as read: <= 1/2)")
    lam = 3.0 ** st.astype(float) / 2.0 ** ta.astype(float)
    ok = bool((rt <= lam * st / 3 + 1e-9).all())
    print(f"rho_tau <= lambda_tau S_tau / 3 everywhere (derived below): {ok}")
    neq += 0 if ok else 1
    return 1 if neq else 0


if __name__ == "__main__":
    sys.exit(main())
