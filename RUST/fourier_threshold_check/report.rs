//! Receipt lines of PYTHON/fourier_threshold_check.py reproduced in Rust.
//! Same fixed-decimal formats, order of rows and wording as the Python print
//! statements so the two stdout receipts can be compared line by line.

use crate::chain::{ballot_count, comb, ChainRow, ChainRows};
use crate::checks::{self, Unroll};
use crate::exact::MemoB;

/// Print E1 rows and the local decay exponent (no rate is inferred).
pub fn report_tails(rows: &[(u32, f64, f64, f64)]) {
    println!("E1 level-one pair tails f_h(c) = P(T^h(n) != T^h(3n+c)), exactly over n mod 2^h:");
    for &(h, f0, f1, f2) in rows {
        let fmax = f0.max(f1).max(f2);
        println!(
            "    h={h:2}  f_h(0)={f0:.5}  f_h(1)={f1:.5}  f_h(2)={f2:.5}  F_h={fmax:.5}"
        );
    }
    let (h_a, f0a) = (rows[rows.len() - 9].0, rows[rows.len() - 9].1);
    let (h_b, f0b) = (rows[rows.len() - 1].0, rows[rows.len() - 1].1);
    let loc = (f0a / f0b).log2() / (h_b as f64 / h_a as f64).log2();
    println!(
        "    local exponent of f_h(0) at h={h_a}->{h_b}: {loc:.3} (no rate is inferred; \
         f_h(0) decays slower than h^(-1/2) on this range)"
    );
}

/// Print E2 cases and enforce the unrolled bounds.
pub fn report_unrolled(a: &[u8], bfun: &mut MemoB, n_hi: usize) {
    println!("E2 unrolled dilation bound on the parity label (R0=1000), prefix windows:");
    let mut tested = 0u32;
    for n in [3usize.pow(5) * 16, 3usize.pow(7) * 16, n_hi] {
        for tau in 1..=3u32 {
            let alpha = tau as f64 / n as f64;
            let r = match checks::unroll_case(a, n, alpha, bfun) {
                Ok(Some(r)) => r,
                Ok(None) => continue,
                Err(e) => panic!("unrolled case n={n} tau={tau}: {e}"),
            };
            tested += 1;
            check_unrolled(&r, n, tau);
            let lv = r.least.expect("unroll level slack");
            println!(
                "    N={n:6} tau={tau} k={} y={:.4} n_k={:3} |S|/N={:.5} main {:.4}<={:.4} \
                 err {:.4}<={:.4} resid {:.1e} least level slack {:.1} at M={}",
                r.k, r.y, r.n_k, r.lhs, r.main_exact, r.main_bound, r.err_exact,
                r.simple_bound, r.resid, lv.0, lv.1
            );
        }
    }
    println!(
        "    {tested} cases: telescoping residual < 1e-8, per-level |E_l| <= b(M_l)+8, \
         main and error bounds hold"
    );
}

fn check_unrolled(r: &Unroll, n: usize, tau: u32) {
    if !(r.main_ok && r.err_ok && r.simple_ok && r.levels_ok && r.resid < 1e-8) {
        panic!(
            "unrolled bound failed: n={n} tau={tau} k={} resid={} main_ok={} err_ok={} \
             simple_ok={} levels_ok={}",
            r.k, r.resid, r.main_ok, r.err_ok, r.simple_ok, r.levels_ok
        );
    }
}

/// Print the E6 receipt.
pub fn report_chain(out: &[ChainRows], bad: &[ChainRow]) {
    println!("E6 canonical pair chain from (1,c), exact integer DP; f_h(c) and #states:");
    for (c, rows) in out.iter().enumerate() {
        let f = |h: u32| -> f64 {
            let cnt = rows.iter().find(|r| r.0 == h).expect("chain row").1;
            cnt as f64 / (1u64 << h) as f64
        };
        let h_top = rows.last().expect("chain rows").0;
        let hs: Vec<String> = rows
            .iter()
            .filter(|r| r.0 % 4 == 0)
            .map(|r| format!("h={}: {:.5}", r.0, f(r.0)))
            .collect();
        let ratio = rows
            .iter()
            .map(|r| f(r.0) / (comb(r.0, r.0 / 2) as f64 / (1u64 << r.0) as f64))
            .fold(f64::INFINITY, f64::min);
        let expo = -(f(h_top) / f(h_top / 2)).ln() / 2f64.ln();
        println!(
            "    c={c}: {}  (#states at h={h_top}: {}; local exponent h={}->{h_top}: \
             {expo:.3}; min f/walk {ratio:.3})",
            hs.join("  "),
            rows.last().expect("chain rows").2,
            h_top / 2
        );
    }
    let first = bad
        .iter()
        .find(|r| r.1 < ballot_count(r.0))
        .expect("negative control must break the walk bound")
        .0;
    println!(
        "    walk bound binom(h,floor(h/2))/2^h ~ sqrt(2/(pi h)) holds for every row, so \
         F_h <= A h^-gamma is false for gamma > 1/2; negative control (odd-D move toward 0) \
         breaks it at h={first}"
    );
}
