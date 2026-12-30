"""E106: level-one constant calibration and boundary states for Leen Theorem 7.2.

BARRIERS/E106.md (pre-registered 2026-12-29).  E105 (BARRIERS/E105.md) proved
the non-asymptotic lower bound f_h(c) >= binom(h, floor(h/2))/2^h for the
canonical pair chain y = 3^s x + D started at the level-one state (1, c), and
cited Leen, Exact Rates in Collatz Synchronization, Theorem 7.2:

    sqrt(t) P_z(A_z > t) -> (2/sqrt(pi)) h_cap(z),   0 < h_cap(z) < infinity.

Notation (all exact integer weights through the E105 chain_step of
PYTHON/fourier_threshold_check.py):
  f_h(c)      = P(chain from (1,c) is not absorbed by time h) = w_h / 2^h;
  g_h(c)      = sqrt(h) f_h(c);
  hhat_h(c)   = (sqrt(pi)/2) g_h(c), the running estimate of h_cap(1,c);
  a move      = a step from a state with D odd (then |s| changes by +-1);
  M_h(c)      = E[# move steps among t < h] = sum_{t<h} odd_t / 2^t (exact);
  p_h(c)      = M_h(c) / h, the exact move density;
  R_h(c)      = g_h(c) / sqrt(2/(pi p_h(c))), the lazy-walk ratio (Q2).

Registered tests (fixed before the main run, H = 33):
  T1  |hhat_33(c)/hhat_28(c) - 1| <= 0.01 for every c in {0,1,2};
  T2  |R_33(c) - 1| <= 0.10 for every c in {0,1,2};
  T3  f_28(c) reproduces E105's 0.72117, 0.42440, 0.42800 (5 decimals); the
      ballot bound 2^h f_h(c) >= binom(h, floor(h/2)) (ballot count by an
      independent DP) holds in every row h <= 33; for h <= 14 the chain
      dominates the residue tail with chain - residue <= 2h + 2 (2^h units);
  T4  boundary states: for (0, D), D >= 1, with m = h - 1 - v2(D) >= 0,
      w_h(0,D) >= ballot(m) * 2^(h - m); for (s, D), s >= 1,
      w_h(s,D) >= B_s(h) := #{+-1 paths of length h from s staying > 0};
      checked to h = 24 for D = 1..6 at k = 0 and (s,D) in {(2,1),(2,2),(3,1)};
  negative control: the E105 toward-zero chain fails the ballot bound at h = 1;
      malformed input (negative horizon, negative D at k = 0) is rejected.

Cost: h = 33 needs about 4.8M / 5.1M / 3.4M live states at c = 0 / 1 / 2
(about 13 / 14 / 9 s, peak about 0.7 GB, plain dicts of packed integers);
the boundary runs are under 0.5 s each; the h <= 14 residue tails about 2 s.
If the optional Rust binary of RUST/level_one_chain_dp.rs is built and present
(COLLATZ_X_CHAIN_DP_BIN, RUST/level_one_chain_dp or /tmp/collatz-level-one-chain-dp),
chain_dp runs the same exact integer DP there (about 1.2 s per c at h = 33)
and keeps this Python loop as the fallback.

Usage: python3 -I PYTHON/level_one_constant_calibration_check.py [--self-test]
"""
import math
import os
import subprocess
import sys

sys.path.insert(0, __file__.rsplit('/', 1)[0])
from fourier_threshold_check import ballot_count, chain_step, tail_f

H_MAIN = 33
H_BOUNDARY = 24
H_RESIDUE = 14
E105_F28 = {0: 0.72117, 1: 0.42440, 2: 0.42800}
T1_TOL = 0.01
T2_TOL = 0.10
BOUNDARY_K0 = (1, 2, 3, 4, 5, 6)
BOUNDARY_S = ((2, 1), (2, 2), (3, 1))
SQRT_PI_HALF = math.sqrt(math.pi) / 2.0
RUST_BIN_NAME = "collatz-level-one-chain-dp"


def rust_chain_dp_binary():
    """Executable of the optional Rust chain DP, or None."""
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for path in (os.environ.get("COLLATZ_X_CHAIN_DP_BIN"),
                 os.path.join(root, "RUST", "level_one_chain_dp"),
                 os.path.join("/tmp", RUST_BIN_NAME)):
        if path and os.path.isfile(path) and os.access(path, os.X_OK):
            return path
    return None


