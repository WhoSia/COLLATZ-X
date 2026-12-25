"""Finite controls for the affine-row dilation identities of invariant labels.

RESEARCH/OFFSET_ONE_REDUCTION.md, section "Affine-row dilation identities"
(2026-12-25):

  (i)   the canonical pair process (Leen) started from the level-one state (1,c),
        c = 0,1,2, absorbs for almost every base n, and absorption by time h at
        base n >= R0 2^h forces a(3n+c) = a(n) for every T-invariant label a
        above R0.  With b_c(M) = #{1 <= n <= M : a(3n+c) != a(n)} and
        b(M) = b_0(M) + b_1(M) + b_2(M):
            b_c(M) <= M f_h(c) + 2^h + R0 2^h,   b(M)/M -> 0;
  (ii)  the dilation identities, with e(x) = exp(2 pi i x) and
        mu_3(x) = 1 + e(x) + e(2x), mu_2(x) = 1 + e(x):
            S_{3M}(x) = mu_3(x) S_M(3x) + O(b(M) + 4),
            S_{2M}(x) = mu_2(x) S_M(2x) + O(b_2(M) + R0 + 1),
        where S_M(x) = sum_{n<=M} a(n) e(x n); the 2-step uses the exact
        identity a(2n+1) = a(3n+2) above R0;
  (iii) the product telescopes exactly:
            prod_{j<k} |mu_3(3^j x)| = |sin(3^k pi x) / sin(pi x)|,
            prod_{j<k} |mu_3(3^j x)| / 3^k = 3^{-k} |sin(3^k pi x) / sin(pi x)| <= pi/2;
  (iv)  the obstruction: for x = c/N (c fixed) the deflated product tends to
        |sin(pi c / N0)| * (N0 / (pi c)) ~ 1, i.e. the recursion is self-similar
        and does not contract at frequencies ~ 1/N; the additive o(M) errors
        accumulate with prefactors ~ 3^j.  The identities alone therefore do
        not give the low-frequency o(N) bound; E5 measures this.

The label is the one of PYTHON/fourier_label_check.py: parity of the first
C-orbit value below R0 = 1000 (C(n) = 3n+1 for odd n, n/2 for even n), which is
C-invariant above R0 and therefore T-invariant above R0.

Checks (floating point exponential sums, exact integer orbit arithmetic):
  E1  telescoping identity and the pi/2 bound;
  E2  pair-process rows against simultaneous shortcut iteration: Y = 3^s X + D
      at every step and the unordered pair is iterated by T;
  E3  absorption by time h (base n >= R0 2^h) forces a(3n+c) = a(n): no exception;
  E4  3- and 2-dilation identity residuals against their stated bounds;
  E5  deflated transfer factors: decay at x = 1/4, no decay at x = c/N;
  E6  sup over a frequency set of |D_N(x)|/N at N = 3^k * 16 (context only);
  E7  negative controls: the non-invariant labels n mod 2 and 1_{3|n} violate the
      affine-row relation (b(M)/M = 1 and 4/3) and keep |D_M|/M large at
      x = 1/2 and 1/3.

Finite controls only; the identities are proved in the note.

Usage: python3 -I PYTHON/fourier_dilation_check.py [--self-test]
"""
import cmath
import math
import sys

R0 = 1000


def T(n):
    return (3 * n + 1) // 2 if n & 1 else n // 2


def C(n):
    return 3 * n + 1 if n & 1 else n // 2


def entry(n, R0):
    """First value of the C-orbit of n (n >= 1) that is below R0."""
    steps = 0
    while n >= R0:
        n = C(n)
        steps += 1
        if steps > 10 ** 6:
            raise RuntimeError("C-orbit did not drop below R0")
    return n


def label(n, R0):
    return entry(n, R0) & 1


def e(x):
    return cmath.exp(2j * math.pi * x)


def mu3(x):
    return 1 + e(x) + e(2 * x)


def mu2(x):
    return 1 + e(x)


def pair_step(X, Y, s, D):
    """One step of the canonical pair process (six-row kernel), base X.

    Precondition: Y == 3**s * X + D, s >= 0, X >= 1, Y >= 1.
    The two entries are iterated by T simultaneously; the last row swaps which
    entry is called the base. Returns the new (X, Y, s, D).
    """
    if Y != 3 ** s * X + D:
        raise AssertionError("pair invariant")
    if D % 2 == 0:
        if X % 2 == 0:
            return T(X), T(Y), s, D // 2
        return T(X), T(Y), s, (3 * D + 1 - 3 ** s) // 2
    if s >= 1:
        if X % 2 == 0:
            return T(X), T(Y), s + 1, (3 * D + 1) // 2
        return T(X), T(Y), s - 1, (D - 3 ** (s - 1)) // 2
    if X % 2 == 0:
        return T(X), T(Y), 1, (3 * D + 1) // 2
    return T(Y), T(X), 1, (1 - 3 * D) // 2


