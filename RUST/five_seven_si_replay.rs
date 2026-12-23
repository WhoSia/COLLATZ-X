// Independent Rust replay of the rStation 343v1 supporting-information 5/7 cover.
// Claude, 2026-12-23. Second implementation beside PYTHON/five_seven_si_check.py,
// with a different coarse-baseline algorithm: every coarse cell is tested by direct
// family replay (no admissibility algebra), and the final test is that every unit
// cell is covered (soundness), not equality with the supplement's missing set.
//
// Build: rustc -O RUST/five_seven_si_replay.rs -o si_replay
// Run:   ./si_replay ARTIFACT_DIR   (c1294_fixed_pair_cover.txt must be gunzipped there)
// Exit code 0 only on ALL PASS. Arithmetic: u128 with checked operations (fails closed).
use std::collections::HashMap;
use std::fs;

const FIRST: u128 = 1000;
const BM: u128 = 256;
const TM: u128 = 177147; // 3^11

type Fam = (u128, u128);

fn ck(x: Option<u128>) -> Result<u128, String> { x.ok_or_else(|| "overflow".to_string()) }

fn fwd(f: Fam, steps: u32) -> Result<Fam, String> {
    let (mut a, mut s) = f;
    for _ in 0..steps {
        if s % 2 != 0 { return Err("parity".into()); }
        if a % 2 == 1 { a = ck(ck(a.checked_mul(3))?.checked_add(1))? / 2; s = ck(s.checked_mul(3))? / 2; }
        else { a /= 2; s /= 2; }
    }
    Ok((a, s))
}

fn inv(f: Fam, e: u32) -> Result<Fam, String> {
    // I_e is a predecessor only for e >= 1 (then every member is odd and maps to 2^(e-1) a).
    if e == 0 { return Err("inverse exponent 0".into()); }
    let (a, s) = f;
    let na = ck(a.checked_mul(1u128 << e))?.checked_sub(1).ok_or("neg")?;
    let ns = ck(s.checked_mul(1u128 << e))?;
    if na % 3 != 0 || ns % 3 != 0 { return Err("inverse".into()); }
    let (a, s) = (na / 3, ns / 3);
    if a == 0 || a % 3 == 0 || s % 3 != 0 { return Err("unit".into()); }
    Ok((a, s))
}

fn route(f: Fam, tok: &str, sep: char) -> Result<Fam, String> {
    let mut it = tok.split(sep);
    let moves: u32 = it.next().unwrap().parse().map_err(|_| "moves")?;
    let word = it.next().ok_or("word")?;
    let mut f = fwd(f, moves)?;
    if word != "-" { for d in word.chars() { f = inv(f, d.to_digit(16).ok_or("digit")?)?; } }
    Ok(f)
}

fn mul(f: Fam, m: u128) -> Result<Fam, String> { Ok((ck(f.0.checked_mul(m))?, ck(f.1.checked_mul(m))?)) }

fn descends(f: Fam, clock: u32, r: Fam) -> Result<(), String> {
    let (a, s) = fwd(f, clock)?;
    if a > 0 && a < r.0 && s > 0 && s <= r.1 && a % 3 != 0 && s % 3 == 0 { Ok(()) } else { Err("no descent".into()) }
}

// arm without a stated clock: some forward prefix descends
fn arm_any(f: Fam, r: Fam) -> bool {
    let mut f = f;
    for _ in 0..400 {
        if f.0 < r.0 && f.1 <= r.1 { return true; }
        match fwd(f, 1) { Ok(g) => f = g, Err(_) => return false }
    }
    false
}

fn modinv(a: i128, m: i128) -> i128 {
    let (mut g, mut x, mut ng, mut nx) = (a.rem_euclid(m), 1i128, m, 0i128);
    while ng != 0 { let q = g / ng; let t = g - q * ng; g = ng; ng = t; let t = x - q * nx; x = nx; nx = t; }
    assert!(g == 1);
    x.rem_euclid(m)
}