def rust_chain_dp(start, h_max, toward_zero=False):
    """Rows from the Rust binary, or None to use the Python DP (same packed-key DP)."""
    exe = rust_chain_dp_binary()
    k0, D0 = start
    if exe is None or h_max > 100 or max(k0, 1) + h_max > 60:
        return None
    cmd = [exe, str(k0), str(D0), str(h_max)] + (["--toward-zero"] if toward_zero else [])
    try:
        done = subprocess.run(cmd, capture_output=True, text=True)
    except OSError:
        return None
    if done.returncode != 0:
        return None
    rows = []
    for line in done.stdout.splitlines():
        parts = line.split()
        if len(parts) != 4:
            return None
        rows.append(tuple(int(p) for p in parts))
    return rows if len(rows) == h_max + 1 else None


def key_of(k, D):
    """Pack (k, D) into one integer; k = |s| in [0, 255], D signed for k >= 1."""
    if k < 0 or k > 255:
        raise ValueError(("k out of range", k))
    if k == 0 and D < 0:
        raise ValueError(("negative D at k = 0", D))
    return (D << 8) | k


def chain_dp(start, h_max, toward_zero=False):
    """Exact integer-weight DP of the E105 pair chain from start = (k, D).

    Returns rows [(h, w_h, n_states, odd_h)] for h = 0..h_max, where w_h is
    the total weight of states at time h (out of 2^h), n_states the number of
    distinct live states, and odd_h the weight of states with D odd at time h
    (a move step is the transition out of such a state).  Absorption is (0, 0).
    """
    if h_max < 0:
        raise ValueError(("negative horizon", h_max))
    k0, D0 = start
    key0 = key_of(k0, D0)
    if k0 == 0 and D0 == 0:
        raise ValueError(("absorbed start", start))
    fast = rust_chain_dp(start, h_max, toward_zero)
    if fast is not None:
        return fast
    states = {key0: 1}
    rows = [(0, 1, 1, 1 if (D0 & 1) else 0)]
    for h in range(1, h_max + 1):
        new = {}
        get = new.get
        for key, w in states.items():
            k = key & 255
            D = key >> 8
            for kk, DD in chain_step(k, D, toward_zero):
                if kk == 0:
                    DD = abs(DD)
                    if DD == 0:
                        continue
                nk = (DD << 8) | kk
                new[nk] = get(nk, 0) + w
        states = new
        odd = sum(w for key, w in states.items() if (key >> 8) & 1)
        rows.append((h, sum(states.values()), len(states), odd))
    return rows


def calibration(c, h_max):
    """f_h, g_h, hhat_h, p_h, R_h for the chain from (1, c); exact counts."""
    rows = chain_dp((1, c), h_max)
    out = {}
    move_num = 0  # S_h = 2^(h-1) * E[M_h]
    for h in range(1, h_max + 1):
        move_num = 2 * move_num + rows[h - 1][3]
        f = rows[h][1] / 2 ** h
        g = math.sqrt(h) * f
        p = move_num / (h * 2 ** (h - 1))
        out[h] = {
            "f": f, "g": g, "hhat": SQRT_PI_HALF * g, "p": p,
            "R": (g / math.sqrt(2.0 / (math.pi * p))) if p > 0.0 else None,
            "nstates": rows[h][2], "w": rows[h][1],
        }
    return out


def ballot_from_height(s, h):
    """B_s(h) as an integer count of +-1 paths of length h from s staying > 0."""
    if s < 1 or h < 0:
        raise ValueError(("ballot input", s, h))
    dist = {s: 1}
    for _ in range(h):
        new = {}
        for pos, w in dist.items():
            if pos - 1 > 0:
                new[pos - 1] = new.get(pos - 1, 0) + w
            new[pos + 1] = new.get(pos + 1, 0) + w
        dist = new
    return sum(dist.values())


def v2(n):
    """2-adic valuation of a positive integer."""
    if n <= 0:
        raise ValueError(("v2 of nonpositive", n))
    return (n & -n).bit_length() - 1


