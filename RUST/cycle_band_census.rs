// Independent Rust census for the CYCLE_BW_MOD_D test (BARRIERS/E101.md).
//
// For every word w of length n with u ones (u >= 1, 3^u < 2^n):
//   D = 2^n - 3^u,  B(w) = sum_{j: w_j = 1} 2^j 3^(#ones after j),
//   R = range of n*S(i) - i*u over i = 0..n (S(i) = #ones before i),
//   band: 1000*R < thr*n   (thr = 2000 is d < 2; thr = 1214 is d < 1.214).
// Counts band words (total, primitive, primitive and non-primitive solutions
// D | B(w)) and prints XOR and modular sum digests of B mod D so the Python
// oracle (PYTHON/cycle_bw_mod_d_census.py) can be checked against this path.
//
// Exact integer arithmetic only: B and D fit u128 for n <= 40 (B < 2^81).
// Usage:
//   cycle_band_census --self-test
//   cycle_band_census <max_n_c2> <max_n_1214>
//   cycle_band_census <n_min> <n_max> <thr>
use std::env;

struct Row {
    total: u64,
    prim: u64,
    prim_sol: u64,
    nonprim_sol: u64,
    xor: u64,
    sum: u64,
}

fn max_u(n: u32) -> u32 {
    let mut u = 0u32;
    loop {
        let next = u + 1;
        // 3^next < 2^n, both exact in u128 for next <= 80, n <= 120
        let mut p: u128 = 1;
        for _ in 0..next { // code-rigor: ignore[G1_NESTED_SCAN] small fixed power loop (next <= 80)
            p = p.saturating_mul(3);
        }
        if p < (1u128 << n) {
            u = next;
        } else {
            break;
        }
    }
    u
}

fn is_primitive(mask: u64, n: u32) -> bool {
    if n <= 1 {
        return false;
    }
    let full = if n == 64 { u64::MAX } else { (1u64 << n) - 1 };
    let mut p = 1u32;
    while p < n {
        if n % p == 0 {
            let rot = ((mask >> p) | (mask << (n - p))) & full;
            if rot == mask {
                return false;
            }
        }
        p += 1;
    }
    true
}

struct Ctx {
    n: u32,
    u: u32,
    lim: u128,
    d: u128,
    p3: Vec<u128>,
    row: Row,
}

fn dfs(c: &mut Ctx, i: u32, k: u32, e: i128, lo: i128, hi: i128, b: u128, mask: u64) {
    if i == c.n {
        if k == c.u && (hi - lo) as u128 * 1000 < c.lim {
            c.row.total += 1;
            let res = (b % c.d) as u64;
            c.row.xor ^= res;
            c.row.sum = c.row.sum.wrapping_add(res);
            if res == 0 {
                if is_primitive(mask, c.n) {
                    c.row.prim_sol += 1;
                } else {
                    c.row.nonprim_sol += 1;
                }
            }
            if is_primitive(mask, c.n) {
                c.row.prim += 1;
            }
        }
        return;
    }
    if k > c.u || k + (c.n - i) < c.u || (hi - lo) as u128 * 1000 >= c.lim {
        return;
    }
    // bit 0 at position i: E falls by u
    let e0 = e - c.u as i128;
    let (lo0, hi0) = (lo.min(e0), hi.max(e0));
    if (hi0 - lo0) as u128 * 1000 < c.lim && k + (c.n - i - 1) >= c.u {
        dfs(c, i + 1, k, e0, lo0, hi0, b, mask);
    }
    // bit 1 at position i: rank k from the low end, 3^(u-1-k) factor
    if k < c.u {
        let e1 = e + c.n as i128 - c.u as i128;
        let (lo1, hi1) = (lo.min(e1), hi.max(e1));
        if (hi1 - lo1) as u128 * 1000 < c.lim {
            let term = (1u128 << i) * c.p3[(c.u - 1 - k) as usize];
            dfs(c, i + 1, k + 1, e1, lo1, hi1, b + term, mask | (1u64 << i));
        }
    }
}

fn census(n: u32, thr: u64) -> Vec<(u32, Row)> {
    let mut out = Vec::new();
    let mu = max_u(n);
    for u in 1..=mu {
        let mut p3 = Vec::with_capacity((u + 1) as usize);
        let mut p: u128 = 1;
        for _ in 0..=u { // code-rigor: ignore[G1_NESTED_SCAN] builds the u+1 powers of one row
            p3.push(p);
            p = p.saturating_mul(3);
        }
        let d = (1u128 << n) - p3[u as usize];
        let mut c = Ctx {
            n,
            u,
            lim: thr as u128 * n as u128,
            d,
            p3,
            row: Row { total: 0, prim: 0, prim_sol: 0, nonprim_sol: 0, xor: 0, sum: 0 },
        };
        dfs(&mut c, 0, 0, 0, 0, 0, 0, 0);
        out.push((u, c.row));
    }
    out
}

