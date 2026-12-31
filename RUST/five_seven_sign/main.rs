// E108: FIVE_SEVEN counterexamples for T_e (e = +1 or -1) among odd units, with merge statistics.
// Usage: five_seven_sign [--self-test] | E N [E N ...]. Prints CENSUS, MERGE, GATES, TOPMERGE lines in
// the format of PYTHON/five_seven_sign_oracle_merge.py (std only; the oracle shares no code with it).
mod merge;
mod orbit;
mod selftest;
use orbit::{classify, is_unit, step, Cl};

pub struct Census { pub units: usize, pub r: [usize; 4], pub cex: Vec<i128>, pub ctl: Vec<i128>,
    pub c5: usize, pub c17: usize, pub unres: usize, pub other: usize }

const CAP: u64 = 1_000_000;

pub fn census(e: i128, n: i128) -> Result<Census, String> {
    if n < 1 { return Err(format!("N must be >= 1, got {n}")); }
    if e != 1 && e != -1 { return Err(format!("e must be +1 or -1, got {e}")); }
    let mut c = Census { units: 0, r: [0; 4], cex: vec![], ctl: vec![], c5: 0, c17: 0, unres: 0, other: 0 };
    let known = |x: Cl| matches!(x, Cl::One | Cl::Cyc(5) | Cl::Cyc(17));
    for q in (1..=n).filter(|&q| is_unit(q)) {
        let (lq, l5, l7) = (classify(q, e, CAP), classify(5 * q, e, CAP), classify(7 * q, e, CAP));
        c.units += 1;
        c.other += [lq, l5, l7].iter().filter(|x| matches!(x, Cl::Cyc(m) if *m != 5 && *m != 17)).count();
        c.unres += (![lq, l5, l7].iter().all(|x| known(*x))) as usize;
        let (a, b) = (l5 == Cl::One, l7 == Cl::One);
        c.r[1] += a as usize; c.r[2] += b as usize; c.r[3] += (a && b) as usize;
        match lq {
            Cl::One => { c.r[0] += 1; c.ctl.push(q); }
            Cl::Cyc(m) if a && b && (m == 5 || m == 17) => {
                c.cex.push(q);
                if m == 5 { c.c5 += 1 } else { c.c17 += 1 }
            }
            _ => {}
        }
    }
    Ok(c)
}

fn sign_dictionary(bound: i128, iters: usize) -> bool {
    (-bound..=bound).all(|n| {
        let (mut x, mut y) = (-n, n);
        (0..iters).all(|_| { x = step(x, -1).unwrap(); y = step(y, 1).unwrap(); x == -y })
    })
}

fn main() {
    let args: Vec<String> = std::env::args().skip(1).collect();
    if args == ["--self-test"] { return selftest::run(); }
    println!("SIGN_DICTIONARY bound=10000 iters=200 {}", sign_dictionary(10000, 200));
    for w in args.chunks(2) {
        let (e, n): (i128, i128) = (w[0].parse().expect("E"), w.get(1).expect("N").parse().expect("N"));
        let c = census(e, n).unwrap_or_else(|m| panic!("{m}"));
        println!("CENSUS e={e} N={n} units={} r1={} r5={} r7={} r57={} cex={} c5={} c17={} unres={} sum={} first={} other={}",
            c.units, c.r[0], c.r[1], c.r[2], c.r[3], c.cex.len(), c.c5, c.c17, c.unres,
            c.cex.iter().sum::<i128>(), c.cex.first().copied().unwrap_or(0), c.other);
        merge::report(e, n, "cex", &c.cex);
        merge::report(e, n, "ctl", &c.ctl);
    }
}
