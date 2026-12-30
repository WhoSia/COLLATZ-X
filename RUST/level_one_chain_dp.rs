// Exact integer-weight DP of the E106 level-one pair chain (chain_dp in
// PYTHON/level_one_constant_calibration_check.py), as a standalone std-only binary.
//
// Usage: level_one_chain_dp K0 D0 H_MAX [--toward-zero]
//
// Prints one line per h = 0..=H_MAX: "h w_h n_states odd_h", the same rows the
// Python chain_dp returns: state key = (D << 8) | k packed in i128 (arithmetic
// shifts keep the sign of D), weight w_h of 2^h in u128, (0, 0) absorbing.
// Exit 2 on invalid arguments (negative horizon, negative D or zero at k = 0,
// k out of 0..=255); exit 3 when the packed key or the 3^k table would not fit
// (then the Python caller keeps its own arbitrary-precision DP).

use std::collections::HashMap;
use std::env;
use std::hash::{BuildHasherDefault, Hasher};
use std::process::exit;
use std::time::Instant;

/// SipHash is the bottleneck on 13M packed-integer inserts; a single-word
/// multiply-rotate mixer keeps the same exact integer DP and map semantics.
#[derive(Default)]
struct MixHasher(u64);

impl Hasher for MixHasher {
    #[inline]
    fn finish(&self) -> u64 {
        self.0
    }
    #[inline]
    fn write(&mut self, bytes: &[u8]) {
        let mut h = self.0;
        for chunk in bytes.chunks(8) {
            let mut word = [0u8; 8];
            word[..chunk.len()].copy_from_slice(chunk);
            h = (h.rotate_left(5) ^ u64::from_le_bytes(word)).wrapping_mul(0x517cc1b727220a95);
        }
        self.0 = h;
    }
    #[inline]
    fn write_u64(&mut self, x: u64) {
        self.0 = (self.0.rotate_left(5) ^ x).wrapping_mul(0x517cc1b727220a95);
    }
}

type StateMap = HashMap<i128, u128, BuildHasherDefault<MixHasher>>;

// Largest k0.max(1) + h_max accepted: 3^60 and its 8-bit left shift stay in i128.
const MAX_SPAN: usize = 60;

fn pow3(k: usize) -> i128 {
    let mut r: i128 = 1;
    for _ in 0..k {
        r *= 3;
    }
    r
}

/// Successors of the pair state u = 3^k v + D (chain_step of fourier_threshold_check.py).
fn chain_step(k: i32, d: i128, p3: &[i128], toward_zero: bool) -> [(i32, i128); 2] {
    if d % 2 == 0 {
        [(k, d / 2), (k, (3 * d + 1 - p3[k as usize]) / 2)]
    } else if k == 0 {
        [(1, (3 * d + 1) / 2), (1, (1 - 3 * d) / 2)]
    } else if toward_zero {
        let x = (k - 1, (d - p3[(k - 1) as usize]) / 2);
        [x, x]
    } else {
        [(k + 1, (3 * d + 1) / 2), (k - 1, (d - p3[(k - 1) as usize]) / 2)]
    }
}

fn fail(msg: &str) -> ! {
    eprintln!("level_one_chain_dp: {}", msg);
    exit(3)
}

fn main() {
    let args: Vec<String> = env::args().collect();
    let toward_zero = args.iter().any(|a| a == "--toward-zero");
    let nums: Vec<&String> = args[1..].iter().filter(|a| !a.starts_with("--")).collect();
    if nums.len() != 3 {
        eprintln!("usage: level_one_chain_dp K0 D0 H_MAX [--toward-zero]");
        exit(2);
    }
    let k0: i64 = nums[0].parse().unwrap_or_else(|_| exit(2));
    let d0: i128 = nums[1].parse().unwrap_or_else(|_| exit(2));
    let h_max: i64 = nums[2].parse().unwrap_or_else(|_| exit(2));
    if !(0..=255).contains(&k0) || h_max < 0 || (k0 == 0 && d0 <= 0) {
        eprintln!("level_one_chain_dp: invalid start or horizon");
        exit(2);
    }
    let h_max = h_max as usize;
    let k0 = k0 as i32;
    if h_max > 100 || (k0.max(1) as usize) + h_max > MAX_SPAN {
        fail("horizon beyond the packed i128 key / 3^k table; use the Python DP");
    }
    let p3: Vec<i128> = (0..=MAX_SPAN).map(pow3).collect();
    let started = Instant::now();

    let mut states: StateMap = StateMap::default();
    states.reserve(1024);
    states.insert((d0 << 8) | k0 as i128, 1u128);
    println!("0 1 1 {}", if d0 & 1 != 0 { 1 } else { 0 });

    for h in 1..=h_max {
        let mut new: StateMap = StateMap::default();
        new.reserve(states.len() * 2);
        for (&key, &w) in states.iter() {
            let k = (key & 255) as i32;
            let d = key >> 8;
            for (kk, mut dd) in chain_step(k, d, &p3, toward_zero) {
                if kk == 0 {
                    dd = dd.abs();
                    if dd == 0 {
                        continue;
                    }
                }
                let nk = (dd << 8) | kk as i128;
                *new.entry(nk).or_insert(0) += w;
            }
        }
        states = new;
        let mut total: u128 = 0;
        let mut odd: u128 = 0;
        for (&key, &w) in states.iter() {
            total += w;
            if ((key >> 8) & 1) != 0 {
                odd += w;
            }
        }
        println!("{} {} {} {}", h, total, states.len(), odd);
    }
    eprintln!("elapsed_seconds={:.6}", started.elapsed().as_secs_f64());
}
