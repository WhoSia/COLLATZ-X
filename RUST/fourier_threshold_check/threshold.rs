//! Controls E3-E5 of PYTHON/fourier_threshold_check.py, ported to Rust.
//! Same inputs, thresholds and decision tests as the Python reference.

use crate::exact::{exp_sum, fsum, violations};

pub const GAMMAS: [f64; 6] = [0.5, 0.75, 1.0, 1.25, 1.5, 2.0];
pub const KS: [usize; 4] = [10, 100, 1000, 10000];
pub const TAU_LOG2: f64 = 4.0;

pub fn log2_3() -> f64 {
    3.0f64.log2()
}

/// Sigma(k, gamma, tau) = sum_{i<k} (log2 tau + i log2 3)^(-gamma). O(k).
pub fn threshold_sum(k: usize, gamma: f64, log2_tau: f64) -> f64 {
    let l23 = log2_3();
    let terms: Vec<f64> = (0..k)
        .map(|i| (log2_tau + i as f64 * l23).powf(-gamma))
        .collect();
    fsum(&terms)
}

/// Upper (gamma >= 1) or lower (gamma < 1) integral approximation of Sigma. O(1).
pub fn threshold_predict(k: usize, gamma: f64, log2_tau: f64) -> f64 {
    let l23 = log2_3();
    let hi = log2_tau + k as f64 * l23;
    if (gamma - 1.0).abs() < 1e-12 {
        return (hi / log2_tau).ln() / l23;
    }
    if gamma > 1.0 {
        return log2_tau.powf(-gamma) + log2_tau.powf(1.0 - gamma) / ((gamma - 1.0) * l23);
    }
    (hi.powf(1.0 - gamma) - log2_tau.powf(1.0 - gamma)) / ((1.0 - gamma) * l23)
}

/// One E3 row: (k, Sigma, integral predictor).
pub type ThresholdRow = (usize, f64, f64);
/// One E3 gamma block: (gamma, rows over KS).
pub type GammaBlock = (f64, Vec<ThresholdRow>);

/// E3: Sigma bounded for gamma > 1, log-divergent at 1, power-divergent below.
pub fn check_threshold() -> Vec<GammaBlock> {
    let mut rows: Vec<GammaBlock> = Vec::new();
    for &gamma in &GAMMAS {
        let vals: Vec<ThresholdRow> = KS
            .iter()
            .map(|&k| {
                (
                    k,
                    threshold_sum(k, gamma, TAU_LOG2),
                    threshold_predict(k, gamma, TAU_LOG2),
                )
            })
            .collect();
        let (k_last, s, p) = *vals.last().expect("threshold rows");
        if gamma > 1.0 {
            let limit = threshold_sum(200_000, gamma, TAU_LOG2);
            let tail = (TAU_LOG2 + k_last as f64 * log2_3()).powf(1.0 - gamma)
                / ((gamma - 1.0) * log2_3());
            if !(s < limit * 1.001 && limit - s <= 2.0 * tail + 1e-9) {
                panic!("gamma>1 sum not bounded: gamma={gamma} s={s} limit={limit} tail={tail}");
            }
            if s > p + 1e-9 {
                panic!("gamma>1 sum exceeds bound: gamma={gamma} s={s} p={p}");
            }
            if !(vals[0].1 < vals[1].1 && vals[1].1 < vals[2].1 && vals[2].1 < vals[3].1) {
                panic!("gamma>1 sum not increasing: gamma={gamma}");
            }
        } else if gamma == 1.0 {
            if !((s / p - 1.0).abs() < 0.25 && s > 2.0) {
                panic!("gamma=1 log growth mismatch: s={s} p={p}");
            }
        } else if !(s >= 0.9 * p && s > 10.0) {
            panic!("gamma<1 sum not diverging: gamma={gamma} s={s} p={p}");
        }
        rows.push((gamma, vals));
    }
    let tau_test: Vec<(f64, f64)> = [0.5, 1.0, 1.5]
        .iter()
        .map(|&g| (threshold_sum(500, g, 2.0), threshold_sum(500, g, 40.0)))
        .collect();
    if !tau_test.iter().all(|&(lo, hi)| hi < lo) {
        panic!("threshold sum not decreasing in tau");
    }
    let z_hi = threshold_sum(2000, 1.5, 200.0);
    let z_lo = threshold_sum(2000, 1.5, 4.0);
    if z_hi >= 0.25 * z_lo {
        panic!("gamma>1 not decaying in tau: z_hi={z_hi} z_lo={z_lo}");
    }
    rows
}

/// Deflated q-dilate factor |sin(pi q alpha)| / (q |sin(pi alpha)|). O(1).
pub fn mixed_deflated(alpha: f64, q: u64) -> f64 {
    let pi = std::f64::consts::PI;
    (pi * q as f64 * alpha).sin().abs() / (q as f64 * (pi * alpha).sin().abs())
}

/// (q, alpha) pairs with alpha = c/n_hi, q = 2^a 3^b, q alpha <= 0.1. O(288).
pub fn dilate_factors(n_hi: usize) -> Vec<(f64, u64)> {
    let mut pairs = Vec::new();
    for c in 1..=3u64 {
        let alpha = c as f64 / n_hi as f64;
        for a2 in 0..12u32 {
            for b3 in 0..8u32 {
                let q = (1u64 << a2) * 3u64.pow(b3);
                if q as f64 * alpha <= 0.1 {
                    pairs.push((alpha, q));
                }
            }
        }
    }
    pairs
}

/// E4: at x = c/N no mixed (2,3)-dilate contracts the deflated factor. O(288).
pub fn check_mixed_dilates(n_hi: usize) -> (usize, f64) {
    let factors: Vec<f64> = dilate_factors(n_hi)
        .iter()
        .map(|&(alpha, q)| mixed_deflated(alpha, q).min(1.0))
        .collect();
    let worst = factors.iter().copied().fold(f64::INFINITY, f64::min);
    if factors.len() < 10 || worst < 0.98 {
        panic!("mixed dilate contraction: count={} worst={worst}", factors.len());
    }
    (factors.len(), worst)
}

/// E5: label n mod 2 fails invariance and keeps |S_M(1/2)|/M = 1/2. O(n_max).
pub fn check_negative_control() -> (f64, f64) {
    let n_max = 972usize;
    let mut lab = vec![0u8; n_max + 1];
    for (n, slot) in lab.iter_mut().enumerate().skip(1) {
        *slot = (n & 1) as u8;
    }
    let m = (n_max - 2) / 3;
    let ratio = violations(&lab, m) as f64 / m as f64;
    if (ratio - 1.0).abs() > 1e-9 {
        panic!("n mod 2 violations ratio={ratio}");
    }
    let s = exp_sum(&lab, n_max, 0.5).abs() / n_max as f64;
    if (s - 0.5).abs() > 1e-6 {
        panic!("n mod 2 Fourier ratio s={s}");
    }
    (ratio, s)
}
