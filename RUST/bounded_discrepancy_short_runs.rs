// Independent replay of PYTHON/bounded_discrepancy_short_runs.py checks K1-K2
// (word construction, slope, exact discrepancy, primitivity, max agreement run).
// std only. Different algorithm: direct byte scan over 2n positions per shift
// instead of bit masks. Usage: bdsr  -> prints one line per case and a summary.
fn splitmix(state: &mut u64) -> u64 {
    *state = state.wrapping_add(0x9E3779B97F4A7C15);
    let mut z = *state;
    z = (z ^ (z >> 30)).wrapping_mul(0xBF58476D1CE4E5B9);
    z = (z ^ (z >> 27)).wrapping_mul(0x94D049BB133111EB);
    z ^ (z >> 31)
}

// largest u with 3^u < 2^n, i.e. u < n*log_3 2; exact via comparison of
// u*ln3 and n*ln2 is not exact, so use the integer test on base-2^32 limbs.
fn pow_lt(n: usize, u: usize) -> bool {
    // compute 3^u as big integer in u32 limbs and compare with 2^n
    let mut a: Vec<u64> = vec![1];
    for _ in 0..u {
        let mut carry = 0u64;
        for x in a.iter_mut() {
            let v = *x * 3 + carry;
            *x = v & 0xFFFF_FFFF;
            carry = v >> 32;
        }
        if carry > 0 {
            a.push(carry);
        }
    }
    // bit length of 3^u
    let top = *a.last().unwrap();
    let bits = (a.len() - 1) * 32 + (64 - top.leading_zeros() as usize);
    bits <= n // 3^u < 2^n  <=>  bitlen(3^u) <= n (3^u is never a power of 2)
}

fn main() {
    let cases: [(usize, u64); 6] = [(601, 1), (1009, 2), (2003, 3), (4001, 4), (1009, 5), (2003, 6)];
    let mut fails = 0;
    for &(n, seed) in cases.iter() {
        let mut u = 0;
        while pow_lt(n, u + 1) {
            u += 1;
        }
        let c: Vec<u8> = (0..n).map(|i| (((i + 1) * u) / n - (i * u) / n) as u8).collect();
        let mut w = c.clone();
        let mut st = seed;
        for i in 1..n {
            let bit = splitmix(&mut st) & 1;
            if c[i] == 0 && c[i - 1] == 1 && bit == 1 {
                w[i - 1] = 0;
                w[i] = 1;
            }
        }
        let ones: usize = w.iter().map(|&b| b as usize).sum();
        // exact n*d
        let (mut s, mut lo, mut hi) = (0i64, i64::MAX, i64::MIN);
        for i in 0..n {
            let v = (n as i64) * s - (i as i64) * (u as i64);
            lo = lo.min(v);
            hi = hi.max(v);
            s += w[i] as i64;
        }
        let nd = hi - lo;
        let mut gmax = 0usize;
        let mut arg = 0usize;
        for h in 1..n {
            let mut run = 0usize;
            let mut best = 0usize;
            for j in 0..2 * n {
                if w[j % n] == w[(j + h) % n] {
                    run += 1;
                    if run > best {
                        best = run;
                    }
                } else {
                    run = 0;
                }
            }
            let g = best.min(n);
            if g > gmax {
                gmax = g;
                arg = h;
            }
        }
        let bound = 6.0 * (n as f64).log2() + 12.0;
        let ok = ones == u && nd < 2 * n as i64 && gmax < n && (gmax as f64) < bound;
        if !ok {
            fails += 1;
        }
        println!("n={} u={} seed={} nd={} max_g={} argmax_h={} ok={}", n, u, seed, nd, gmax, arg, ok);
    }
    println!("CASES 6 FAIL {}", fails);
    if fails > 0 {
        std::process::exit(1);
    }
}
