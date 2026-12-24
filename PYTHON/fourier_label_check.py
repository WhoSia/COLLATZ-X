"""Finite controls for the Fourier form of offset-one label transfer.

For a label invariant under C above R0 (here: first orbit value below R0, then
a parity of it), an interval I=[X, X+N), a frequency alpha, and D>=1, the note
RESEARCH/OFFSET_ONE_REDUCTION.md (section "Fourier form") proves

  |S(alpha)| <= |K_D(alpha)| N + (1/D) sum_{d<D} B_d + D,
  S(alpha)  = sum_{n in I} a_n e(alpha n),
  K_D(alpha) = (1/D) sum_{d<D} e(alpha d),
  B_d = #{n in I : n, n+d not balanced-merged by shortcut time h},

provided T^j(n) > R0 for n >= X and j <= h. This script evaluates both sides
exactly in the counts (B_d, a_n) and in floating point for the exponential
sums, and reports the least slack. It also checks the union bound
B_d <= sum_{i<d} #{n in I+i : n, n+1 not merged}.
Negative control: the non-invariant label n mod 2 must violate the inequality
at alpha = 1/2 with D = 2, where K_2(1/2) = 0. Finite controls only; the bound is proved in the note.

Usage: python3 -I PYTHON/fourier_label_check.py [--self-test]
"""
import cmath
import sys


def T(n):
    return (3 * n + 1) // 2 if n & 1 else n // 2


def C(n):
    return 3 * n + 1 if n & 1 else n // 2


def entry(n, R0):
    """First value of the C-orbit of n that is below R0 (n >= 1)."""
    while n >= R0:
        n = C(n)
    return n


def run(n, h):
    c = 0
    for _ in range(h):
        c += n & 1
        n = T(n)
    return (n, c)


def e(x):
    return cmath.exp(2j * cmath.pi * x)


def check(X, N, h, R0, D, label, alphas):
    assert X >= R0 * 2 ** h, "invariance range: T^j(n) >= X/2^j must exceed R0"
    span = range(X, X + N + D)
    a = {n: label(n) for n in span}
    r = {n: run(n, h) for n in span}
    B = [sum(1 for n in range(X, X + N) if r[n] != r[n + d]) for d in range(D)]
    B1 = {}
    for i in range(D):
        B1[i] = sum(1 for n in range(X + i, X + i + N) if r[n] != r[n + 1])
    for d in range(D):
        assert B[d] <= sum(B1[i] for i in range(d)), ("union bound", d)
    worst = None
    for al in alphas:
        S = sum(a[n] * e(al * n) for n in range(X, X + N))
        K = sum(e(al * d) for d in range(D)) / D
        rhs = abs(K) * N + sum(B) / D + D
        slack = rhs - abs(S)
        if worst is None or slack < worst[0]:
            worst = (slack, al, abs(S), rhs)
    return worst, B


def first_entry_parity(R0):
    return lambda n: entry(n, R0) & 1


def self_test():
    X, N, h, R0, D = 2 ** 18, 4096, 6, 512, 8
    good, _ = check(X, N, h, R0, D, first_entry_parity(R0),
                    [1 / 3, 1 / 7, 0.1234, 0.5])
    assert good[0] > 1e-6, good
    bad, _ = check(X, N, h, R0, 2, lambda n: n & 1, [0.5])
    assert bad[0] < 0, ("negative control not detected", bad)
    try:
        check(R0 * 2 ** h - 1, N, h, R0, D, first_entry_parity(R0), [0.5])
    except AssertionError:
        pass
    else:
        raise AssertionError("range guard did not fire")
    print("SELF-TEST PASS: invariant label holds, n%2 label violates at 1/2, range guard fires")


def main():
    if "--self-test" in sys.argv:
        self_test()
        return
    X, N, h, R0 = 2 ** 22, 2 ** 15, 8, 1000
    alphas = [1 / 3, 1 / 5, 1 / 7, 2 / 9, 0.5, 0.1, 0.05, 0.01,
              (5 ** 0.5 - 1) / 2, 2 ** 0.5 - 1, 0.001]
    lab = first_entry_parity(R0)
    dens = sum(lab(n) for n in range(X, X + N)) / N
    print(f"X=2^22 N=2^15 h=8 R0=1000 label=parity of first entry below R0, density {dens:.4f}")
    for D in (1, 4, 16, 64):
        worst, B = check(X, N, h, R0, D, lab, alphas)
        print(f"D={D:3d} B_1/N={B[1] / N if D > 1 else 0:.4f} least slack {worst[0]:.1f} "
              f"at alpha={worst[1]:.5f} (|S|={worst[2]:.1f}, rhs={worst[3]:.1f})")
    print("|S(alpha)|/N for the invariant label (mean-subtracted at alpha in Z only):")
    for al in alphas:
        S = sum(lab(n) * e(al * n) for n in range(X, X + N))
        print(f"  alpha={al:.5f} |S|/N={abs(S) / N:.5f}")
    bad, _ = check(X, N, h, R0, 2, lambda n: n & 1, [0.5])
    print(f"negative control label n%2, alpha=1/2, D=2: slack {bad[0]:.1f} (must be < 0)")


if __name__ == "__main__":
    main()