def check_boundary(h_max):
    """T4: shifted ballot bounds at boundary states; returns (rows, worst)."""
    rows, worst = [], None
    for D in BOUNDARY_K0:
        v = v2(D)
        chain = chain_dp((0, D), h_max)
        for h, w, _, _ in chain[1:]:
            m = h - 1 - v
            if m < 0:
                continue
            need = ballot_from_height(1, m) * 2 ** (h - m)
            if w < need:
                raise AssertionError(("T4 k=0 bound violated", D, h, w, need))
            ratio = w / need
            if worst is None or ratio < worst[0]:
                worst = (ratio, "k0", D, h)
        rows.append(("k0", D, v, chain[-1][2]))
    for s, D in BOUNDARY_S:
        chain = chain_dp((s, D), h_max)
        for h, w, _, _ in chain[1:]:
            need = ballot_from_height(s, h)
            if w < need:
                raise AssertionError(("T4 s bound violated", s, D, h, w, need))
            ratio = w / need
            if worst is None or ratio < worst[0]:
                worst = (ratio, "s", (s, D), h)
        rows.append(("s", (s, D), 0, chain[-1][2]))
    return rows, worst


def check_negative_control(h_max):
    """Toward-zero chain must drop below the ballot bound; return first h."""
    chain = chain_dp((1, 1), h_max, toward_zero=True)
    for h, w, _, _ in chain[1:]:
        if w < ballot_count(h):
            return h
    return None


def check_rejected_inputs():
    """Malformed inputs raise ValueError (not silently accepted)."""
    cases = [lambda: chain_dp((1, 1), -1), lambda: chain_dp((0, 0), 3),
             lambda: chain_dp((0, -1), 3), lambda: key_of(256, 0),
             lambda: ballot_from_height(0, 2), lambda: v2(0)]
    for i, fn in enumerate(cases):
        try:
            fn()
        except ValueError:
            continue
        raise AssertionError(("malformed input accepted", i))
    return len(cases)


