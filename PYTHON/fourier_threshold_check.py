"""Finite controls for the quantitative threshold of the dilation unrolling.

RESEARCH/OFFSET_ONE_REDUCTION.md, Corollary 5 (2026-12-26).  Setting and
notation are those of Corollary 4 (2026-12-25): T(n) = n/2 for even n and
(3n+1)/2 for odd n; a: N -> [-1,1] is T-invariant above R0; b_c(M) =
#{1 <= n <= M : a(3n+c) != a(n)}, b(M) = b_0(M) + b_1(M) + b_2(M); f_h(c) is
the probability that the canonical pair process (Leen) from the level-one
state (1,c) is not absorbed by time h, i.e. T^h(n) != T^h(3n+c); and
F_h = max_{c in {0,1,2}} f_h(c).

Corollary 4 proved, conditional on level-one absorption,
    b_c(M) <= M f_h(c) + 2^h + R0 2^h,                                     (4.1)
    S_{3M}(x) = mu_3(x) S_M(3x) + O(b(M) + 4),  mu_3(x) = 1 + e(x) + e(2x), (4.3)
    prod_{j<k} |mu_3(3^j x)| = |sin(3^k pi x) / sin(pi x)|,                (4.5)
and recorded the obstruction: at x = c/N the recursion is self-similar and the
k errors accumulate.

Corollary 5 unrolls (4.3) at the frequency y = 3^k x in [1/6, 1/2),
k = floor(log_3(1/(2x))), down to a window of length ~ N/3^k ~ Nx:

    |S_I(x)|/N <= (pi/2) |S_{I_k}(y)|/|I_k|
                 + (pi/2) sum_{l<k} (b(M_l) + 8) / M_l + O(1/N),

with M_l ~ N/3^{l+1}.  Corollary 3 bounds the bottom term since y >= 1/6.  With
the rate hypothesis F_h <= A h^{-gamma}, the error sum is, up to constants,

    Sigma(k, gamma, tau) = sum_{i=0}^{k-1} (log_2 tau + i log_2 3)^{-gamma},
    log_2 tau ~ log_2(N x)                          (5.1)

and it tends to 0 as tau -> infinity exactly when gamma > 1: gamma = 1 gives
(1/log 3) ln(log N / log tau) and gamma < 1 diverges like (log_2 N)^{1-gamma}.
At x = c/N (tau bounded) the bottom window has bounded length and no exponent
closes that boundary.

Checks:
  E1  tails f_h(c), c = 0,1,2, h = 2..16, exactly over residues mod 2^h, and
      the monotonicity cross-check absorption-by-h <=> absorbed by some t <= h;
  E2  unrolled identity and its normalized bound on the parity label of
      PYTHON/fourier_dilation_check.py (R0 = 1000): telescoping residual,
      per-level |E_l| <= b(M_l) + 8, main-term and error-term bounds;
  E3  threshold sums (5.1): bounded for gamma > 1 (and decreasing in tau),
      log-divergent at gamma = 1, power-divergent for gamma < 1;
  E4  mixed (2,3)-dilate deflated factors at x = c/N: no contraction;
  E5  negative control: the non-invariant label n mod 2 has b(M)/M = 1 and
      |S_M(1/2)|/M = 1/2, so the uniformity conclusion fails.
  E6  (2026-12-28, BARRIERS/E105.md) the canonical pair chain from (1,c) by
      exact integer-weight DP to h = 28: it dominates the residue tail of E1
      (h <= 14), and f_h(c) >= binom(h, floor(h/2)) / 2^h (the probability that
      a simple random walk from 1 avoids 0 for h steps, checked by a ballot DP
      independent of the binomial formula), so F_h <= A h^-gamma fails for
      every gamma > 1/2; negative control: a chain whose odd-D move always
      points to 0 breaks the bound.

Complexity: E1 is O(2^h h) per c (h <= 16); E2 is O(N) per case with N <= 3^8*16;
E3 is O(k) per gamma (k <= 10^5); E4 is O(96) per c; E5 is O(n_max).  Finite
controls only; no theorem is proved by computation.

Usage: python3 -I PYTHON/fourier_threshold_check.py [--self-test]
"""
import cmath
import math
import sys

R0 = 1000
LOG2_3 = math.log2(3.0)
GAMMAS = (0.5, 0.75, 1.0, 1.25, 1.5, 2.0)
KS = (10, 100, 1000, 10000)
TAU_LOG2 = 4.0


