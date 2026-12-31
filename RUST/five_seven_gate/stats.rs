// E109 aggregates: census, gate histograms, top merges and exact extremes.
use crate::row::Rec;
use std::collections::BTreeMap;

#[derive(Default)]
pub struct Stats {
    pub units: u64, pub r1: u64, pub r5: u64, pub r7: u64, pub r57: u64,
    pub cex: u64, pub c5: u64, pub c17: u64, pub unres: u64,
    pub rows: u64, pub m_in1: u64, pub m_pow2: u64, pub m_on_q: u64, pub g5eqg7: u64,
    pub m_lt_q: u64, pub m_gt1: u64,
    pub gate5: BTreeMap<i128, u64>, pub gate7: BTreeMap<i128, u64>, pub gatem: BTreeMap<i128, u64>,
    pub topm: BTreeMap<i128, u64>, pub cyc: BTreeMap<i128, u64>,
    pub maxm: (i128, i128), pub maxratio: (i128, i128),
    pub maxsum: (u64, i128, u32, u32, i128), pub maxlen: (u32, i128),
}

impl Stats {
    pub fn add(&mut self, r: &Rec, e: i128) {
        self.units += 1;
        if !r.ok { self.unres += 1; return; }
        if r.reach_q { self.r1 += 1; }
        if r.reach5 { self.r5 += 1; }
        if r.reach7 { self.r7 += 1; }
        let cex = r.reach5 && r.reach7 && !r.reach_q;
        if r.reach5 && r.reach7 { self.r57 += 1; }
        if !r.reach_q { *self.cyc.entry(r.min_q).or_insert(0) += 1; }
        if cex {
            self.cex += 1;
            if r.min_q == 5 { self.c5 += 1; }
            if r.min_q == 17 { self.c17 += 1; }
        }
        let take = if e == 1 { r.found } else { cex && r.found };
        if !take { return; }
        self.rows += 1;
        if r.m_in1 { self.m_in1 += 1; }
        if r.m_pow2 { self.m_pow2 += 1; }
        if r.m_on_q { self.m_on_q += 1; }
        if r.g5 == r.g7 { self.g5eqg7 += 1; }
        if r.m < r.q { self.m_lt_q += 1; }
        if r.m > 1 { self.m_gt1 += 1; }
        *self.gate5.entry(r.g5).or_insert(0) += 1;
        *self.gate7.entry(r.g7).or_insert(0) += 1;
        *self.gatem.entry(r.gm).or_insert(0) += 1;
        *self.topm.entry(r.m).or_insert(0) += 1;
        if r.m > self.maxm.0 { self.maxm = (r.m, r.q); }
        if self.maxratio.1 == 0 || r.m * self.maxratio.1 > self.maxratio.0 * r.q { self.maxratio = (r.m, r.q); }
        let s = r.i as u64 + r.j as u64;
        if s > self.maxsum.0 { self.maxsum = (s, r.q, r.i, r.j, r.m); }
        if r.len_q > self.maxlen.0 { self.maxlen = (r.len_q, r.q); }
    }
}

pub fn top(m: &BTreeMap<i128, u64>, k: usize) -> String {
    let mut v: Vec<(i128, u64)> = m.iter().map(|(&a, &b)| (a, b)).collect();
    v.sort_by(|x, y| y.1.cmp(&x.1).then(x.0.cmp(&y.0)));
    v.into_iter().take(k).map(|(a, b)| format!("{a}:{b}")).collect::<Vec<_>>().join(",")
}

pub fn print_stats(e: i128, n: i128, s: &Stats) {
    let g = if e == 1 { "all" } else { "cex" };
    println!("CENSUS e={e} N={n} units={} r1={} r5={} r7={} r57={} cex={} c5={} c17={} unres={}",
        s.units, s.r1, s.r5, s.r7, s.r57, s.cex, s.c5, s.c17, s.unres);
    println!("GATE e={e} N={n} group={g} rows={} m_in1={} m_pow2={} m_on_q={} g5eqg7={} m_lt_q={} m_gt1={}",
        s.rows, s.m_in1, s.m_pow2, s.m_on_q, s.g5eqg7, s.m_lt_q, s.m_gt1);
    println!("GATES e={e} N={n} 5q={} 7q={} gm={}", top(&s.gate5, 12), top(&s.gate7, 12), top(&s.gatem, 12));
    println!("TOP e={e} N={n} {}", top(&s.topm, 10));
    println!("EXTREME e={e} N={n} maxm={}:{} maxratio={}:{} maxsum={}:{}:{}:{}:{} maxlen={}:{}",
        s.maxm.0, s.maxm.1, s.maxratio.0, s.maxratio.1,
        s.maxsum.0, s.maxsum.1, s.maxsum.2, s.maxsum.3, s.maxsum.4, s.maxlen.0, s.maxlen.1);
}
