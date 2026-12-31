//! Exact integer and complex helpers for the independent Rust check of
//! PYTHON/fourier_threshold_check.py (threshold controls E1-E6).
//!
//! Standard library only. A second implementation beside the Python script:
//! the Python original stays the reference authority and is not modified.

use std::collections::HashMap;

/// Complex number holding the same IEEE doubles as Python's complex pair.
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct C {
    pub re: f64,
    pub im: f64,
}

impl C {
    pub const ZERO: C = C { re: 0.0, im: 0.0 };

    pub fn new(re: f64, im: f64) -> C {
        C { re, im }
    }

    pub fn add(self, o: C) -> C {
        C { re: self.re + o.re, im: self.im + o.im }
    }

    pub fn sub(self, o: C) -> C {
        C { re: self.re - o.re, im: self.im - o.im }
    }

    pub fn mul(self, o: C) -> C {
        C { re: self.re * o.re - self.im * o.im, im: self.re * o.im + self.im * o.re }
    }

    pub fn abs(self) -> f64 {
        self.re.hypot(self.im)
    }
}

/// Shortcut map T(n) = n/2 for even n, (3n+1)/2 for odd n.
pub fn t_short(n: u64) -> u64 {
    if n & 1 == 1 {
        (3 * n + 1) / 2
    } else {
        n / 2
    }
}

/// Ordinary Collatz map C(n) = 3n+1 for odd n, n/2 for even n.
pub fn c_map(n: u64) -> u64 {
    if n & 1 == 1 {
        3 * n + 1
    } else {
        n / 2
    }
}

/// e(x) = exp(2 pi i x) as cmath.exp(2j * pi * x) evaluates it.
pub fn e(x: f64) -> C {
    let a = 2.0 * std::f64::consts::PI * x;
    C { re: a.cos(), im: a.sin() }
}

/// mu_3(x) = 1 + e(x) + e(2x).
pub fn mu3(x: f64) -> C {
    C::new(1.0, 0.0).add(e(x)).add(e(2.0 * x))
}

/// Parity of the first C-orbit value of n below r0 (n >= 1).
pub fn label(mut n: u64, r0: u64) -> u64 {
    let mut steps = 0u32;
    while n >= r0 {
        n = c_map(n);
        steps += 1;
        if steps > 1_000_000 {
            panic!("C-orbit did not drop below r0");
        }
    }
    n & 1
}

/// True iff T^h(n) == T^h(3n+c); once equal, later iterates stay equal.
pub fn absorbed_by(n: u64, c: u64, h: u32) -> bool {
    let mut x = n;
    let mut y = 3 * n + c;
    for _ in 0..h {
        x = t_short(x);
        y = t_short(y);
    }
    x == y
}

/// f_h(c) = P_{(1,c)}(T^h(n) != T^h(3n+c)), exact over n mod 2^h. O(2^h h).
pub fn tail_f(c: u64, h: u32) -> f64 {
    let q = 1u64 << h;
    let mut count = 0u64;
    for n in 0..q {
        if !absorbed_by(n, c, h) {
            count += 1;
        }
    }
    count as f64 / q as f64
}

/// S(x) = sum_{1 <= n <= n_hi} a(n) e(x n). O(n_hi).
pub fn exp_sum(a: &[u8], n_hi: usize, x: f64) -> C {
    let mut total = C::ZERO;
    for (n, &an) in a.iter().enumerate().take(n_hi + 1).skip(1) {
        if an != 0 {
            total = total.add(e(x * n as f64));
        }
    }
    total
}

/// b(M) = sum_{c<3} #{1 <= n <= m : a(3n+c) != a(n)} in one pass. O(m).
pub fn violations(a: &[u8], m: usize) -> u64 {
    let mut counts = [0u64; 3];
    for n in 1..=m {
        let an = a[n];
        if a[3 * n] != an {
            counts[0] += 1;
        }
        if a[3 * n + 1] != an {
            counts[1] += 1;
        }
        if a[3 * n + 2] != an {
            counts[2] += 1;
        }
    }
    counts[0] + counts[1] + counts[2]
}

/// Label array a[0..n_hi+3] with a[n] = label(n, r0), a[0] = 0.
pub fn build_label(n_hi: usize, r0: u64) -> Vec<u8> {
    let mut a = vec![0u8; n_hi + 4];
    for (n, slot) in a.iter_mut().enumerate().skip(1) {
        *slot = label(n as u64, r0) as u8;
    }
    a
}

/// Memoized b(M) over the label array, one O(M) scan per new argument.
pub struct MemoB<'a> {
    a: &'a [u8],
    cache: HashMap<usize, u64>,
}

impl<'a> MemoB<'a> {
    pub fn new(a: &'a [u8]) -> Self {
        MemoB { a, cache: HashMap::new() }
    }

    pub fn b(&mut self, m: usize) -> u64 {
        if let Some(&v) = self.cache.get(&m) {
            return v;
        }
        let v = violations(self.a, m);
        self.cache.insert(m, v);
        v
    }
}

/// Exact summation of finite doubles following CPython's math.fsum
/// (Shewchuk partials and the final rounding step).
pub fn fsum(values: &[f64]) -> f64 {
    let mut partials: Vec<f64> = Vec::new();
    for &v in values {
        let mut x = v;
        let mut i = 0usize;
        for j in 0..partials.len() {
            let mut y = partials[j];
            if x.abs() < y.abs() {
                std::mem::swap(&mut x, &mut y);
            }
            let hi = x + y;
            let lo = y - (hi - x);
            if lo != 0.0 {
                partials[i] = lo;
                i += 1;
            }
            x = hi;
        }
        partials.truncate(i);
        if x != 0.0 {
            partials.push(x);
        }
    }
    let mut n = partials.len();
    if n == 0 {
        return 0.0;
    }
    let mut hi = partials[n - 1];
    n -= 1;
    if n > 0 {
        let mut lo = 0.0;
        while n > 0 {
            let x = hi;
            n -= 1;
            let y = partials[n];
            hi = x + y;
            lo = y - (hi - x);
            if lo != 0.0 {
                break;
            }
        }
        if n > 0
            && ((lo < 0.0 && partials[n - 1] < 0.0) || (lo > 0.0 && partials[n - 1] > 0.0))
        {
            let y = lo * 2.0;
            let x = hi + y;
            let yr = x - hi;
            if y == yr {
                hi = x;
            }
        }
    }
    hi
}
