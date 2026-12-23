// Residue cover of smaller joins of excess d along the minus-seventeen shadow.
// rustc --edition=2021 -O RUST/shadow17_excess.rs -o /tmp/shadow17_excess
// /tmp/shadow17_excess --self-test
// /tmp/shadow17_excess DMAX KCAP      (DMAX <= 14; KCAP = largest allowed meeting index i)
//
// Theory (RESEARCH/SHADOW17_TRANSFER.md, "Every excess"): Q = 2^k u - 17, k >= 25, k >= KCAP.
// Q has a smaller join of excess d at some i <= k iff for some h >= 0, admissible v at
// level h with first meeting index <= k, and a word of length L with d odd steps,
// the last odd, 2^(L+h) < 3^d:   Q = 2^(-h) (w + v) - 17 mod 3^d,  w = 2^(-L) c(word).
// This program computes those classes with a forward dynamic programme over c mod 3^d.
// It shares no code with PYTHON/shadow17_excess_oracle.py (direct backward search on
// actual integers) or the scratch combinatorial enumerator.

const CYCLE: [i64; 11] = [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34];

fn m_step(x: i64) -> i64 {
    // M(x) = -T(-x) for x > 0
    if x % 2 == 0 { x / 2 } else { (3 * x - 1) / 2 }
}

fn cyc_pos(x: i64) -> Option<usize> { CYCLE.iter().position(|&c| c == x) }

/// First i with M^(i+h)(v) = M^i(17) and equal odd counts, decided exactly:
/// once M^(i+h)(v) is on the cycle the phase and count differences are invariant.
fn first_meet(v: i64, h: u32) -> Result<Option<u64>, String> {
    if v <= 0 { return Err(format!("nonpositive magnitude {v}")); }
    let (mut a, mut ca) = (v, 0i64);
    for _ in 0..h { ca += a & 1; a = m_step(a); }
    let (mut b, mut cb) = (17i64, 0i64);
    let mut i = 0u64;
    loop {
        if a == b && ca == cb { return Ok(Some(i)); }
        if cyc_pos(a).is_some() { return Ok(None); }
        if a == 1 || a == 5 || a == 7 || a == 10 { return Ok(None); }
        if i > 100_000 || a > 1 << 50 { return Err(format!("undecided v={v} h={h}")); }
        ca += a & 1; a = m_step(a); cb += b & 1; b = m_step(b); i += 1;
    }
}

fn admissible(h: u32, kcap: u64) -> Result<Vec<(i64, u64)>, String> {
    // v <= 17 * 2^h * 250/207 (product comparison); v >= 1
    let vmax = (17i64 * 250 * (1i64 << h)) / 207;
    let mut out = vec![];
    for v in 1..=vmax {
        if let Some(i) = first_meet(v, h)? { if i <= kcap { out.push((v, i)); } }
    }
    Ok(out)
}

fn pow_mod(mut b: u64, mut e: u64, m: u64) -> u64 {
    let mut r = 1 % m; b %= m;
    while e > 0 { if e & 1 == 1 { r = r * b % m; } b = b * b % m; e >>= 1; }
    r
}

struct Level { d: u32, covered: Vec<bool>, count: usize, thresh: f64 }