def check_reproduction(cal):
    """T3: E105 f_28 values, ballot bound every row, residue tail for h <= 14."""
    for c in (0, 1, 2):
        if round(cal[c][28]["f"], 5) != E105_F28[c]:
            raise AssertionError(("E105 f_28 mismatch", c, cal[c][28]["f"]))
        for h in range(1, H_MAIN + 1):
            if cal[c][h]["w"] < ballot_count(h):
                raise AssertionError(("ballot bound violated", c, h))
            if ballot_count(h) != math.comb(h, h // 2):
                raise AssertionError(("ballot DP disagrees with binomial", h))
    diffs = {}
    for c in (0, 1, 2):
        worst = 0
        for h in range(1, H_RESIDUE + 1):
            res = round(tail_f(c, h) * (1 << h))
            w = cal[c][h]["w"]
            if not (res <= w <= res + 2 * h + 2):
                raise AssertionError(("chain vs residue tail", c, h, res, w))
            worst = max(worst, w - res)
        diffs[c] = worst
    return diffs


def self_test():
    """Small-grid controls; raise on failure, print SELF-TEST PASS."""
    for c in (0, 1, 2):
        cal = calibration(c, 10)
        ref = chain_dp((1, c), 10)
        for h in range(1, 11):
            if cal[h]["w"] != ref[h][1] or cal[h]["w"] < ballot_count(h):
                raise AssertionError(("self-test chain", c, h))
        # independent move count: average of M_h over the exact path weights
        rows = chain_dp((1, c), 10)
        m = 0
        for t in range(10):
            m += rows[t][3] / 2 ** t
        if abs(m / 10 - cal[10]["p"]) > 1e-12:
            raise AssertionError(("move density", c))
        res = round(tail_f(c, 8) * 256)
        if not (res <= cal[8]["w"] <= res + 18):
            raise AssertionError(("self-test residue tail", c, res, cal[8]["w"]))
    rows, worst = check_boundary(8)
    if len(rows) != len(BOUNDARY_K0) + len(BOUNDARY_S) or worst[0] < 1.0:
        raise AssertionError(("self-test boundary", rows))
    first = check_negative_control(12)
    if first != 1:
        raise AssertionError(("negative control", first))
    n = check_rejected_inputs()
    print(f"SELF-TEST PASS: chain DP = E105 chain_step for c=0,1,2 to h=10, "
          f"ballot bound, move density, residue tail h=8, boundary states to h=8 "
          f"(min ratio {worst[0]:.2f}), toward-zero control rejected at h={first}, "
          f"{n} malformed inputs rejected")


def main():
    cal = {}
    for c in (0, 1, 2):
        cal[c] = calibration(c, H_MAIN)
    diffs = check_reproduction(cal)

    print("E106 level-one chain, exact integer DP to h=33 "
          "(hhat_h(c) = (sqrt(pi)/2) sqrt(h) f_h(c), p_h = exact move density, "
          "R_h = sqrt(h) f_h / sqrt(2/(pi p_h))):")
    for c in (0, 1, 2):
        print(f"  c={c}:")
        for h in (16, 20, 24, 28, 30, 31, 32, 33):
            r = cal[c][h]
            print(f"    h={h:2d} f={r['f']:.5f} sqrt(h)f={r['g']:.4f} "
                  f"hhat={r['hhat']:.4f} p={r['p']:.4f} R={r['R']:.3f} "
                  f"#states={r['nstates']}")
        if c == 0:
            print("    (R_1 undefined: p_1 = 0 for even c, no move at step 0)")
        print(f"    h=33 deltas: g_33-g_32={cal[c][33]['g'] - cal[c][32]['g']:.4f}, "
              f"g_33/g_28={cal[c][33]['g'] / cal[c][28]['g']:.4f}, "
              f"hhat_33/hhat_28={cal[c][33]['hhat'] / cal[c][28]['hhat']:.4f}")

    t1 = {c: abs(cal[c][33]["hhat"] / cal[c][28]["hhat"] - 1.0) <= T1_TOL
          for c in (0, 1, 2)}
    t2 = {c: abs(cal[c][33]["R"] - 1.0) <= T2_TOL for c in (0, 1, 2)}
    print("T1 settled constant |hhat_33/hhat_28 - 1| <= 0.01:")
    print("    " + "  ".join(
        f"c={c}: {abs(cal[c][33]['hhat'] / cal[c][28]['hhat'] - 1.0):.4f} "
        f"{'PASS' if t1[c] else 'FAIL'}" for c in (0, 1, 2)))
    print("T2 lazy-walk ansatz |R_33 - 1| <= 0.10:")
    print("    " + "  ".join(
        f"c={c}: R_33={cal[c][33]['R']:.3f} {'PASS' if t2[c] else 'FAIL'}"
        for c in (0, 1, 2)))
    print(f"    R_h trend (c=0,1,2): " + " | ".join(
        f"c={c} " + ", ".join(f"h={h}:{cal[c][h]['R']:.3f}"
                              for h in (16, 24, 28, 33)) for c in (0, 1, 2)))
    print(f"T3 E105 reproduction: f_28(c)=0.72117,0.42440,0.42800 exact at 5 decimals; "
          f"ballot bound every row h<=33; chain - residue tail (2^h units) h<=14 "
          f"max {diffs[0]}, {diffs[1]}, {diffs[2]} (<= 2h+2): PASS")

    rows, worst = check_boundary(H_BOUNDARY)
    print(f"T4 boundary states to h={H_BOUNDARY}: k=0 D=1..6 and (s,D)="
          f"(2,1),(2,2),(3,1); min ratio chain/bound {worst[0]:.3f} at "
          f"{worst[1]}{worst[2]} h={worst[3]}: PASS")

    first = check_negative_control(12)
    n = check_rejected_inputs()
    print(f"negative control: toward-zero chain below ballot bound at h={first}; "
          f"{n} malformed inputs rejected")

    overall = (
        "T1 " + ("PASS" if all(t1.values()) else "FAIL") + ", T2 " +
        ("PASS" if all(t2.values()) else "FAIL") +
        ", T3 PASS, T4 PASS")
    print(f"TOTAL: {overall}")
    if all(t1.values()):
        print("verdict rule Q1 PASS: report h_cap(1,c) = hhat_33(c) within 1%: " +
              ", ".join(f"{cal[c][33]['hhat']:.4f}" for c in (0, 1, 2)))
    else:
        print("verdict rule Q1 FAIL: no h_cap value is quoted; hhat_h(c) is still "
              "rising at h=33 (see ratios above).")
    if all(t2.values()):
        print("verdict rule Q2 PASS: the move-density lazy-walk formula gives h_cap.")
    else:
        print("verdict rule Q2 FAIL: the move density does not determine h_cap; "
              "the direction-environment coupling is part of Leen's constant.")
    print("scope: finite exact DP to h=33 only (boundary h=24); the limit "
          "h_cap is Leen's Theorem 7.2, not proved or estimated here.")


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        self_test()
    else:
        main()