def absorb_time(n, c, H):
    """Absorption time from state (1,c) at base n, or None if later than H."""
    X, Y, s, D = n, 3 * n + c, 1, c
    for h in range(H + 1):
        if s == 0 and D == 0:
            if X != Y:
                raise AssertionError("absorption without endpoint equality")
            return h
        X, Y, s, D = pair_step(X, Y, s, D)
    return None


def lcg(seed):
    x = seed & 0xFFFFFFFF

    def nxt():
        nonlocal x
        x = (1103515245 * x + 12345) & 0x7FFFFFFF
        return x / float(0x80000000)
    return nxt


def check_telescoping():
    """E1: product identity and uniform pi/2 bound."""
    rnd = lcg(20261225)
    worst_rel = 0.0
    worst_bound = 0.0
    for _ in range(600):
        alpha = rnd()
        k = 1 + int(rnd() * 10)
        prod = 1.0
        x = alpha
        for _ in range(k):
            prod *= abs(mu3(x))
            x = (3 * x) % 1.0
        rhs = abs(math.sin(math.pi * (3 ** k) * alpha)) / abs(math.sin(math.pi * alpha))
        worst_rel = max(worst_rel, abs(prod - rhs) / max(1e-12, rhs))
        worst_bound = max(worst_bound, prod / 3 ** k)
    if worst_rel > 1e-7:
        raise AssertionError(("telescoping identity", worst_rel))
    if worst_bound > math.pi / 2 + 1e-12:
        raise AssertionError(("deflated product bound", worst_bound))
    return worst_rel, worst_bound


def check_pair_rows():
    """E2: six-row kernel equals simultaneous T iteration and keeps Y = 3^s X + D."""
    rnd = lcg(7)
    steps_total = 0
    for _ in range(120):
        s = int(rnd() * 3)
        D = int(rnd() * 200) - 100
        X0 = 1 + int(rnd() * 200000)
        Y0 = 3 ** s * X0 + D
        if Y0 < 1:
            continue
        X, Y, s2, D2 = X0, Y0, s, D
        a, b = X0, Y0
        for _ in range(25):
            X, Y, s2, D2 = pair_step(X, Y, s2, D2)
            a, b = T(a), T(b)
            steps_total += 1
            if {X, Y} != {a, b}:
                raise AssertionError("unordered pair is not T-iterated")
    return steps_total


def check_absorption_relation(R0_, H, W):
    """E3: absorbed by time h <= H at base n >= R0 2^h implies a(3n+c) == a(n)."""
    lo = R0_ * 2 ** H
    absorbed = [0, 0, 0]
    violations = 0
    for c in (0, 1, 2):
        for n in range(lo, lo + W):
            t = absorb_time(n, c, H)
            if t is not None:
                absorbed[c] += 1
                if label(3 * n + c, R0_) != label(n, R0_):
                    violations += 1
    if violations:
        raise AssertionError(("absorption does not force label equality", violations))
    return absorbed


def exp_sum(a, N, alpha, d=0.0):
    return sum((a[n] - d) * e(alpha * n) for n in range(1, N + 1))


def wave_sum(N, alpha):
    return sum(e(alpha * n) for n in range(1, N + 1))


