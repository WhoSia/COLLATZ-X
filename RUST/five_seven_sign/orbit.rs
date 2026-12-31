// Shortcut maps T_e and exact orbit classification for E108 (std only, checked i128 arithmetic).
// T_e(n) = n/2 (n even), (3n+e)/2 (n odd); e = +1 (Collatz) or -1. Classification uses Brent cycle
// detection and the least element of the cycle, with no table of known cycles.

#[derive(Clone, Copy, PartialEq, Debug)]
pub enum Cl {
    One,         // reaches the cycle containing 1
    Cyc(i128),   // reaches another cycle with this least element
    Unres,       // step cap exceeded or arithmetic overflow: never counted as a class
}

pub fn step(n: i128, e: i128) -> Option<i128> {
    if n.rem_euclid(2) == 0 { Some(n / 2) } else { n.checked_mul(3)?.checked_add(e).map(|v| v / 2) }
}

pub fn classify(n: i128, e: i128, cap: u64) -> Cl {
    let (mut tort, mut hare) = (n, match step(n, e) { Some(v) => v, None => return Cl::Unres });
    let (mut power, mut lam, mut steps) = (1u64, 1u64, 1u64);
    while tort != hare {
        if power == lam { tort = hare; power *= 2; lam = 0; }
        hare = match step(hare, e) { Some(v) => v, None => return Cl::Unres };
        lam += 1;
        steps += 1;
        if steps > cap { return Cl::Unres; }
    }
    let (mut least, mut x) = (hare, hare);
    for _ in 0..lam { x = step(x, e).expect("inside a cycle"); least = least.min(x); }
    if least == 1 { Cl::One } else { Cl::Cyc(least) }
}

/// Odd unit: odd and not divisible by 3 (the domain of FIVE_SEVEN_ADAPTIVE_COVER.md).
pub fn is_unit(q: i128) -> bool { q > 0 && q % 2 == 1 && q % 3 != 0 }

/// The orbit of n up to its first repeated value (so it ends at 1 in the 1-basin and covers one cycle
/// elsewhere); None when the cap is exceeded or arithmetic overflows.
pub fn orbit(n: i128, e: i128, cap: usize) -> Option<Vec<i128>> {
    let mut seen = std::collections::HashSet::new();
    let (mut v, mut x) = (Vec::new(), n);
    while seen.insert(x) {
        if v.len() > cap { return None; }
        v.push(x);
        x = step(x, e)?;
    }
    Some(v)
}
