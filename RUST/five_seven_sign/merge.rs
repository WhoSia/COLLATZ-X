// E108 merge statistics: first common element m of the orbits of 5q and 7q, odd counts, gates.
use crate::orbit::orbit;
use std::collections::{BTreeMap, HashMap};

pub struct Merge { pub m: Option<i128>, pub balanced: bool }

pub fn merge(q: i128, e: i128) -> Merge {
    let (a, b) = (orbit(5 * q, e, 100_000).expect("orbit"), orbit(7 * q, e, 100_000).expect("orbit"));
    let mut pos: HashMap<i128, usize> = HashMap::new();
    for (j, v) in b.iter().enumerate() { pos.entry(*v).or_insert(j); }
    let odd = |s: &[i128]| s.iter().filter(|x| x.rem_euclid(2) == 1).count();
    for (i, v) in a.iter().enumerate() {
        if let Some(&j) = pos.get(v) { return Merge { m: Some(*v), balanced: odd(&a[..i]) == odd(&b[..j]) }; }
    }
    Merge { m: None, balanced: false }
}

fn pow2(v: i128) -> bool { v > 0 && v & (v - 1) == 0 }

fn first_pow2(n: i128, e: i128) -> i128 { *orbit(n, e, 100_000).unwrap().iter().find(|v| pow2(**v)).unwrap() }

fn fmt(c: &BTreeMap<i128, usize>) -> String {
    c.iter().map(|(k, v)| format!("{k}:{v}")).collect::<Vec<_>>().join(",")
}

/// Merge needs only the two finite orbits (to 1 or around one cycle); m = None when the basins differ.
pub fn report(e: i128, n: i128, name: &str, grp: &[i128]) {
    let ms: Vec<(Merge, i128)> = grp.iter().map(|&q| (merge(q, e), q)).collect();
    let cnt = |f: &dyn Fn(&Merge, i128) -> bool| ms.iter().filter(|(m, q)| f(m, *q)).count();
    println!("MERGE e={e} N={n} group={name} n={} m_gt1={} m_np2={} balanced={} m_lt_q={}", ms.len(),
        cnt(&|m, _| m.m.map_or(false, |v| v != 1)), cnt(&|m, _| m.m.map_or(false, |v| !pow2(v))),
        cnt(&|m, _| m.balanced), cnt(&|m, q| m.m.map_or(false, |v| v < q)));
    if name == "cex" && !grp.is_empty() {
        let (mut g5, mut g7, mut top) = (BTreeMap::new(), BTreeMap::new(), BTreeMap::new());
        for (m, q) in &ms {
            *g5.entry(first_pow2(5 * q, e)).or_insert(0) += 1;
            *g7.entry(first_pow2(7 * q, e)).or_insert(0) += 1;
            *top.entry(m.m.unwrap()).or_insert(0usize) += 1;
        }
        let mut t: Vec<_> = top.into_iter().collect();
        t.sort_by(|x, y| y.1.cmp(&x.1).then(x.0.cmp(&y.0)));
        let s: Vec<_> = t.iter().take(5).map(|(m, c)| format!("{m}:{c}")).collect();
        println!("GATES e={e} N={n} 5q={} 7q={}", fmt(&g5), fmt(&g7));
        println!("TOPMERGE e={e} N={n} {}", s.join(","));
    }
}