def main():
    R0_ = R0
    Nmax = 3 ** 8 * 16
    a = [0] * (Nmax + 1)
    for n in range(1, Nmax + 1):
        a[n] = label(n, R0_)

    rel, bnd = check_telescoping()
    print(f"E1 telescoping max relative error {rel:.2e}; max deflated product {bnd:.6f} (<= pi/2 = {math.pi / 2:.6f})")

    steps = check_pair_rows()
    print(f"E2 six-row pair kernel vs simultaneous T iteration: {steps} step checks, Y = 3^s X + D preserved")

    H, W = 8, 600
    absorbed = check_absorption_relation(R0_, H, W)
    lo = R0_ * 2 ** H
    print(f"E3 absorbed within h<={H} on [R0*2^h, +{W}) ({lo}..{lo + W - 1}): c=0 {absorbed[0]}, c=1 {absorbed[1]}, "
          f"c=2 {absorbed[2]} starts; label violations 0")

    alphas = [0.001, 0.01, 0.137, 0.25, 1.0 / 3.0, 0.5, 2.0 / 3.0, 0.777]
    ns = [3 ** k * 16 for k in (5, 6, 7, 8)]
    worst3 = None
    worst2 = None
    for N in ns:
        M = N // 3
        bM = 0
        for c in (0, 1, 2):
            bM += sum(1 for n in range(1, M + 1) if label(3 * n + c, R0_) != a[n])
        b2 = sum(1 for n in range(1, N // 2 + 1) if label(3 * n + 2, R0_) != a[n])
        for alpha in alphas + [1.0 / N, 2.0 / N, 3.0 / N]:
            pred3 = exp_sum(a, N, alpha) - mu3(alpha) * exp_sum(a, M, 3 * alpha)
            s3 = (bM + 8) - abs(pred3)
            if worst3 is None or s3 < worst3[0]:
                worst3 = (s3, N, alpha, abs(pred3), bM + 8)
            N2 = N // 2 * 2
            pred2 = exp_sum(a, N2, alpha) - mu2(alpha) * exp_sum(a, N2 // 2, 2 * alpha)
            s2 = (b2 + R0_ + 4) - abs(pred2)
            if worst2 is None or s2 < worst2[0]:
                worst2 = (s2, N2, alpha, abs(pred2), b2 + R0_ + 4)
        print(f"E4 N={N}: 3-dilation b(M)+8={bM + 8} (worst residual so far {worst3[3]:.1f}, least slack {worst3[0]:.1f}); "
              f"2-dilation b_2+R0+4={b2 + R0_ + 4} (worst residual {worst2[3]:.1f}, least slack {worst2[0]:.1f})")
    if worst3[0] < 0 or worst2[0] < 0:
        raise AssertionError("dilation identity residual exceeded its bound")

    print("E5 deflated transfer factor prod_{j<k} |mu3(3^j x)| / 3^k (self-similar at x = c/N)")
    Nscale = 3 ** 8 * 16
    for k in (2, 4, 6, 8):
        row = []
        for alpha in (0.25, 1.0 / Nscale, 2.0 / Nscale):
            prod = 1.0
            x = alpha
            for _ in range(k):
                prod *= abs(mu3(x)) / 3.0
                x = (3 * x) % 1.0
            row.append(f"x={alpha:.6g}: {prod:.5f}")
        print(f"    k={k}  " + "  ".join(row))

    print("E6 sup over the frequency set of |D_N(alpha)|/N (context only):")
    rnd = lcg(31415)
    sups = []
    for N in ns:
        dN = sum(a[1:N + 1]) / N
        freqs = [j / N for j in range(1, 13)] + alphas + [rnd() for _ in range(24)]
        best, arg = 0.0, 0.0
        for alpha in freqs:
            v = abs(exp_sum(a, N, alpha, dN)) / N
            if v > best:
                best, arg = v, alpha
        sups.append(best)
        print(f"    N={N}: sup={best:.5f} at alpha={arg:.6g}")
    if not all(sups[i + 1] < sups[i] for i in range(len(sups) - 1)):
        raise AssertionError(("uniformity not decreasing", sups))

    M = Nmax // 3
    neg1 = sum(1 for n in range(1, Nmax + 1) if ((3 * n + 1) & 1) != (n & 1))
    neg2 = 0
    for c in (0, 1, 2):
        neg2 += sum(1 for n in range(1, Nmax + 1) if (1 if (3 * n + c) % 3 == 0 else 0) != (1 if n % 3 == 0 else 0))
    neg2_ratio = neg2 / Nmax
    dN1 = sum((n & 1) for n in range(1, M + 1)) / M
    S1 = sum(((n & 1) - dN1) * e(0.5 * n) for n in range(1, M + 1)) / M
    dN3 = sum(1 for n in range(1, M + 1) if n % 3 == 0) / M
    S3 = sum(((1 if n % 3 == 0 else 0) - dN3) * e(n / 3.0) for n in range(1, M + 1)) / M
    print(f"E7 negative controls: label n mod 2: b/M={neg1 / Nmax:.3f}, |D_M(1/2)|/M={abs(S1):.4f}; "
          f"label 1_3: b/M={neg2_ratio:.3f}, |D_M(1/3)|/M={abs(S3):.4f}")
    if abs(S1) < 0.4 or abs(S3) < 0.3:
        raise AssertionError("negative controls not detected")
    print("TOTAL PASS: affine-row dilation controls E1-E6 and negative controls E7")


def self_test():
    rel, bnd = check_telescoping()
    steps = check_pair_rows()
    absorbed = check_absorption_relation(50, 4, 200)
    if sum(absorbed) == 0:
        raise AssertionError("no absorption in the self-test window")
    N, M = 27, 9
    a = [0] + [label(n, 50) for n in range(1, N + 1)]
    bM = 0
    for c in (0, 1, 2):
        bM += sum(1 for n in range(1, M + 1) if label(3 * n + c, 50) != a[n])
    alpha = 0.137
    resid = abs(exp_sum(a, N, alpha) - mu3(alpha) * exp_sum(a, M, 3 * alpha))
    if resid > bM + 8:
        raise AssertionError(("3-dilation residual", resid, bM))
    b2 = sum(1 for n in range(1, N // 2 + 1) if label(3 * n + 2, 50) != a[n])
    alpha2 = 0.21
    resid2 = abs(exp_sum(a, N, alpha2) - mu2(alpha2) * exp_sum(a, N // 2, 2 * alpha2))
    if resid2 > b2 + 50 + 4:
        raise AssertionError(("2-dilation residual", resid2, b2))
    lab2 = [0] + [n & 1 for n in range(1, N + 1)]
    d2 = sum(lab2[1:]) / N
    bad = abs(exp_sum(lab2, N, 0.5, d2)) / N
    if bad < 0.4:
        raise AssertionError(("negative control", bad))
    print(f"SELF-TEST PASS: telescoping rel err {rel:.1e}, bound {bnd:.4f}, {steps} kernel steps, "
          f"absorbed {absorbed}, residual {resid:.2f} <= {bM + 8}, {resid2:.2f} <= {b2 + 54}, n mod 2 control {bad:.3f}")


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        self_test()
    else:
        main()