fn level(d: u32, kcap: u64, adm: &mut Vec<Vec<(i64, u64)>>) -> Result<Level, String> {
    let m = 3u64.pow(d);
    let inv2 = (m + 1) / 2;
    let mut lmax = 0u32;
    while (1u128 << (lmax + 1)) < m as u128 { lmax += 1; }
    // layers[j] = set of c mod m over words of length t with j odd steps
    let mut layers: Vec<Vec<bool>> = (0..d).map(|_| vec![false; m as usize]).collect();
    layers[0][0] = true;
    // wset[L] = { 2^(-L)(c + 2^(L-1)) : c in layers_{t=L-1}[d-1] }
    let mut wsets: Vec<Option<Vec<bool>>> = vec![None; (lmax + 1) as usize];
    for t in 0..lmax {
        let p2 = pow_mod(2, t as u64, m);
        let l = t + 1;
        if l >= d {
            let f = pow_mod(inv2, l as u64, m);
            let mut ws = vec![false; m as usize];
            let mut any = false;
            for (c, &on) in layers[(d - 1) as usize].iter().enumerate() {
                if on { ws[(((c as u64 + p2) % m) * f % m) as usize] = true; any = true; }
            }
            if any { wsets[l as usize] = Some(ws); }
        }
        // advance: odd step at time t as the (j+1)-th odd contributes 3^(d-1-j) 2^t
        for j in (1..d).rev() {
            let add = 3u64.pow(d - j) * p2 % m; // j-th odd (1-indexed) weight 3^(d-j)
            let (lo, hi) = layers.split_at_mut(j as usize);
            let src = &lo[(j - 1) as usize];
            let dst = &mut hi[0];
            let mut newbits = vec![];
            for (c, &on) in src.iter().enumerate() {
                if on { newbits.push(((c as u64 + add) % m) as usize); }
            }
            for c in newbits { dst[c] = true; }
        }
    }
    let mut covered = vec![false; m as usize];
    let mut thresh = 0f64;
    let mut h = 0u32;
    while (1u128 << h) < m as u128 {
        while adm.len() <= h as usize { let hh = adm.len() as u32; adm.push(admissible(hh, kcap)?); }
        let mut u = vec![false; m as usize];
        let mut any = false;
        for l in d..=lmax {
            if (1u128 << (l + h)) >= m as u128 { break; }
            if let Some(ws) = &wsets[l as usize] {
                for (w, &on) in ws.iter().enumerate() { if on { u[w] = true; any = true; } }
                let tq = 17.0 * 2f64.powi((l + h) as i32) / (m as f64 - 2f64.powi((l + h) as i32));
                if tq > thresh { thresh = tq; }
            }
        }
        if any {
            let fh = pow_mod(inv2, h as u64, m);
            for &(v, _) in &adm[h as usize] {
                let vm = (v as u64) % m;
                for (w, &on) in u.iter().enumerate() {
                    if on {
                        let q = (((w as u64 + vm) % m) * fh % m + m - 17 % m) % m;
                        covered[q as usize] = true;
                    }
                }
            }
        }
        h += 1;
    }
    let count = covered.iter().filter(|&&b| b).count();
    Ok(Level { d, covered, count, thresh })
}

fn run(dmax: u32, kcap: u64, quiet: bool) -> Result<Vec<(usize, usize)>, String> {
    let mut adm = vec![];
    let mut levels: Vec<Level> = vec![];
    let mut table = vec![];
    for d in 1..=dmax {
        let lv = level(d, kcap, &mut adm)?;
        levels.push(lv);
        let m = 3usize.pow(d);
        let mut unc = 0usize;
        for q in 0..m {
            if q % 3 == 0 { continue; }
            if !levels.iter().any(|l| l.covered[q % 3usize.pow(l.d)]) { unc += 1; }
        }
        let last = levels.last().unwrap();
        table.push((last.count, unc));
        if !quiet {
            println!("d={d} classes_mod_3^d={} uncovered_units={unc}/{} fraction={:.4} max_threshold={:.3}",
                     last.count, 2 * m / 3, unc as f64 / (2 * m / 3) as f64, last.thresh);
        }
    }
    if !quiet {
        for (h, a) in adm.iter().enumerate() {
            let mi = a.iter().map(|x| x.1).max();
            println!("h={h} admissible={} max_first_i={:?}", a.len(), mi);
        }
    }
    Ok(table)
}

