//! Independent Rust check of the finite threshold controls E1-E6 in
//! PYTHON/fourier_threshold_check.py (RESEARCH/OFFSET_ONE_REDUCTION.md
//! Corollary 5; BARRIERS/E105.md).
//!
//! Second implementation beside the Python reference, std only: same fixed
//! inputs, same exact integer arithmetic and decision tests, and the same
//! receipt text. The Python original stays the reference authority and is not
//! modified. Finite controls only; no theorem is proved by computation.
//!
//! Usage: fourier_threshold_check [--self-test]

mod chain;
mod checks;
mod exact;
mod report;
mod threshold;

fn run_main() {
    let rows = checks::check_tails(16);
    report::report_tails(&rows);

    let n_hi = 3usize.pow(8) * 16;
    let a = exact::build_label(n_hi, checks::R0);
    let mut bfun = exact::MemoB::new(&a);
    report::report_unrolled(&a, &mut bfun, n_hi);

    println!("E3 threshold sums Sigma(k,gamma,tau), log2 tau = 4: bounded iff gamma > 1");
    for (gamma, vals) in threshold::check_threshold() {
        let parts: Vec<String> = vals
            .iter()
            .map(|(k, s, p)| format!("k={k}: {s:.4} (int {p:.4})"))
            .collect();
        println!("    gamma={gamma:4.2}  {}", parts.join("  "));
    }

    let (count, worst) = threshold::check_mixed_dilates(n_hi);
    println!(
        "E4 mixed (2,3)-dilates at x=c/N: {count} factors with q x <= 0.1, minimum deflated \
         factor {worst:.5} (no contraction; self-similar)"
    );

    let (ratio, s) = threshold::check_negative_control();
    println!(
        "E5 negative control label n mod 2: b(M)/M={ratio:.3}, |S_M(1/2)|/M={s:.4} (no decay)"
    );

    let (out, bad) = chain::check_chain_lower_bound(28, 14);
    report::report_chain(&out, &bad);
    println!(
        "TOTAL PASS: threshold controls E1-E6; the corollary is a derivation in the note, \
         not a computation"
    );
}

fn self_test() {
    let rows = checks::check_tails(8);
    let &(_, f0, f1, f2) = rows.last().expect("self-test rows");
    if !(f1 > 0.0 && f1 < 1.0) {
        panic!("self-test tail f1={f1}");
    }
    let n_hi = 3usize.pow(4) * 8;
    let a = exact::build_label(n_hi, checks::R0 / 10);
    let mut bfun = exact::MemoB::new(&a);
    let r = checks::unroll_case(&a, n_hi, 1.0 / n_hi as f64, &mut bfun)
        .expect("self-test frequency")
        .expect("self-test unroll row");
    if !(r.main_ok && r.err_ok && r.levels_ok && r.resid < 1e-8) {
        panic!("self-test unrolled bound failed: resid={}", r.resid);
    }
    threshold::check_threshold();
    let (count, worst) = threshold::check_mixed_dilates(n_hi);
    threshold::check_negative_control();
    let (out, _) = chain::check_chain_lower_bound(10, 8);
    let rejected = checks::unroll_case(&a, n_hi, 0.75, &mut bfun).is_err();
    if !rejected {
        panic!("frequency 0.75 was not rejected");
    }
    let f10_1 = out[1].last().expect("chain row").1 as f64 / 1024.0;
    println!(
        "SELF-TEST PASS: tails to h=8 (f_8={f0:.4},{f1:.4},{f2:.4}), unrolled k={} (resid {:.1e}), \
         threshold sums, {count} mixed dilates (min {worst:.4}), negative control, chain walk \
         bound to h=10 (f_10(1)={f10_1:.4}), malformed input rejected",
        r.k, r.resid
    );
}

fn main() {
    if std::env::args().skip(1).any(|a| a == "--self-test") {
        self_test();
    } else {
        run_main();
    }
}

#[cfg(test)]
mod tests {
    use crate::chain;
    use crate::exact;

    #[test]
    fn tail_values_match_the_python_reference() {
        assert_eq!(exact::tail_f(0, 4), 0.9375);
        assert_eq!(exact::tail_f(1, 4), 0.5);
        assert_eq!(exact::tail_f(2, 4), 0.5625);
    }

    #[test]
    fn chain_rows_match_the_python_reference() {
        assert_eq!(
            chain::chain_tails(0, 6, false),
            vec![(1, 2, 2), (2, 4, 4), (3, 8, 7), (4, 16, 11), (5, 31, 16), (6, 60, 24)]
        );
        assert_eq!(
            chain::chain_tails(1, 6, false),
            vec![(1, 1, 1), (2, 2, 2), (3, 4, 4), (4, 8, 8), (5, 16, 15), (6, 32, 26)]
        );
    }

    #[test]
    fn chain_step_matches_the_python_reference() {
        assert_eq!(chain::chain_step(0, 1, false), [(1, 2), (1, -1)]);
        assert_eq!(chain::chain_step(1, 1, false), [(2, 2), (0, 0)]);
        assert_eq!(chain::chain_step(2, 3, false), [(3, 5), (1, 0)]);
        assert_eq!(chain::chain_step(3, 5, true), [(2, -2), (2, -2)]);
        assert_eq!(chain::chain_step(2, -3, false), [(3, -4), (1, -3)]);
    }

    #[test]
    fn ballot_counts_match_binomial_half() {
        for h in 0..=12u32 {
            assert_eq!(chain::ballot_count(h) as u128, chain::comb(h, h / 2));
        }
        assert_eq!(chain::ballot_count(10), 252);
    }

    #[test]
    fn label_and_fsum_match_the_python_reference() {
        let labels: Vec<u64> = (1000..=1010).map(|n| exact::label(n, 1000)).collect();
        assert_eq!(labels, vec![0, 1, 1, 1, 0, 0, 1, 1, 0, 1, 1]);
        assert_eq!(exact::fsum(&[1.0e16, 1.0, 1.0, -1.0e16]), 2.0);
    }
}
