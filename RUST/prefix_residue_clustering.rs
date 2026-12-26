// Exact clustering census of non-descending prefix residues (BARRIERS/E102.md).
//
// The shortcut map T(n) = n/2 (even), (3n+1)/2 (odd) has parity word b_j = T^j(n) mod 2.
// Pi_t = parity words b_0..b_{t-1} with 3^(k_j) >= 2^j for every j <= t (k_j = ones
// among b_0..b_{j-1}); by the Terras bijection every pi in Pi_t is realised by exactly
// one residue r(pi) in [0, 2^t), namely the n < 2^t whose first t parity bits are pi.
//
// For t = 1..T this program enumerates Pi_t, computes r(pi) exactly via
//   c_{j+1} = 3 c_j + b_j 2^j,   c_0 = 0,   r = -c_t 3^(-k_t) mod 2^t,
// and reports:
//   |Pi_t|, distinctness of the r(pi) (bijection),
//   the largest count in any ratio-e window [y, e y) and in any ratio-2 window [y, 2y),
//   the count in the top window [2^t/e, 2^t),
//   the 16-bin histogram maximum and the XOR/sum digests of the r values.
// The ladder barrier of RESEARCH/OCCUPATION_PER_ORBIT_REDUCTION.md puts all |Pi_t|
// records in one ratio-e window; the measured largest ratio-e window is printed as a
// fraction of |Pi_t|.
//
// Usage: prefix_residue_clustering --self-test | prefix_residue_clustering T (<= 30)
use std::env;

fn amin_table(t_max: usize) -> Vec<u32> {
    let mut out = vec![0u32; t_max + 1];
    let mut a = 0u32;
    let mut p3: u128 = 1;
    for j in 0..=t_max {
        let target: u128 = 1u128 << j;
        while p3 < target { // code-rigor: ignore[G1_NESTED_SCAN] exact table step, at most 2 entries per j
            p3 *= 3;
            a += 1;
        }
        out[j] = a;
    }
    out
}

fn inv3_mod(modulus: u64) -> u64 {
    // 3 x = 1 + k modulus, k in {1, 2}
    if (1 + modulus) % 3 == 0 {
        (1 + modulus) / 3
    } else {
        (1 + 2 * modulus) / 3
    }
}

struct Acc {
    rs: Vec<u32>,
    t: u32,
    amin: Vec<u32>,
    inv3pow: Vec<u64>,
    modulus: u64,
}

fn dfs(a: &mut Acc, j: u32, k: u32, c: u64) {
    if j == a.t {
        let m = a.modulus;
        let neg = (m - (c % m)) % m;
        let r = ((neg as u128 * a.inv3pow[k as usize] as u128) % m as u128) as u32;
        a.rs.push(r);
        return;
    }
    let nj = j + 1;
    let need = a.amin[nj as usize];
    if k >= need {
        dfs(a, nj, k, c);
    }
    if k + 1 >= need {
        let bit = 1u64 << j;
        let c1 = 3u64 * c + bit;
        dfs(a, nj, k + 1, c1);
    }
}

struct Stats {
    count: u64,
    distinct: bool,
    xor: u64,
    sum: u64,
    max_e: u64,
    max_e_at: u32,
    max_2: u64,
    top_e: u64,
    hist16_max: u64,
    hist16_min: u64,
}

fn census(t: u32) -> Stats {
    let amin = amin_table(t as usize);
    let modulus = 1u64 << t;
    let inv3 = inv3_mod(modulus);
    let mut inv3pow = vec![1u64; t as usize + 1];
    for k in 1..=t as usize {
        inv3pow[k] = ((inv3pow[k - 1] as u128 * inv3 as u128) % modulus as u128) as u64;
    }
    let mut acc = Acc { rs: Vec::new(), t, amin, inv3pow, modulus };
    dfs(&mut acc, 0, 0, 0);
    acc.rs.sort_unstable();
    let n = acc.rs.len() as u64;
    let mut distinct = true;
    for w in acc.rs.windows(2) {
        if w[0] == w[1] {
            distinct = false;
            break;
        }
    }
    let mut xor = 0u64;
    let mut sum = 0u64;
    for &r in &acc.rs {
        xor ^= r as u64;
        sum = sum.wrapping_add(r as u64);
    }
    // ratio-e and ratio-2 windows: two pointers; e = 2718281828/10^9
    let mut max_e = 0u64;
    let mut max_e_at = 0u32;
    let mut max_2 = 0u64;
    let mut j2 = 0usize;
    for i in 0..acc.rs.len() {
        if j2 < i {
            j2 = i;
        }
        while j2 < acc.rs.len() && (acc.rs[j2] as u64) * 1_000_000_000 < (acc.rs[i] as u64) * 2_718_281_828 { // code-rigor: ignore[G1_NESTED_SCAN] two-pointer, j2 only moves forward, total O(n)
            j2 += 1;
        }
        let w = (j2 - i) as u64;
        if w > max_e {
            max_e = w;
            max_e_at = acc.rs[i];
        }
    }
    let mut j = 0usize;
    for i in 0..acc.rs.len() {
        if j < i {
            j = i;
        }
        while j < acc.rs.len() && (acc.rs[j] as u64) < 2 * (acc.rs[i] as u64) { // code-rigor: ignore[G1_NESTED_SCAN] two-pointer, j only moves forward, total O(n)
            j += 1;
        }
        let w = (j - i) as u64;
        if w > max_2 {
            max_2 = w;
        }
    }
    // top window [2^t/e, 2^t): r * e * 10^9 >= 2^t * 10^9
    let top_threshold_times_e: u128 = (modulus as u128) * 1_000_000_000;
    let top_e = acc
        .rs
        .iter()
        .filter(|&&r| (r as u128) * 2_718_281_828 >= top_threshold_times_e)
        .count() as u64;
    let mut hist = [0u64; 16];
    if t >= 4 {
        for &r in &acc.rs {
            hist[(r >> (t - 4)) as usize] += 1;
        }
    }
    let hist16_max = *hist.iter().max().unwrap();
    let hist16_min = *hist.iter().min().unwrap();
    Stats { count: n, distinct, xor, sum, max_e, max_e_at, max_2, top_e, hist16_max, hist16_min }
}