fn rank(b: u128, t: u128, bm: u128, tm: u128) -> Fam {
    let k = ((t as i128 - b as i128).rem_euclid(tm as i128) * modinv(bm as i128, tm as i128)).rem_euclid(tm as i128) as u128;
    let mut n = b + bm * k;
    let st = bm * tm;
    while n < FIRST { n += st; }
    assert!(n % bm == b && n % tm == t && n % 3 != 0);
    (n, st)
}

fn data(path: &str) -> Vec<String> {
    fs::read_to_string(path).unwrap_or_else(|_| panic!("read {}", path))
        .lines().filter(|l| !l.trim().is_empty() && !l.starts_with('#')).map(String::from).collect()
}

fn close_grid(v: &Vec<(u32, u32)>) -> bool {
    let mut k: std::collections::HashSet<(u32, u32)> = v.iter().cloned().collect();
    let top = v.iter().map(|&(a, b)| a + b).max().unwrap();
    for lev in (0..top).rev() { for a in 0..=lev { let b = lev - a; if k.contains(&(a + 1, b)) && k.contains(&(a, b + 1)) { k.insert((a, b)); } } }
    k.contains(&(0, 0))
}

fn certificate(r: Fam, steps: &[Vec<&str>]) -> Result<String, String> {
    let mut bad = r;
    for st in &steps[..steps.len() - 1] {
        if st.len() != 5 || st[0] != "rise" { return Err("rise".into()); }
        let (g, fz) = (st[2], st[4]);
        if !((g == "5" && fz == "7") || (g == "7" && fz == "5")) { return Err("rise mult".into()); }
        let q = route(bad, st[1], '/')?;
        descends(mul(q, g.parse().unwrap())?, st[3].parse().unwrap(), r)?;
        bad = mul(q, fz.parse().unwrap())?;
    }
    let last = &steps[steps.len() - 1];
    let q = route(bad, last[1], '/')?;
    let tail = |f: Fam, w: &str| -> Result<(), String> {
        let mut it = w.split('/');
        let c: u32 = it.next().unwrap().parse().unwrap();
        let ones = it.next().ok_or("tail")?;
        let mut f = fwd(f, c)?;
        if ones != "-" { for ch in ones.chars() { if ch != '1' { return Err("tail exp".into()); } f = inv(f, 1)?; } }
        if f.0 > 0 && f.0 < r.0 && f.1 > 0 && f.1 <= r.1 { Ok(()) } else { Err("tail descent".into()) }
    };
    match last[0] {
        "lower" => {
            if last[2] != "5" || last[4] != "7" { return Err("lower mult".into()); }
            descends(mul(q, 5)?, last[3].parse().unwrap(), r)?;
            descends(mul(q, 7)?, last[5].parse().unwrap(), r)?;
        }
        "ordinary" => descends(q, last[2].parse().unwrap(), r)?,
        "grid" => {
            let mut v = vec![];
            for m in &last[2..] {
                let p: Vec<u32> = m.split(',').map(|x| x.parse().unwrap()).collect();
                descends(mul(q, 5u128.pow(p[0]) * 7u128.pow(p[1]))?, p[2], r)?;
                v.push((p[0], p[1]));
            }
            if !close_grid(&v) { return Err("grid".into()); }
        }
        "ordinary_tail" => tail(q, last[2])?,
        "joint_tail" => { tail(mul(q, 5)?, last[2])?; tail(mul(q, 7)?, last[3])?; }
        _ => return Err("kind".into()),
    }
    Ok(last[0].to_string())
}

