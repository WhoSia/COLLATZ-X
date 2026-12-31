// E109 shortcut map T_e, orbit walks and the first merge of the orbits of 5q and 7q.
use crate::table::Tab;

pub const CAP: u32 = 1_000_000;

#[inline]
pub fn step(n: i128, e: i128) -> Option<i128> {
    if n.rem_euclid(2) == 0 { Some(n / 2) } else { n.checked_mul(3)?.checked_add(e).map(|v| v / 2) }
}
#[inline] pub fn is_pow2(v: i128) -> bool { v > 0 && (v & (v - 1)) == 0 }
#[inline] pub fn is_unit(q: i128) -> bool { q > 0 && q % 2 == 1 && q % 3 != 0 }

pub struct Prop { pub reach1: bool, pub first_p2: i128, pub len: u32, pub min: i128, pub ok: bool }

/// Full orbit of n up to its first repeated value (E108 convention), leaving the table filled.
pub fn orbit_prop(n: i128, e: i128, t: &mut Tab) -> Prop {
    t.clear();
    let (mut x, mut i) = (n, 0u32);
    let mut p = Prop { reach1: false, first_p2: 0, len: 0, min: n, ok: true };
    loop {
        if t.get(x as u64).is_some() { break; }
        t.insert(x as u64, i);
        if x == 1 { p.reach1 = true; }
        if x < p.min { p.min = x; }
        if p.first_p2 == 0 && is_pow2(x) { p.first_p2 = x; }
        match step(x, e) { Some(v) => x = v, None => { p.ok = false; break; } }
        i += 1; p.len = i;
        if i > CAP { p.ok = false; break; }
    }
    p
}

pub struct Merge { pub m: i128, pub i: u32, pub j: u32, pub found: bool, pub ok: bool, pub g5: i128, pub reach5: bool }

/// Walk orbit(5q), stop at the first value in the orbit of 7q (table `seven`, value -> index j).
pub fn merge(seven: &Tab, five: &mut Tab, q: i128, e: i128) -> Merge {
    five.clear();
    let (mut x, mut i) = (5 * q, 0u32);
    let mut r = Merge { m: 0, i: 0, j: 0, found: false, ok: true, g5: 0, reach5: false };
    loop {
        if let Some(j) = seven.get(x as u64) { r.m = x; r.i = i; r.j = j; r.found = true; break; }
        if five.get(x as u64).is_some() { break; }
        five.insert(x as u64, i);
        if x == 1 { r.reach5 = true; }
        if r.g5 == 0 && is_pow2(x) { r.g5 = x; }
        match step(x, e) { Some(v) => x = v, None => { r.ok = false; break; } }
        i += 1;
        if i > CAP { r.ok = false; break; }
    }
    r
}