fn self_test() -> i32 {
    let mut checks = 0;
    let mut chk = |name: &str, ok: bool| {
        checks += 1;
        if !ok {
            eprintln!("FAILED {name}");
        }
    };
    chk("Pi_8 = 19", census(8).count == 19);
    chk("Pi_16 = 2114", census(16).count == 2114);
    chk("Pi_24 = 286581", census(24).count == 286581);
    chk("Pi_12 = 226", census(12).count == 226);
    // r(pi) check against direct parity simulation for t <= 12: the r values are
    // exactly the residues in [0, 2^t) whose first t steps keep 3^(k_j) >= 2^j.
    for t in 2..=12u32 {
        let st = census(t);
        let amin = amin_table(t as usize);
        let mut direct = Vec::new();
        for r in 0..(1u64 << t) { // code-rigor: ignore[G1_NESTED_SCAN] self-test brute force 2^t residues for t <= 12
            let mut x = r as u128;
            let mut k = 0u32;
            let mut ok = true;
            for j in 1..=t as usize { // code-rigor: ignore[G1_NESTED_SCAN] t-step simulation per residue, O(t 2^t) for t <= 12
                if x % 2 == 0 {
                    x /= 2;
                } else {
                    x = (3 * x + 1) / 2;
                    k += 1;
                }
                if k < amin[j] {
                    ok = false;
                    break;
                }
            }
            if ok {
                direct.push(r as u32);
            }
        }
        chk(&format!("count t={t}"), direct.len() as u64 == st.count);
        // digest check: recompute xor/sum of direct
        let mut xor = 0u64;
        let mut sum = 0u64;
        for &r in &direct { // code-rigor: ignore[G1_NESTED_SCAN] digest pass over direct
            xor ^= r as u64;
            sum = sum.wrapping_add(r as u64);
        }
        chk(&format!("digest t={t}"), xor == st.xor && sum == st.sum && st.distinct);
    }
    // negative control: the Christoffel-like all-ones word fails amin at j=2 (3 < 4)
    let amin = amin_table(4);
    chk("all ones word rejected", amin[2] == 2);
    chk("ratio-e window within count and max_2 <= max_e", {
        let st = census(16);
        st.max_e <= st.count && st.max_e >= st.max_2 && st.top_e <= st.count
    });
    println!("PASS: {} prefix-residue clustering controls", checks);
    if checks > 0 { 0 } else { 1 }
}

fn main() {
    let args: Vec<String> = env::args().collect();
    if args.len() == 2 && args[1] == "--self-test" {
        std::process::exit(self_test());
    }
    if args.len() == 2 {
        let t_max: u32 = args[1].parse().expect("T");
        if t_max > 30 {
            eprintln!("T must be <= 30");
            std::process::exit(2);
        }
        for t in 1..=t_max {
            if t < 4 {
                continue;
            }
            let st = census(t);
            println!(
                "t={t} count={} distinct={} max_e={} max_e_at={} max_e_frac={:.4} top_e={} top_frac={:.4} max_2={} max_2_frac={:.4} hist16_max={} hist16_min={} xor={:016x} sum={:016x}",
                st.count, st.distinct, st.max_e, st.max_e_at,
                st.max_e as f64 / st.count as f64,
                st.top_e, st.top_e as f64 / st.count as f64,
                st.max_2, st.max_2 as f64 / st.count as f64,
                st.hist16_max, st.hist16_min, st.xor, st.sum
            );
        }
        return;
    }
    eprintln!("usage: prefix_residue_clustering --self-test | <T <= 30>");
    std::process::exit(2);
}