/// Virtual joins of the 3-adic point q (N = q + 17 >= 21): positive z' < N, a cut after an
/// odd step at time L with d odd steps, h with 2^(L+h) < 3^d, and admissible v = N 2^h - T^L(z').
/// Returns (z', L, d, h, v, first_i). Empty means q mod 3^D is uncovered for every D (k unbounded).
fn virtual_hits(q: i64) -> Result<Vec<(i64, u32, u32, u32, i64, u64)>, String> {
    let n = q + 17;
    if n < 21 { return Err(format!("q={q}: negative virtual case not handled")); }
    let mut out = vec![];
    for z in 1..n {
        let (mut x, mut l, mut d) = (z, 0u32, 0u32);
        loop {
            let odd = x & 1 == 1;
            x = if odd { (3 * x + 1) / 2 } else { x / 2 };
            l += 1;
            if odd {
                d += 1;
                let mut h = 0u32;
                while (l + h) < 127 && (1u128 << (l + h)) < 3u128.pow(d) {
                    let v = (n as i128) * (1i128 << h) - x as i128;
                    if v >= 1 && v * 207 <= 17 * 250 * (1i128 << h) {
                        if let Some(i) = first_meet(v as i64, h)? { out.push((z, l, d, h, v as i64, i)); }
                    }
                    h += 1;
                }
            }
            // in the 1-2 cycle every two steps add one odd step: expansion is lost for good
            if (x == 1 || x == 2) && (l as f64) > (d as f64) * 1.585 + 2.0 { break; }
            if l > 2000 || d >= 80 { return Err(format!("z={z}: undecided orbit")); }
        }
    }
    Ok(out)
}

fn self_test() {
    // cycle and small magnitudes
    for i in 0..11 { assert_eq!(m_step(CYCLE[i]), CYCLE[(i + 1) % 11]); }
    // GPT request: first entry check for h=1, v in 17..=41
    let a1 = admissible(1, u64::MAX).unwrap();
    assert_eq!(a1, vec![(33, 6), (34, 0)]);
    assert_eq!(admissible(0, u64::MAX).unwrap(), vec![(17, 0)]);
    // malformed inputs rejected
    assert!(first_meet(0, 1).is_err());
    assert!(first_meet(-5, 1).is_err());
    assert!(parse(&["15".into(), "30".into()]).is_err());
    assert!(parse(&["0".into(), "30".into()]).is_err());
    assert!(parse(&["5".into(), "x".into()]).is_err());
    assert!(parse(&["5".into(), "24".into()]).is_err());
    // exact boundary of the stated table (independent combinatorial enumerator, scratch)
    let t = run(9, u64::MAX, true).unwrap();
    assert_eq!(t, vec![(1, 1), (3, 2), (4, 6), (15, 17), (21, 51), (83, 150), (318, 437), (482, 1311), (1895, 3882)]);
    // d=1: exactly Q = 2 mod 3; d<=2 leaves exactly {1,7} mod 9 (paper proof)
    let mut adm = vec![];
    let l1 = level(1, u64::MAX, &mut adm).unwrap();
    assert_eq!(l1.covered, vec![false, false, true]);
    let l2 = level(2, u64::MAX, &mut adm).unwrap();
    let unc: Vec<usize> = (0..9).filter(|q| q % 3 != 0 && !l1.covered[q % 3] && !l2.covered[*q]).collect();
    assert_eq!(unc, vec![1, 7]);
    // negative control: dropping v=34 at h=1 (the w=2Q witness) changes level 2
    let mut bad = vec![adm[0].clone(), vec![(33, 6)]];
    let l2b = level(2, u64::MAX, &mut bad).unwrap();
    assert_ne!(l2b.covered, l2.covered);
    // virtual joins: q=7 never covered; q=10 first covered at level 4; q=46 at level 35
    assert!(virtual_hits(7).unwrap().is_empty());
    assert_eq!(virtual_hits(10).unwrap().iter().map(|t| t.2).min(), Some(4));
    assert_eq!(virtual_hits(46).unwrap().iter().map(|t| t.2).min(), Some(35));
    assert!(virtual_hits(3).is_err());
    println!("shadow17_excess self-test passed");
}