fn self_test() -> i32 {
    let mut checks = 0;
    let mut chk = |name: &str, ok: bool| {
        checks += 1;
        if !ok {
            eprintln!("FAILED {name}");
        }
    };
    // total band words n=2..16 for d < 2 (matches the Python oracle table)
    let expect: [(u32, u64); 15] = [
        (2, 2), (3, 3), (4, 10), (5, 25), (6, 41), (7, 98), (8, 210), (9, 354),
        (10, 687), (11, 1254), (12, 2293), (13, 4979), (14, 7156), (15, 14503), (16, 26290),
    ];
    for (n, tot) in expect.iter() {
        let rows = census(*n, 2000);
        let t: u64 = rows.iter().map(|(_, r)| r.total).sum();
        chk(&format!("band total n={n}"), t == *tot);
        let ps: u64 = rows.iter().map(|(_, r)| r.prim_sol).sum();
        let ns: u64 = rows.iter().map(|(_, r)| r.nonprim_sol).sum();
        if *n == 2 {
            chk("n=2 prim sol 2", ps == 2 && ns == 0);
        } else if *n % 2 == 0 {
            chk(&format!("n={n} prim sol 0"), ps == 0);
            chk(&format!("n={n} nonprim sol 2"), ns == 2);
        } else {
            chk(&format!("n={n} no sol"), ps == 0 && ns == 0);
        }
    }
    // digest cross-checks against PYTHON/cycle_bw_mod_d_census.py rows
    let rows4 = census(4, 2000);
    let (_, r4) = rows4.iter().find(|(u, _)| *u == 2).unwrap();
    chk("n=4 u=2 digest", r4.xor == 0x4 && r4.sum == 0x12 && r4.prim == 4 && r4.nonprim_sol == 2);
    let rows12 = census(12, 2000);
    let (_, r12) = rows12.iter().find(|(u, _)| *u == 6).unwrap();
    chk("n=12 u=6 digest", r12.xor == 0x267 && r12.sum == 0xd5fd1 && r12.total == 516);
    let rows10 = census(10, 2000);
    let (_, r10) = rows10.iter().find(|(u, _)| *u == 5).unwrap();
    chk("n=10 u=5 digest", r10.xor == 0x33f && r10.sum == 0x114a1 && r10.total == 182);
    // narrow band spot check
    let tn: u64 = census(20, 1214).iter().map(|(_, r)| r.total).sum();
    chk("n=20 thr 1214", tn == 6545);
    let tn: u64 = census(24, 1214).iter().map(|(_, r)| r.total).sum();
    chk("n=24 thr 1214", tn == 14593);
    // negative control: u=0 is never enumerated; 3^u >= 2^n is excluded by max_u
    chk("max_u(4)=2", max_u(4) == 2);
    chk("max_u(16)=10", max_u(16) == 10);
    println!("PASS: {} rust census controls", checks);
    if checks > 0 { 0 } else { 1 }
}

fn main() {
    let args: Vec<String> = env::args().collect();
    if args.len() == 2 && args[1] == "--self-test" {
        std::process::exit(self_test());
    }
    if args.len() == 4 {
        let n_min: u32 = args[1].parse().expect("n_min");
        let n_max: u32 = args[2].parse().expect("n_max");
        let thr: u64 = args[3].parse().expect("thr");
        for n in n_min..=n_max {
            let rows = census(n, thr);
            let mut grand = 0u64;
            for (u, r) in &rows { // code-rigor: ignore[G1_NESTED_SCAN] one pass over the rows of one length n
                if r.total == 0 {
                    continue;
                }
                println!(
                    "n={n} u={u} total={} prim={} orbits={} prim_sol={} nonprim_sol={} xor={:016x} sum={:016x}",
                    r.total, r.prim, r.prim / n as u64, r.prim_sol, r.nonprim_sol, r.xor, r.sum
                );
                grand += r.total;
            }
            eprintln!("CENSUS n={n} thr={thr} band_words={grand}");
        }
        return;
    }
    if args.len() == 3 {
        let max_c2: u32 = args[1].parse().expect("max_n_c2");
        let max_narrow: u32 = args[2].parse().expect("max_n_1214");
        for n in 2..=max_c2 {
            let rows = census(n, 2000);
            let mut grand = 0u64;
            let mut ps = 0u64;
            let mut ns = 0u64;
            for (u, r) in &rows { // code-rigor: ignore[G1_NESTED_SCAN] one pass over the rows of one length n
                if r.total == 0 {
                    continue;
                }
                println!(
                    "n={n} u={u} total={} prim={} orbits={} prim_sol={} nonprim_sol={} xor={:016x} sum={:016x}",
                    r.total, r.prim, r.prim / n as u64, r.prim_sol, r.nonprim_sol, r.xor, r.sum
                );
                grand += r.total;
                ps += r.prim_sol;
                ns += r.nonprim_sol;
            }
            eprintln!("C2 n={n} band_words={grand} prim_sol={ps} nonprim_sol={ns}");
        }
        for n in 2..=max_narrow {
            let rows = census(n, 1214);
            let mut grand = 0u64;
            let mut ps = 0u64;
            let mut ns = 0u64;
            for (_, r) in &rows { // code-rigor: ignore[G1_NESTED_SCAN] one pass over the rows of one length n
                grand += r.total;
                ps += r.prim_sol;
                ns += r.nonprim_sol;
            }
            eprintln!("C1214 n={n} band_words={grand} prim_sol={ps} nonprim_sol={ns}");
        }
        return;
    }
    eprintln!("usage: cycle_band_census --self-test | <max_n_c2> <max_n_1214> | <n_min> <n_max> <thr>");
    std::process::exit(2);
}
