// E109 per-unit record: q, R(q), R(5q), R(7q), merge m with indices (i, j), gates and relations.
use crate::orbit::{is_pow2, merge, orbit_prop};
use crate::table::Tab;

pub struct Rec {
    pub q: i128, pub reach_q: bool, pub reach5: bool, pub reach7: bool,
    pub found: bool, pub m: i128, pub i: u32, pub j: u32,
    pub g5: i128, pub g7: i128, pub gm: i128,
    pub m_pow2: bool, pub m_on_q: bool, pub m_in1: bool,
    pub len_q: u32, pub min_q: i128, pub ok: bool,
}

pub fn eval(q: i128, e: i128, t7: &mut Tab, t2: &mut Tab) -> Rec {
    let p7 = orbit_prop(7 * q, e, t7);
    let r = merge(t7, t2, q, e);
    let (mut reach5, mut gm, mut m_in1) = (r.reach5, 0i128, false);
    let mut gm_ok = true;
    if r.found {
        let pm = orbit_prop(r.m, e, t2);
        reach5 = pm.reach1; m_in1 = pm.reach1; gm = pm.first_p2; gm_ok = pm.ok;
        if gm_ok && r.reach5 && !pm.reach1 { reach5 = false; }
    }
    let mut g5 = r.g5;
    if g5 == 0 && r.found { g5 = gm; }
    let pq = orbit_prop(q, e, t2);
    let m_on_q = r.found && t2.get(r.m as u64).is_some();
    Rec {
        q, reach_q: pq.reach1, reach5, reach7: p7.reach1, found: r.found, m: r.m, i: r.i, j: r.j,
        g5, g7: p7.first_p2, gm, m_pow2: r.found && is_pow2(r.m), m_on_q, m_in1,
        len_q: pq.len, min_q: pq.min, ok: p7.ok && r.ok && pq.ok && gm_ok,
    }
}