fn main() {
    let dir = std::env::args().nth(1).expect("ARTIFACT_DIR");
    let p = |n: &str| format!("{}/{}", dir, n);
    // synthetic rejections (GPT audit 2026-12-23): I_0 is not a predecessor
    let r0: Fam = (1003, 256 * TM);
    assert!(inv(r0, 0).is_err() && route(r0, "0/0", '/').is_err() && route(r0, "0/10", '/').is_err());
    assert!(route(r0, "-1/-", '/').is_err() && route(r0, "0/-", '/') == Ok(r0));
    // small starts
    for n in 1u128..FIRST { let mut x = n; let mut c = 0; while x != 1 { x = if x % 2 == 0 { x / 2 } else { (3 * x + 1) / 2 }; c += 1; assert!(c < 10000); } }
    let mut fail = 0u64;
    // coarse tokens per binary class (only elementary 5,7 power tokens)
    let mut toks: HashMap<u128, Vec<String>> = HashMap::new();
    for l in data(&p("c1286_shared_cofactor_routes.txt")) {
        let mut it = l.split_whitespace(); let b = it.next().unwrap().parse::<i128>().unwrap().rem_euclid(BM as i128) as u128;
        toks.entry(b).or_default().extend(it.map(String::from));
    }
    for l in data(&p("c1287_power_routes.txt")) {
        let mut it = l.split_whitespace(); let b = it.next().unwrap().parse::<i128>().unwrap().rem_euclid(BM as i128) as u128;
        for t in it { let f: Vec<&str> = t.split(':').collect(); if f[2] == "5" && f[3] == "7" { toks.entry(b).or_default().push(format!("{}:{}", f[0], f[1])); } }
    }
    let ncells = (TM * 2 / 3) as usize;
    let idx = |t: u128| (t - 1 - (t - 1) / 3) as usize; // index of unit t in [1,TM)
    let mut cov: HashMap<u128, Vec<u8>> = HashMap::new(); // 0 none, 1 native/coarse, 2 chain, 3 leaf
    let mut native = 0;
    for b in (3..BM).step_by(4) {
        let mut c = vec![0u8; ncells];
        let n0 = { let mut n = b; while n < FIRST { n += BM; } n };
        let mut nat = false; let mut f = (n0, BM);
        while f.1 % 2 == 0 { f = fwd(f, 1).unwrap(); if f.0 < n0 && f.1 <= BM { nat = true; break; } }
        if nat { native += 1; c.iter_mut().for_each(|x| *x = 1); cov.insert(b, c); continue; }
        let list = toks.get(&b).cloned().unwrap_or_default();
        for t in 1..TM {
            if t % 3 == 0 { continue; }
            let r = rank(b, t, BM, TM);
            for tok in &list {
                if let Ok(q) = route(r, tok, ':') {
                    if let (Ok(q5), Ok(q7)) = (mul(q, 5), mul(q, 7)) {
                        if arm_any(q5, r) && arm_any(q7, r) { c[idx(t)] = 1; break; }
                    }
                }
            }
        }
        cov.insert(b, c);
    }
    let coarse: usize = cov.values().map(|c| c.iter().filter(|&&x| x == 1).count()).sum();
    // chained direct/chain rows with elementary arms
    let mut chain_cells = 0;
    for l in data(&p("c1287_chained_routes.txt")) {
        let (head, cells) = l.split_once('|').unwrap();
        let h: Vec<&str> = head.split_whitespace().collect();
        let b: u128 = h[0].parse().unwrap();
        let ok_kind = (h[1] == "direct" && h[3] == "5" && h[5] == "7")
            || (h[1] == "chain" && ((h[3] == "5" && h[5] == "7") || (h[3] == "7" && h[5] == "5")) && h[7] == "5" && h[9] == "7");
        if !ok_kind { continue; }
        for t in cells.split_whitespace().map(|x| x.parse::<u128>().unwrap()) {
            let r = rank(b, t, BM, TM);
            let res = (|| -> Result<(), String> {
                let q = route(r, h[2], ':')?;
                if h[1] == "direct" {
                    descends(mul(q, 5)?, h[4].parse().unwrap(), r)?; descends(mul(q, 7)?, h[6].parse().unwrap(), r)?;
                } else {
                    descends(mul(q, h[3].parse().unwrap())?, h[4].parse().unwrap(), r)?;
                    let q2 = route(mul(q, h[5].parse().unwrap())?, h[6], ':')?;
                    descends(mul(q2, 5)?, h[8].parse().unwrap(), r)?; descends(mul(q2, 7)?, h[10].parse().unwrap(), r)?;
                }
                Ok(())
            })();
            match res { Ok(()) => { let c = cov.get_mut(&b).unwrap(); if c[idx(t)] == 0 { c[idx(t)] = 2; } chain_cells += 1; }
                        Err(e) => { fail += 1; eprintln!("chain {} {} {}", b, t, e); } }
        }
    }
    // leaf partitions: key parent (b mod 256, t mod 3^11) -> mass in units
    // c1294 units: 1/(64*81) of a parent; shell9 units: 1/(8*27*4) of a parent (shell is 1/4)
    let mut mass: HashMap<(u128, u128), u128> = HashMap::new();
    let mut leaves: HashMap<(u128, u128), Vec<(u128, u128, u128, u128)>> = HashMap::new();
    let mut kinds: HashMap<String, u64> = HashMap::new();
    let unit_total: u128 = 4 * 64 * 81 * 8 * 27; // common denominator for a parent
    for (file, shell) in [("c1293_fixed_pair_shell9.txt", true), ("c1294_fixed_pair_cover.txt", false)] {
        for l in data(&p(file)) {
            let parts: Vec<&str> = l.split('|').collect();
            let h: Vec<u128> = parts[0].split_whitespace().map(|x| x.parse().unwrap()).collect();
            let (bm, tm, b) = (h[0], h[1], h[2]);
            assert!(bm % BM == 0 && tm % TM == 0 && b < bm);
            let in_shell = bm >= 1024 && b % 1024 == 511;
            if in_shell != shell || (!shell && bm == 256 && b == 255) { fail += 1; eprintln!("shell placement"); continue; }
            let steps: Vec<Vec<&str>> = parts[1..parts.len() - 1].iter().map(|s| s.split_whitespace().collect()).collect();
            for t in parts[parts.len() - 1].split_whitespace().map(|x| x.parse::<u128>().unwrap()) {
                let par = (b % BM, t % TM);
                let lv = leaves.entry(par).or_default();
                for &(pb, pt, qb, qt) in lv.iter() {
                    let mb = bm.min(pb); let mt = tm.min(pt);
                    if (b % mb == qb % mb) && (t % mt == qt % mt) { fail += 1; eprintln!("overlap {:?}", par); }
                }
                lv.push((bm, tm, b, t));
                *mass.entry(par).or_default() += unit_total * BM * TM / (bm * tm);
                match certificate(rank(b, t, bm, tm), &steps) {
                    Ok(k) => *kinds.entry(k).or_default() += 1,
                    Err(e) => { fail += 1; eprintln!("leaf {} {} {} {}: {}", bm, tm, b, t, e); }
                }
            }
        }
    }
    let mut closed_by_leaves = 0usize;
    for (par, m) in &mass {
        if *m != unit_total { fail += 1; eprintln!("parent mass {:?} {}", par, m); continue; }
        closed_by_leaves += 1;
        if let Some(c) = cov.get_mut(&par.0) { if c[idx(par.1)] == 0 { c[idx(par.1)] = 3; } }
    }
    let uncovered: usize = cov.values().map(|c| c.iter().filter(|&&x| x == 0).count()).sum();
    let leaf_count: u64 = kinds.values().sum();
    let mut kv: Vec<_> = kinds.iter().collect(); kv.sort();
    println!("native {} coarse-covered cells {} chain cells {} leaf parents closed {} leaves {} {:?}",
             native, coarse, chain_cells, closed_by_leaves, leaf_count, kv);
    println!("unit cells {} uncovered {} failures {}", 64 * ncells, uncovered, fail);
    if uncovered == 0 && fail == 0 { println!("ALL PASS"); } else { println!("FAIL"); std::process::exit(1); }
}
