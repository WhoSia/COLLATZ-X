// Survivor counts N_t(s) = #{2 <= n < 2^t : sigma(n) > s} for the shortcut map T, with the
// stopping time sigma(n) = least k >= 1 with T^k(n) < n, compared with the decoupled prediction
// |Pi_s| * 2^(t-s), where Pi_s is the set of parity words of length s with 3^a >= 2^j for all j <= s.
// Terras: sigma(n) > s iff the length-s parity word of n lies in Pi_s, so N_s(s) = |Pi_s| exactly.
// Usage: stopping_survivors --self-test | stopping_survivors T   (T <= 32)
// Exact: brute-force sigma on u128, Pi_s by dynamic programming over (j, a) in u128 (checked) with
// exact big-integer comparison of 3^a and 2^j.  The ratio columns use f64 and are diagnostics only.

type Step = fn(u128) -> u128;
fn shortcut(x: u128) -> u128 { if x % 2 == 0 { x / 2 } else { (3 * x + 1) / 2 } }

fn sigma(n: u64, step: Step, cap: u32) -> u32 {
    let mut x = n as u128;
    for k in 1..=cap { x = step(x); if x < n as u128 { return k; } }
    u32::MAX
}

fn mul_small(v: &mut Vec<u32>, m: u32) {
    let mut carry = 0u64;
    for limb in v.iter_mut() { let p = *limb as u64 * m as u64 + carry; *limb = p as u32; carry = p >> 32; }
    if carry > 0 { v.push(carry as u32); }
}
fn cmp_big(a: &Vec<u32>, b: &Vec<u32>) -> std::cmp::Ordering {
    if a.len() != b.len() { return a.len().cmp(&b.len()); }
    for i in (0..a.len()).rev() { if a[i] != b[i] { return a[i].cmp(&b[i]); } }
    std::cmp::Ordering::Equal
}

/// amin[j] = least a with 3^a >= 2^j, exact.
fn amin_table(s_max: usize) -> Vec<usize> {
    let (mut p3, mut p2, mut a) = (vec![1u32], vec![1u32], 0usize);
    let mut out = vec![0usize];
    for _ in 1..=s_max {
        mul_small(&mut p2, 2);
        while cmp_big(&p3, &p2) == std::cmp::Ordering::Less { mul_small(&mut p3, 3); a += 1; }
        out.push(a);
    }
    out
}

/// |Pi_j| for j = 0..=s_max, as (exact u128 if it fits, f64).
fn pi_counts(s_max: usize) -> Vec<(Option<u128>, f64)> {
    let amin = amin_table(s_max);
    let mut ex: Vec<Option<u128>> = vec![Some(1)];
    let mut fl: Vec<f64> = vec![1.0];
    let mut out = vec![(Some(1u128), 1.0f64)];
    for j in 1..=s_max {
        let mut nex: Vec<Option<u128>> = vec![Some(0); j + 1];
        let mut nfl: Vec<f64> = vec![0.0; j + 1];
        for a in 0..j {
            for da in 0..2usize {
                let b = a + da;
                if b >= amin[j] {
                    nfl[b] += fl[a];
                    nex[b] = match (nex[b], ex[a]) { (Some(x), Some(y)) => x.checked_add(y), _ => None };
                }
            }
        }
        ex = nex; fl = nfl;
        let tot_f: f64 = fl.iter().sum();
        let tot_e = ex.iter().try_fold(0u128, |acc, v| v.and_then(|x| acc.checked_add(x)));
        out.push((tot_e, tot_f));
        // keep arrays aligned: index a in 0..=j
    }
    out
}

fn survivors(t: u32, step: Step, cap: u32) -> (Vec<u64>, u32) {
    let mut hist = vec![0u64; cap as usize + 2];
    let mut mx = 0u32;
    for n in 2..(1u64 << t) {
        let s = sigma(n, step, cap);
        let idx = if s == u32::MAX { cap as usize + 1 } else { s as usize };
        if s != u32::MAX && s > mx { mx = s; }
        hist[idx] += 1;
    }
    (hist, mx)
}

fn tail(hist: &[u64], s: usize) -> u64 { hist[s + 1..].iter().sum() } // #{sigma > s}

fn self_test() {
    // known stopping times of the shortcut map
    assert_eq!(sigma(3, shortcut, 1000), 4);
    assert_eq!(sigma(27, shortcut, 1000), 59);
    // exact |Pi_t| cross-check against Python big-integer DP (t = 8, 16, 24)
    let pis = pi_counts(40);
    assert_eq!(pis[8].0, Some(19));
    assert_eq!(pis[16].0, Some(2114));
    assert_eq!(pis[24].0, Some(286581));
    // Terras identity N_t(t) = |Pi_t| by brute force
    for t in [8u32, 12, 16] {
        let (h, _) = survivors(t, shortcut, 2000);
        assert_eq!(Some(tail(&h, t as usize) as u128), pis[t as usize].0, "Terras identity at t={t}");
    }
    // negative controls: a corrupted step breaks sigma(27); a corrupted count breaks the identity
    fn bad(x: u128) -> u128 { if x % 2 == 0 { x / 2 } else { (3 * x - 1) / 2 } }
    assert_ne!(sigma(27, bad, 1000), 59);
    let (h, _) = survivors(12, shortcut, 2000);
    assert_ne!(Some(tail(&h, 12) as u128 + 1), pis[12].0);
    // exact amin boundary: 3^5=243 < 2^8 <= 3^6; 3^11=177147 >= 2^17 and < 2^18; 3^12=531441 >= 2^19
    let am = amin_table(20);
    assert_eq!((am[8], am[17], am[18], am[19]), (6, 11, 12, 12));
    println!("PASS: 8 self-test controls (stopping times, Pi_t cross-check, Terras identity, 3 negative controls)");
}

fn main() {
    let arg = std::env::args().nth(1).expect("argument: --self-test or T");
    if arg == "--self-test" { self_test(); return; }
    let t: u32 = arg.parse().expect("T");
    assert!(t >= 4 && t <= 32);
    let cap = 40 * t;
    let (hist, mx) = survivors(t, shortcut, cap);
    assert!(hist[cap as usize + 1] == 0, "sigma cap reached");
    let s_max = (mx as usize + 1).min(400);
    let pis = pi_counts(s_max);
    println!("t={t} maxsigma={mx}");
    println!("s N_t(s) predicted(|Pi_s|*2^(t-s)) ratio");
    let mut s = t as usize;
    while s <= s_max {
        let n = tail(&hist, s);
        let pred = pis[s].1 * (2f64).powi(t as i32 - s as i32);
        println!("{s} {n} {pred:.3} {:.4}", n as f64 / pred);
        s += (t as usize / 2).max(1);
    }
}