fn parse(a: &[String]) -> Result<(u32, u64), String> {
    if a.len() != 2 { return Err("usage: DMAX KCAP".into()); }
    let d: u32 = a[0].parse().map_err(|_| "bad DMAX")?;
    let k: u64 = a[1].parse().map_err(|_| "bad KCAP")?;
    if d == 0 || d > 14 { return Err("DMAX must be 1..=14".into()); }
    if k < 25 { return Err("KCAP must be >= 25".into()); }
    Ok((d, k))
}

fn main() {
    let args: Vec<String> = std::env::args().skip(1).collect();
    if args == ["--self-test"] { self_test(); return; }
    if args.len() == 2 && args[0] == "--virtual" {
        let qmax: i64 = args[1].parse().unwrap_or_else(|_| { eprintln!("error: bad QMAX"); std::process::exit(2) });
        if qmax < 4 { eprintln!("error: QMAX must be >= 4"); std::process::exit(2); }
        let mut never = vec![];
        for q in 4..=qmax {
            if q % 3 == 0 { continue; }
            let hits = virtual_hits(q).unwrap_or_else(|e| { eprintln!("error: {e}"); std::process::exit(2) });
            match hits.iter().min_by_key(|t| t.2) {
                None => never.push(q),
                Some(t) => println!("q={q} first_level={} witness z'={} L={} h={} v={} i={}", t.2, t.0, t.1, t.3, t.4, t.5),
            }
        }
        println!("never_covered count={} list={:?}", never.len(), never);
        return;
    }
    if args.len() == 3 && args[0] == "--residues" {
        // read residues q on stdin; print "q least_level" over levels 1..=DMAX with cap KCAP
        let (dmax, kcap) = parse(&args[1..]).unwrap_or_else(|e| { eprintln!("error: {e}"); std::process::exit(2) });
        let mut adm = vec![];
        let lv: Vec<Level> = (1..=dmax).map(|d| level(d, kcap, &mut adm).unwrap()).collect();
        use std::io::BufRead;
        for line in std::io::stdin().lock().lines() {
            let line = line.unwrap();
            let q: i64 = line.trim().parse().unwrap_or_else(|_| { eprintln!("error: bad line {line}"); std::process::exit(2) });
            let ans = lv.iter().find(|l| l.covered[q.rem_euclid(3i64.pow(l.d)) as usize]).map(|l| l.d.to_string())
                .unwrap_or(format!(">{dmax}"));
            println!("{q} {ans}");
        }
        return;
    }
    if args.len() == 3 && args[0] == "--classify" {
        // read lines "k u" on stdin; print "k u least_excess" (or >DMAX) predicted by the cover
        let (dmax, _) = parse(&args[1..]).unwrap_or_else(|e| { eprintln!("error: {e}"); std::process::exit(2) });
        use std::io::BufRead;
        let mut cache: std::collections::HashMap<u64, Vec<Level>> = Default::default();
        for line in std::io::stdin().lock().lines() {
            let line = line.unwrap();
            let p: Vec<u64> = line.split_whitespace().map(|s| s.parse().expect("bad input")).collect();
            if p.len() != 2 || p[0] < 25 || p[0] > 100 { eprintln!("error: bad line {line}"); std::process::exit(2); }
            let (k, u) = (p[0], p[1]);
            let lv = cache.entry(k).or_insert_with(|| {
                let mut adm = vec![];
                (1..=dmax).map(|d| level(d, k, &mut adm).unwrap()).collect()
            });
            let q = (1u128 << k) * u as u128 - 17;
            let ans = lv.iter().find(|l| l.covered[(q % 3u128.pow(l.d)) as usize]).map(|l| l.d.to_string())
                .unwrap_or(format!(">{dmax}"));
            println!("{k} {u} {ans}");
        }
        return;
    }
    match parse(&args).and_then(|(d, k)| run(d, k, false).map(|_| ())) {
        Ok(()) => {}
        Err(e) => { eprintln!("error: {e}"); std::process::exit(2); }
    }
}
