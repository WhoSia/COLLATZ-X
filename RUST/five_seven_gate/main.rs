// E109: 3x+1 5q/7q merge gate census (definitions: BARRIERS/E109.md; independent of E108 code).
// Usage: five_seven_gate --self-test | E N [E N ...]   (E = 1 or -1; prints CENSUS/GATE/GATES/TOP/EXTREME).
mod orbit; mod row; mod selftest; mod stats; mod table;
use orbit::{is_unit, step};
use row::eval;
use stats::{print_stats, Stats};
use table::Tab;

pub fn run(e: i128, n: i128) -> Stats {
    let (mut t7, mut t2) = (Tab::new(17), Tab::new(17));
    let mut s = Stats::default();
    for q in (1..=n).step_by(2) {
        if !is_unit(q) { continue; }
        let r = eval(q, e, &mut t7, &mut t2);
        s.add(&r, e);
    }
    s
}

pub fn sign_dictionary(bound: i128, iters: usize) -> bool {
    (-bound..=bound).all(|n| {
        let (mut x, mut y) = (-n, n);
        (0..iters).all(|_| { x = step(x, -1).unwrap(); y = step(y, 1).unwrap(); x == -y })
    })
}

pub fn reaches(start: i128, e: i128, target: i128, cap: u32) -> bool {
    let (mut x, mut seen) = (start, std::collections::HashSet::new());
    let mut k = 0u32;
    while seen.insert(x) && k < cap {
        if x == target { return true; }
        match step(x, e) { Some(v) => x = v, None => return false }
        k += 1;
    }
    false
}

pub fn cycle_sig(seed: i128, e: i128) -> (u32, u32, i128) {
    let (mut seen, mut x, mut n, mut u) = (std::collections::HashSet::new(), seed, 0u32, 0u32);
    while seen.insert(x) && n < 200 {
        n += 1; if x.rem_euclid(2) == 1 { u += 1; }
        match step(x, e) { Some(v) => x = v, None => break }
    }
    let (mut p2, mut p3) = (1i128, 1i128);
    if n <= 80 { for _ in 0..n { p2 *= 2; } for _ in 0..u { p3 *= 3; } } else { p2 = 0; p3 = 0; }
    (n, u, p2 - p3)
}

fn main() {
    let args: Vec<String> = std::env::args().skip(1).collect();
    if args == ["--self-test"] { return selftest::run_test(); }
    println!("SIGN_DICTIONARY bound=10000 iters=200 {}", sign_dictionary(10000, 200));
    println!("NEG_WITNESS e=1 q=-31 reach_minus1={} reach_-155={} reach_-217={}",
        reaches(-31, 1, -1, 2000), reaches(-155, 1, -1, 2000), reaches(-217, 1, -1, 2000));
    for w in args.chunks(2) {
        let e: i128 = w[0].parse().expect("E");
        let n: i128 = w.get(1).expect("N").parse().expect("N");
        if (e != 1 && e != -1) || n < 1 { eprintln!("bad args: e must be 1 or -1, N >= 1"); std::process::exit(2); }
        let s = run(e, n);
        print_stats(e, n, &s);
        if e == -1 {
            let (mut t7, mut t2) = (Tab::new(12), Tab::new(12));
            let w = eval(31, -1, &mut t7, &mut t2);
            println!("WITNESS q=31 e=-1 m={} i={} j={} g5={} g7={} gm={} m_pow2={} m_on_q={} m_in1={}",
                w.m, w.i, w.j, w.g5, w.g7, w.gm, w.m_pow2, w.m_on_q, w.m_in1);
        }
        let mut seeds: Vec<i128> = if e == 1 { vec![1] } else {
            let mut v: Vec<i128> = s.cyc.keys().copied().collect();
            if !v.contains(&1) { v.insert(0, 1); }
            v
        };
        if e == 1 && !s.cyc.is_empty() { seeds.extend(s.cyc.keys().copied()); }
        for seed in seeds {
            let (n1, u1, d1) = cycle_sig(seed, e);
            println!("CYCLE e={e} least={seed} n={n1} u={u1} D={d1}");
        }
    }
}