def T(n):
    """Shortcut map: T(n) = n/2 (even), (3n+1)/2 (odd)."""
    return (3 * n + 1) // 2 if n & 1 else n // 2


def C(n):
    """Ordinary Collatz map used for the label."""
    return 3 * n + 1 if n & 1 else n // 2


def label(n, r0):
    """Parity of the first C-orbit value of n below r0 (n >= 1)."""
    steps = 0
    while n >= r0:
        n = C(n)
        steps += 1
        if steps > 10 ** 6:
            raise RuntimeError("C-orbit did not drop below r0")
    return n & 1


def e(x):
    """e(x) = exp(2 pi i x)."""
    return cmath.exp(2j * math.pi * x)


def mu3(x):
    """mu_3(x) = 1 + e(x) + e(2x)."""
    return 1 + e(x) + e(2 * x)


def absorbed_by(n, c, h):
    """True iff T^h(n) == T^h(3n+c); once equal, later iterates stay equal."""
    x, y = n, 3 * n + c
    for _ in range(h):
        x = T(x)
        y = T(y)
    return x == y


def tail_f(c, h):
    """f_h(c) = P_{(1,c)}(T^h(n) != T^h(3n+c)), exact over n mod 2^h. O(2^h h)."""
    q = 1 << h
    return sum(0 if absorbed_by(n, c, h) else 1 for n in range(q)) / q


def exp_sum(a, n_hi, x):
    """S(x) = sum_{1 <= n <= n_hi} a(n) e(x n). O(n_hi)."""
    total = 0j
    for n in range(1, n_hi + 1):
        if a[n]:
            total += e(x * n)
    return total


def violations(a, m):
    """b(M) = sum_{c<3} #{1 <= n <= m : a(3n+c) != a(n)} in one pass. O(m)."""
    counts = [0, 0, 0]
    for n in range(1, m + 1):
        an = a[n]
        if a[3 * n] != an:
            counts[0] += 1
        if a[3 * n + 1] != an:
            counts[1] += 1
        if a[3 * n + 2] != an:
            counts[2] += 1
    return counts[0] + counts[1] + counts[2]


def check_tails(h_max):
    """E1: tails f_h(c) for h = 2..h_max and the absorption monotonicity check."""
    rows = []
    for h in range(2, h_max + 1):
        rows.append((h, tail_f(0, h), tail_f(1, h), tail_f(2, h)))
    for h, f0, f1, f2 in rows:
        if not (0.0 <= f0 <= 1.0 and 0.0 <= f1 <= 1.0 and 0.0 <= f2 <= 1.0):
            raise AssertionError(("tail out of range", h))
    h_last, f0_last, f1_last, _ = rows[-1]
    if not (h_last == h_max and f0_last > 0.5 and f1_last > 0.3):
        raise AssertionError(("last tail row missing or decayed too fast", rows[-1]))
    for c in (0, 1, 2):
        for n in range(0, 1 << 4):  # code-rigor: ignore[G1_NESTED_SCAN] fixed 3x16 grid
            x, y, hit = n, 3 * n + c, False
            for _ in range(5):  # code-rigor: ignore[G1_NESTED_SCAN] fixed horizon 5 steps
                if x == y:
                    hit = True
                x, y = T(x), T(y)
            if hit != absorbed_by(n, c, 4):
                raise AssertionError(("absorption is monotone", c, n))
    return rows


def terminal_frequency(alpha):
    """k = floor(log_3(1/(2 alpha))) and y = 3^k alpha in [1/6, 1/2). O(1)."""
    if not (0.0 < alpha <= 0.5):
        raise ValueError(("frequency out of (0, 1/2]", alpha))
    k = int(math.floor(math.log(1.0 / (2.0 * alpha)) / math.log(3.0)))
    k = max(0, k)
    y = alpha * 3 ** k
    if not (1.0 / 6.0 - 1e-12 <= y < 0.5 + 1e-12):
        raise AssertionError(("terminal frequency out of [1/6, 1/2)", y))
    return k, y


