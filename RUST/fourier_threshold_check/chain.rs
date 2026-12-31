//! E6 canonical pair chain DP of PYTHON/fourier_threshold_check.py in Rust:
//! exact integer weights on packed (D, k) states, the ballot walk lower bound
//! and the residue-tail cross-check.

use std::collections::HashMap;
use std::hash::{BuildHasherDefault, Hasher};

use crate::exact::tail_f;

/// Single-word multiply-rotate mixer for packed i128 state keys.
#[derive(Default)]
struct MixHasher(i128);

impl Hasher for MixHasher {
    #[inline]
    fn finish(&self) -> u64 {
        self.0 as u64
    }
    #[inline]
    fn write(&mut self, bytes: &[u8]) {
        let mut h = self.0 as u64;
        for chunk in bytes.chunks(8) {
            let mut word = [0u8; 8];
            word[..chunk.len()].copy_from_slice(chunk);
            h = (h.rotate_left(5) ^ u64::from_le_bytes(word)).wrapping_mul(0x517cc1b727220a95);
        }
        self.0 = h as i128;
    }
    #[inline]
    fn write_i128(&mut self, x: i128) {
        let u = x as u128;
        let h = (u as u64) ^ ((u >> 64) as u64);
        self.0 = h.wrapping_mul(0x517cc1b727220a95) as i128;
    }
}

type StateMap = HashMap<i128, u64, BuildHasherDefault<MixHasher>>;

/// (h, 2^h f_h(c), #states) row of the chain DP.
pub type ChainRow = (u32, u64, usize);
/// Chain DP rows of one start c.
pub type ChainRows = Vec<ChainRow>;

fn pow3(k: usize) -> i128 {
    let mut r: i128 = 1;
    for _ in 0..k {
        r *= 3;
    }
    r
}

/// Successors of the pair state u = 3^k v + D (chain_step of the Python check).
/// k >= 0 is |s|; at k = 0 the sign of D is irrelevant, so D is stored as |D|.
pub fn chain_step(k: usize, d: i128, toward_zero: bool) -> [(usize, i128); 2] {
    let succ = if d % 2 == 0 {
        [(k, d / 2), (k, (3 * d + 1 - pow3(k)) / 2)]
    } else if k == 0 {
        [(1, (3 * d + 1) / 2), (1, (1 - 3 * d) / 2)]
    } else if toward_zero {
        let s = (k - 1, (d - pow3(k - 1)) / 2);
        [s, s]
    } else {
        [(k + 1, (3 * d + 1) / 2), (k - 1, (d - pow3(k - 1)) / 2)]
    };
    let fix = |(kk, dd): (usize, i128)| -> (usize, i128) {
        if kk == 0 {
            (0, dd.abs())
        } else {
            (kk, dd)
        }
    };
    [fix(succ[0]), fix(succ[1])]
}

/// [(h, 2^h f_h(c), #states)] for the chain from (1, c); (0, 0) is absorbing.
pub fn chain_tails(c: i128, h_max: u32, toward_zero: bool) -> ChainRows {
    let mut states: StateMap = StateMap::default();
    states.reserve(1024);
    states.insert((c << 8) | 1, 1u64);
    let mut rows = Vec::with_capacity(h_max as usize);
    for h in 1..=h_max {
        let mut new: StateMap = StateMap::default();
        new.reserve(states.len() * 2);
        for (&key, &w) in states.iter() {
            let k = (key & 255) as usize;
            let d = key >> 8;
            for (kk, dd) in chain_step(k, d, toward_zero) {
                if kk == 0 && dd == 0 {
                    continue;
                }
                let nk = (dd << 8) | kk as i128;
                *new.entry(nk).or_insert(0) += w;
            }
        }
        states = new;
        let total: u64 = states.values().sum();
        rows.push((h, total, states.len()));
    }
    rows
}

/// #{+-1 paths of length h from 1 that never hit 0}, by DP (no binomial formula).
pub fn ballot_count(h: u32) -> u64 {
    let n = h as usize;
    let mut dist = vec![0u64; n + 3];
    dist[1] = 1;
    for _ in 0..h {
        let mut new = vec![0u64; n + 3];
        for pos in 1..=n + 1 {
            let w = dist[pos];
            if w == 0 {
                continue;
            }
            if pos >= 2 {
                new[pos - 1] += w;
            }
            new[pos + 1] += w;
        }
        dist = new;
    }
    dist.iter().sum()
}

/// Exact binomial coefficient C(n, k) in u128.
pub fn comb(n: u32, k: u32) -> u128 {
    let k = k.min(n - k);
    let mut r: u128 = 1;
    for i in 0..k {
        r = r * (n - i) as u128 / (i + 1) as u128;
    }
    r
}

/// E6: chain tails, domination of the residue tails, and the walk lower bound.
pub fn check_chain_lower_bound(h_max: u32, h_residue: u32) -> (Vec<ChainRows>, ChainRows) {
    let mut out = Vec::new();
    for c in 0..=2i128 {
        let rows = chain_tails(c, h_max, false);
        for &(h, cnt, _) in &rows {
            let walk = ballot_count(h);
            if walk as u128 != comb(h, h / 2) {
                panic!("ballot DP disagrees with binomial at c={c}, h={h}");
            }
            if cnt < walk {
                panic!("walk lower bound violated at c={c}, h={h}: cnt={cnt} walk={walk}");
            }
            let lhs = (cnt as u128) * (cnt as u128) * 2 * (h as u128);
            let rhs = 1u128 << (2 * h);
            if h >= 2 && lhs < rhs {
                panic!("f_h(c) < 1/sqrt(2h) at c={c}, h={h}");
            }
            if h <= h_residue {
                let res = (tail_f(c as u64, h) * (1u64 << h) as f64).round_ties_even() as u64;
                if res > cnt || cnt > res + 2 * h as u64 + 2 {
                    panic!("chain vs residue tail at c={c}, h={h}: cnt={cnt} res={res}");
                }
            }
        }
        out.push(rows);
    }
    let bad = chain_tails(1, 12, true);
    if bad.iter().all(|&(h, cnt, _)| cnt >= ballot_count(h)) {
        panic!("negative control: toward-zero chain kept the walk bound");
    }
    (out, bad)
}
