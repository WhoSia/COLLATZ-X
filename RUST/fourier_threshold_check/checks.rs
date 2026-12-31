//! Controls E1 and E2 of PYTHON/fourier_threshold_check.py, ported to Rust.
//! Same inputs, thresholds and decision tests as the Python reference.

use crate::exact::{self, exp_sum, fsum, tail_f, MemoB, C};

pub const R0: u64 = 1000;

/// E1: tails f_h(c) for h = 2..h_max and the absorption monotonicity check.
pub fn check_tails(h_max: u32) -> Vec<(u32, f64, f64, f64)> {
    let mut rows = Vec::new();
    for h in 2..=h_max {
        rows.push((h, tail_f(0, h), tail_f(1, h), tail_f(2, h)));
    }
    for &(h, f0, f1, f2) in &rows {
        if !(0.0..=1.0).contains(&f0)
            || !(0.0..=1.0).contains(&f1)
            || !(0.0..=1.0).contains(&f2)
        {
            panic!("tail out of range at h={h}");
        }
    }
    let &(h_last, f0_last, f1_last, _) = rows.last().expect("tail rows");
    if h_last != h_max || f0_last <= 0.5 || f1_last <= 0.3 {
        panic!("last tail row missing or decayed too fast at h={h_last}");
    }
    for c in 0..3u64 {
        for n in 0..(1u64 << 4) {
            let (mut x, mut y, mut hit) = (n, 3 * n + c, false);
            for _ in 0..5 {
                if x == y {
                    hit = true;
                }
                x = exact::t_short(x);
                y = exact::t_short(y);
            }
            if hit != exact::absorbed_by(n, c, 4) {
                panic!("absorption is not monotone at c={c}, n={n}");
            }
        }
    }
    rows
}

/// k = floor(log_3(1/(2 alpha))) and y = 3^k alpha in [1/6, 1/2). O(1).
pub fn terminal_frequency(alpha: f64) -> Result<(usize, f64), String> {
    if alpha <= 0.0 || alpha > 0.5 {
        return Err(format!("frequency out of (0, 1/2]: {alpha}"));
    }
    let mut k = ((1.0 / (2.0 * alpha)).ln() / 3.0f64.ln()).floor() as i64;
    if k < 0 {
        k = 0;
    }
    let k = k as usize;
    let y = alpha * 3f64.powi(k as i32);
    if !(1.0 / 6.0 - 1e-12..0.5 + 1e-12).contains(&y) {
        panic!("terminal frequency out of [1/6, 1/2): {y}");
    }
    Ok((k, y))
}

/// One unrolling level at a time: (ws, acc) plus the least-slack level.
pub fn level_data(
    a: &[u8],
    nl: &[usize],
    alpha: f64,
    bfun: &mut MemoB,
) -> (C, C, Option<(f64, usize, u64)>) {
    let mut ws = C::new(1.0, 0.0);
    let mut acc = C::ZERO;
    let mut least: Option<(f64, usize, u64)> = None;
    let mut x = alpha;
    for l in 0..nl.len() - 1 {
        let m3 = exact::mu3(x);
        let el = exp_sum(a, nl[l], x).sub(m3.mul(exp_sum(a, nl[l + 1], 3.0 * x)));
        let bnd = bfun.b(nl[l + 1]) + 8;
        let slack = bnd as f64 - el.abs();
        if least.is_none_or(|lv| slack < lv.0) {
            least = Some((slack, nl[l + 1], bnd));
        }
        acc = acc.add(ws.mul(el));
        ws = ws.mul(m3);
        x *= 3.0;
    }
    (ws, acc, least)
}

/// Outcome of one E2 unroll case.
pub struct Unroll {
    pub k: usize,
    pub y: f64,
    pub n_k: usize,
    pub resid: f64,
    pub lhs: f64,
    pub main_exact: f64,
    pub main_bound: f64,
    pub err_exact: f64,
    pub simple_bound: f64,
    pub main_ok: bool,
    pub err_ok: bool,
    pub simple_ok: bool,
    pub levels_ok: bool,
    pub least: Option<(f64, usize, u64)>,
}

/// E2: unroll (4.3) from n_hi at frequency alpha (0 < alpha <= 1/2, n_hi >= 3).
pub fn unroll_case(
    a: &[u8],
    n_hi: usize,
    alpha: f64,
    bfun: &mut MemoB,
) -> Result<Option<Unroll>, String> {
    if n_hi < 3 {
        return Err(format!("window too short: {n_hi}"));
    }
    let (k, y) = terminal_frequency(alpha)?;
    let mut nl = vec![n_hi];
    for _ in 0..k {
        nl.push(nl[nl.len() - 1] / 3);
    }
    if nl[k] < 1 {
        return Ok(None);
    }
    let (ws, acc, least) = level_data(a, &nl, alpha, bfun);
    let s_top = exp_sum(a, n_hi, alpha);
    let s_bot = exp_sum(a, nl[k], y);
    let sin_x = (std::f64::consts::PI * alpha).sin().abs();
    let mut err_terms = Vec::with_capacity(k);
    let mut simple_terms = Vec::with_capacity(k);
    for l in 0..k {
        let m = nl[l + 1];
        let bnd = bfun.b(m) + 8;
        let p3 = 3f64.powi(l as i32);
        err_terms.push(
            (std::f64::consts::PI * p3 * alpha).sin().abs() / sin_x * bnd as f64 / n_hi as f64,
        );
        simple_terms.push(bnd as f64 / m as f64);
    }
    let err_bound = fsum(&err_terms);
    let simple_bound = (std::f64::consts::PI / 2.0) * fsum(&simple_terms);
    let main_exact = ws.abs() * s_bot.abs() / n_hi as f64;
    let err_exact = acc.abs() / n_hi as f64;
    let main_bound = (std::f64::consts::PI / 2.0) * s_bot.abs() / nl[k] as f64;
    let resid = s_top.sub(ws.mul(s_bot).add(acc)).abs();
    let main_ok = main_exact <= main_bound + 1e-9;
    let err_ok = err_exact <= err_bound + 1e-9;
    let simple_ok = err_exact <= simple_bound + 1e-9;
    let levels_ok = match least {
        None => true,
        Some(lv) => lv.0 >= 0.0,
    };
    Ok(Some(Unroll {
        k,
        y,
        n_k: nl[k],
        resid,
        lhs: s_top.abs() / n_hi as f64,
        main_exact,
        main_bound,
        err_exact,
        simple_bound,
        main_ok,
        err_ok,
        simple_ok,
        levels_ok,
        least,
    }))
}