def level_data(a, nl, alpha, bfun):
    """One unrolling level at a time: (acc, ws) plus the least-slack level."""
    ws = 1 + 0j
    acc = 0j
    least = None
    x = alpha
    for l in range(len(nl) - 1):
        el = exp_sum(a, nl[l], x) - mu3(x) * exp_sum(a, nl[l + 1], 3 * x)
        bnd = bfun(nl[l + 1]) + 8
        slack = bnd - abs(el)
        if least is None or slack < least[0]:
            least = (slack, nl[l + 1], bnd)
        acc += ws * el
        ws = ws * mu3(x)
        x *= 3
    return ws, acc, least


def unroll_case(a, n_hi, alpha, bfun):
    """E2: unroll (4.3) from n_hi at frequency alpha (0 < alpha <= 1/2, n_hi >= 3)."""
    if n_hi < 3:
        raise ValueError(("window too short", n_hi))
    k, y = terminal_frequency(alpha)
    nl = [n_hi]
    for _ in range(k):
        nl.append(nl[-1] // 3)
    if nl[-1] < 1:
        return None
    ws, acc, least = level_data(a, nl, alpha, bfun)
    s_top = exp_sum(a, n_hi, alpha)
    s_bot = exp_sum(a, nl[k], y)
    sin_x = abs(math.sin(math.pi * alpha))
    err_bound = math.fsum(abs(math.sin(math.pi * 3 ** l * alpha)) / sin_x
                          * (bfun(nl[l + 1]) + 8) / n_hi for l in range(k))
    simple_bound = (math.pi / 2.0) * math.fsum((bfun(nl[l + 1]) + 8) / nl[l + 1]
                                               for l in range(k))
    main_exact = abs(ws) * abs(s_bot) / n_hi
    err_exact = abs(acc) / n_hi
    main_bound = (math.pi / 2.0) * abs(s_bot) / nl[k]
    return {
        "k": k, "y": y, "n_k": nl[k],
        "resid": abs(s_top - (ws * s_bot + acc)),
        "lhs": abs(s_top) / n_hi,
        "main_exact": main_exact, "main_bound": main_bound,
        "err_exact": err_exact, "err_bound": err_bound, "simple_bound": simple_bound,
        "main_ok": main_exact <= main_bound + 1e-9,
        "err_ok": err_exact <= err_bound + 1e-9,
        "simple_ok": err_exact <= simple_bound + 1e-9,
        "levels_ok": least is None or least[0] >= 0.0,
        "least_slack": least,
    }


def threshold_sum(k, gamma, log2_tau):
    """Sigma(k, gamma, tau) = sum_{i<k} (log2 tau + i log2 3)^(-gamma). O(k)."""
    if k < 1 or gamma <= 0:
        raise ValueError(("k or gamma out of range", k, gamma))
    return math.fsum((log2_tau + i * LOG2_3) ** (-gamma) for i in range(k))


def threshold_predict(k, gamma, log2_tau):
    """Upper (gamma >= 1) or lower (gamma < 1) integral approximation of Sigma. O(1)."""
    hi = log2_tau + k * LOG2_3
    if abs(gamma - 1.0) < 1e-12:
        return math.log(hi / log2_tau) / LOG2_3
    if gamma > 1.0:
        return log2_tau ** (-gamma) + (log2_tau ** (1.0 - gamma)) / ((gamma - 1.0) * LOG2_3)
    return (hi ** (1.0 - gamma) - log2_tau ** (1.0 - gamma)) / ((1.0 - gamma) * LOG2_3)


def check_threshold():
    """E3: Sigma bounded for gamma > 1, log-divergent at 1, power-divergent below. O(sum KS)."""
    rows = {}
    tails = {}
    for gamma in GAMMAS:
        vals = [(k, threshold_sum(k, gamma, TAU_LOG2),
                 threshold_predict(k, gamma, TAU_LOG2)) for k in KS]
        rows[gamma] = vals
        k, s, p = vals[-1]
        if gamma > 1.0:
            limit = threshold_sum(200000, gamma, TAU_LOG2)
            tail = (TAU_LOG2 + k * LOG2_3) ** (1.0 - gamma) / ((gamma - 1.0) * LOG2_3)
            if not (s < limit * 1.001 and limit - s <= 2.0 * tail + 1e-9):
                raise AssertionError(("gamma>1 sum not bounded", gamma, s, limit, tail))
            if s > p + 1e-9:
                raise AssertionError(("gamma>1 sum exceeds bound", gamma, s, p))
            if not (vals[0][1] < vals[1][1] < vals[2][1] < vals[3][1]):
                raise AssertionError(("gamma>1 sum not increasing", gamma))
            tails[gamma] = limit
        elif gamma == 1.0:
            if not (abs(s / p - 1.0) < 0.25 and s > 2.0):
                raise AssertionError(("gamma=1 log growth mismatch", s, p))
        else:
            if not (s >= 0.9 * p and s > 10.0):
                raise AssertionError(("gamma<1 sum not diverging", gamma, s, p))
    tau_test = [(threshold_sum(500, g, 2.0), threshold_sum(500, g, 40.0)) for g in (0.5, 1.0, 1.5)]
    if not all(hi < lo for lo, hi in tau_test):
        raise AssertionError(("threshold sum not decreasing in tau", tau_test))
    z_hi = threshold_sum(2000, 1.5, 200.0)
    z_lo = threshold_sum(2000, 1.5, 4.0)
    if not z_hi < 0.25 * z_lo:
        raise AssertionError(("gamma>1 not decaying in tau", z_hi, z_lo))
    return rows


def mixed_deflated(alpha, q):
    """Deflated q-dilate factor |sin(pi q alpha)| / (q |sin(pi alpha)|). O(1)."""
    return abs(math.sin(math.pi * q * alpha)) / (q * abs(math.sin(math.pi * alpha)))


def dilate_factors(n_hi):
    """(q, alpha) pairs with alpha = c/n_hi, q = 2^a 3^b, q alpha <= 0.1. O(288)."""
    pairs = []
    for c in (1, 2, 3):
        alpha = c / n_hi
        for a2 in range(12):  # code-rigor: ignore[G1_NESTED_SCAN] fixed 12-step exponent grid
            for b3 in range(8):  # code-rigor: ignore[G1_NESTED_SCAN] fixed 8-step exponent grid
                q = (2 ** a2) * (3 ** b3)
                if q * alpha <= 0.1:
                    pairs.append((alpha, q))
    return pairs


def check_mixed_dilates(n_hi):
    """E4: at x = c/N no mixed (2,3)-dilate contracts the deflated factor. O(288)."""
    factors = [min(1.0, mixed_deflated(alpha, q)) for alpha, q in dilate_factors(n_hi)]
    worst = min(factors)
    if len(factors) < 10 or worst < 0.98:
        raise AssertionError(("mixed dilate contraction", len(factors), worst))
    return len(factors), worst


def check_negative_control():
    """E5: label n mod 2 fails invariance and keeps |S_M(1/2)|/M = 1/2. O(n_max)."""
    n_max = 972
    lab = [0] + [(n & 1) for n in range(1, n_max + 1)]
    m = (n_max - 2) // 3
    ratio = violations(lab, m) / m
    if abs(ratio - 1.0) > 1e-9:
        raise AssertionError(("n mod 2 violations", ratio))
    s = abs(exp_sum(lab, n_max, 0.5)) / n_max
    if abs(s - 0.5) > 1e-6:
        raise AssertionError(("n mod 2 Fourier ratio", s))
    return ratio, s


def build_label(n_hi, r0):
    """Label array a[0..n_hi+3] with a[n] = label(n, r0). O(n_hi log n_hi)."""
    a = [0] * (n_hi + 4)
    for n in range(1, n_hi + 4):
        a[n] = label(n, r0)
    return a


def memo_b(a):
    """Memoized b(M) over the label array a. O(M) per new argument."""
    cache = {}

    def bfun(m):
        if m not in cache:
            cache[m] = violations(a, m)
        return cache[m]
    return bfun


def report_tails(rows):
    """Print E1 rows and the local decay exponent (no rate is inferred)."""
    print("E1 level-one pair tails f_h(c) = P(T^h(n) != T^h(3n+c)), exactly over n mod 2^h:")
    for h, f0, f1, f2 in rows:
        print(f"    h={h:2d}  f_h(0)={f0:.5f}  f_h(1)={f1:.5f}  f_h(2)={f2:.5f}  F_h={max(f0, f1, f2):.5f}")
    h_a, f0a = rows[-9][0], rows[-9][1]
    h_b, f0b = rows[-1][0], rows[-1][1]
    loc = math.log2(f0a / f0b) / math.log2(h_b / h_a)
    print(f"    local exponent of f_h(0) at h={h_a}->{h_b}: {loc:.3f} (no rate is inferred; "
          f"f_h(0) decays slower than h^(-1/2) on this range)")


def report_unrolled(a, bfun, n_hi):
    """Print E2 cases and enforce the unrolled bounds."""
    print("E2 unrolled dilation bound on the parity label (R0=1000), prefix windows:")
    tested = 0
    for n in (3 ** 5 * 16, 3 ** 7 * 16, n_hi):  # code-rigor: ignore[G1_NESTED_SCAN] fixed 3 windows
        for tau in (1, 2, 3):  # code-rigor: ignore[G1_NESTED_SCAN] fixed 3 frequencies
            r = unroll_case(a, n, tau / n, bfun)
            if r is None:
                continue
            tested += 1
            if not (r["main_ok"] and r["err_ok"] and r["simple_ok"] and r["levels_ok"]
                    and r["resid"] < 1e-8):
                raise AssertionError(("unrolled bound failed", n, tau, r))
            lv = r["least_slack"]
            print(f"    N={n:6d} tau={tau} k={r['k']} y={r['y']:.4f} n_k={r['n_k']:3d} "
                  f"|S|/N={r['lhs']:.5f} main {r['main_exact']:.4f}<={r['main_bound']:.4f} "
                  f"err {r['err_exact']:.4f}<={r['simple_bound']:.4f} resid {r['resid']:.1e} "
                  f"least level slack {lv[0]:.1f} at M={lv[1]}")
    print(f"    {tested} cases: telescoping residual < 1e-8, per-level |E_l| <= b(M_l)+8, "
          f"main and error bounds hold")


def chain_step(k, D, toward_zero=False):
    """Successors of the pair state u = 3^k v + D (v the free side, fair parity).

    k >= 0 is |s| for the signed exponent s of Leen's pair process; at k = 0 the
    sign of D is irrelevant (swap the roles of u and v), so D is stored as |D|.
    D even: equal parities, k unchanged.  D odd: parities differ and k moves by
    one; at k = 0 both branches go to k = 1.  toward_zero=True is the negative
    control: both odd-D branches move k down (impossible for the real chain).
    """
    if D % 2 == 0:
        succ = [(k, D // 2), (k, (3 * D + 1 - 3 ** k) // 2)]
    elif k == 0:
        succ = [(1, (3 * D + 1) // 2), (1, (1 - 3 * D) // 2)]
    elif toward_zero:
        succ = [(k - 1, (D - 3 ** (k - 1)) // 2)] * 2
    else:
        succ = [(k + 1, (3 * D + 1) // 2), (k - 1, (D - 3 ** (k - 1)) // 2)]
    return [(kk, abs(DD) if kk == 0 else DD) for kk, DD in succ]


def chain_tails(c, h_max, toward_zero=False):
    """[(h, 2^h f_h(c), #states)] for the chain from (1, c); (0, 0) is absorbing."""
    states, rows = {(1, c): 1}, []
    for h in range(1, h_max + 1):
        new = {}
        for (k, D), w in states.items():
            for nxt in chain_step(k, D, toward_zero):
                if nxt != (0, 0):
                    new[nxt] = new.get(nxt, 0) + w
        states = new
        rows.append((h, sum(states.values()), len(states)))
    return rows


def ballot_count(h):
    """#{+-1 paths of length h from 1 that never hit 0}, by DP (no binomial formula)."""
    dist = {1: 1}
    for _ in range(h):
        new = {}
        for pos, w in dist.items():
            for nxt in (pos - 1, pos + 1):
                if nxt > 0:
                    new[nxt] = new.get(nxt, 0) + w
        dist = new
    return sum(dist.values())


def check_chain_lower_bound(h_max, h_residue):
    """E6: chain tails, domination of the residue tails, and the walk lower bound."""
    out = {}
    for c in (0, 1, 2):
        rows = chain_tails(c, h_max)
        for h, cnt, _ in rows:
            walk = ballot_count(h)
            if walk != math.comb(h, h // 2):
                raise AssertionError(("ballot DP disagrees with binomial", h))
            if cnt < walk:
                raise AssertionError(("walk lower bound violated", c, h, cnt, walk))
            if h >= 2 and cnt * cnt * 2 * h < 4 ** h:
                raise AssertionError(("f_h(c) < 1/sqrt(2h)", c, h))
            if h <= h_residue:
                res = round(tail_f(c, h) * (1 << h))
                if not (res <= cnt <= res + 2 * h + 2):
                    raise AssertionError(("chain vs residue tail", c, h, cnt, res))
        out[c] = rows
    bad = chain_tails(1, 12, toward_zero=True)
    if all(cnt >= ballot_count(h) for h, cnt, _ in bad):
        raise AssertionError("negative control: toward-zero chain kept the walk bound")
    return out, bad


def report_chain(out, bad):
    """Print the E6 receipt."""
    print("E6 canonical pair chain from (1,c), exact integer DP; f_h(c) and #states:")
    for c, rows in out.items():
        f = {h: cnt / 2 ** h for h, cnt, _ in rows}
        hs = [h for h in f if h % 4 == 0]
        h_top = max(f)
        line = "  ".join(f"h={h}: {f[h]:.5f}" for h in hs)
        ratio = min(f[h] / (math.comb(h, h // 2) / 2 ** h) for h in f)
        expo = -math.log(f[h_top] / f[h_top // 2]) / math.log(2)
        print(f"    c={c}: {line}  (#states at h={h_top}: {rows[-1][2]}; "
              f"local exponent h={h_top // 2}->{h_top}: {expo:.3f}; min f/walk {ratio:.3f})")
    first = next(h for h, cnt, _ in bad if cnt < ballot_count(h))
    print(f"    walk bound binom(h,floor(h/2))/2^h ~ sqrt(2/(pi h)) holds for every row, so "
          f"F_h <= A h^-gamma is false for gamma > 1/2; negative control (odd-D move toward 0) "
          f"breaks it at h={first}")


def main() -> None:
    """Run E1-E6 in sequence; raise on any failed control, print the receipt."""
    rows = check_tails(16)
    report_tails(rows)
    n_hi = 3 ** 8 * 16
    a = build_label(n_hi, R0)
    report_unrolled(a, memo_b(a), n_hi)
    print("E3 threshold sums Sigma(k,gamma,tau), log2 tau = 4: bounded iff gamma > 1")
    for gamma, vals in check_threshold().items():
        print(f"    gamma={gamma:4.2f}  " + "  ".join(f"k={k}: {s:.4f} (int {p:.4f})"
                                                    for k, s, p in vals))
    count, worst = check_mixed_dilates(n_hi)
    print(f"E4 mixed (2,3)-dilates at x=c/N: {count} factors with q x <= 0.1, "
          f"minimum deflated factor {worst:.5f} (no contraction; self-similar)")
    ratio, s = check_negative_control()
    print(f"E5 negative control label n mod 2: b(M)/M={ratio:.3f}, |S_M(1/2)|/M={s:.4f} (no decay)")
    report_chain(*check_chain_lower_bound(28, 14))
    print("TOTAL PASS: threshold controls E1-E6; the corollary is a derivation in the note, "
          "not a computation")


def self_test() -> None:
    """Run the small-grid controls and the malformed-input control; raise on failure."""
    rows = check_tails(8)
    h, f0, f1, f2 = rows[-1]
    if not (0.0 < f1 < 1.0):
        raise AssertionError(("self-test tail", f1))
    n_hi = 3 ** 4 * 8
    a = build_label(n_hi, R0 // 10)
    r = unroll_case(a, n_hi, 1.0 / n_hi, memo_b(a))
    if r is None or not (r["main_ok"] and r["err_ok"] and r["levels_ok"] and r["resid"] < 1e-8):
        raise AssertionError(("self-test unrolled bound", r))
    check_threshold()
    count, worst = check_mixed_dilates(n_hi)
    check_negative_control()
    out, _ = check_chain_lower_bound(10, 8)
    rejected = False
    try:
        unroll_case(a, n_hi, 0.75, memo_b(a))
    except ValueError:
        rejected = True
    if not rejected:
        raise AssertionError("frequency 0.75 was not rejected")
    print(f"SELF-TEST PASS: tails to h=8 (f_8={f0:.4f},{f1:.4f},{f2:.4f}), unrolled k={r['k']} "
          f"(resid {r['resid']:.1e}), threshold sums, {count} mixed dilates (min {worst:.4f}), "
          f"negative control, chain walk bound to h=10 (f_10(1)={out[1][-1][1] / 1024:.4f}), "
          f"malformed input rejected")


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        self_test()
    else:
        main()
