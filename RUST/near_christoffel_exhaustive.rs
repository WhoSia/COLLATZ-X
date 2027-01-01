// Exhaustive integrality test for near-Christoffel cycle words (std only, exact).
//
// For every n in [2, NMAX] and every u with ceil(n/2) <= u, 3^u < 2^n, gcd(u,n) = 1,
// let c be the Christoffel word c_i = floor((i+1)u/n) - floor(iu/n) and D = 2^n - 3^u.
// Enumerate every word obtained from c by k <= 2 disjoint adjacent transpositions of
// unequal letters (cyclic positions, cyclic distance >= 2, wrap pair included), and
// report every word with D | B(w), where B is the shortcut cycle numerator
// B(b::v) = b*3^{u(v)} + 2*B(v). Integrality is rotation invariant, so fixing c covers
// all Christoffel conjugates. A positive integer cycle has n <= 2u (each odd element
// x >= 1 gives 2^n = 3^u prod(1+1/(3x)) <= 4^u), so smaller u cannot occur.
// All arithmetic is modulo D with 576-bit fixed limbs; only add, subtract, compare and
// double-and-add multiplication are used. Independent of PYTHON/rotation_localization.py.
// Usage: near_christoffel_exhaustive [NMAX] [XORMAX] [KMAX=2|3] [NMIN=2]; XORMAX prints per-n XOR folds of the
// low 64 bits of B mod D over all enumerated words, for cross-checking with Python.
// NMIN>2 runs only n in NMIN..=NMAX and prints the range summary instead of the n<=NMAX line.

const L: usize = 9;
type N = [u64; L];

fn zero() -> N { [0; L] }
fn is_zero(a: &N) -> bool { a.iter().all(|&x| x == 0) }
fn cmp(a: &N, b: &N) -> std::cmp::Ordering {
    for i in (0..L).rev() {
        if a[i] != b[i] { return a[i].cmp(&b[i]); }
    }
    std::cmp::Ordering::Equal
}
fn add(a: &N, b: &N) -> N {
    let mut r = zero(); let mut c = 0u128;
    for i in 0..L { let s = a[i] as u128 + b[i] as u128 + c; r[i] = s as u64; c = s >> 64; }
    assert!(c == 0, "overflow");
    r
}
fn sub(a: &N, b: &N) -> N {
    let mut r = zero(); let mut br = 0i128;
    for i in 0..L {
        let mut d = a[i] as i128 - b[i] as i128 - br;
        if d < 0 { d += 1i128 << 64; br = 1; } else { br = 0; }
        r[i] = d as u64;
    }
    assert!(br == 0, "underflow");
    r
}
fn add_mod(a: &N, b: &N, m: &N) -> N {
    let s = add(a, b);
    if cmp(&s, m) != std::cmp::Ordering::Less { sub(&s, m) } else { s }
}
fn neg_mod(a: &N, m: &N) -> N { if is_zero(a) { zero() } else { sub(m, a) } }
fn bit(a: &N, i: usize) -> bool { (a[i / 64] >> (i % 64)) & 1 == 1 }
fn mul_mod(a: &N, b: &N, m: &N) -> N {
    let mut r = zero();
    for i in (0..L * 64).rev() {
        r = add_mod(&r, &r, m);
        if bit(b, i) { r = add_mod(&r, a, m); }
    }
    r
}
fn small(x: u64) -> N { let mut r = zero(); r[0] = x; r }
fn pow2(n: usize) -> N { let mut r = zero(); r[n / 64] = 1u64 << (n % 64); r }
fn pow3(u: usize) -> N { let mut r = small(1); for _ in 0..u { r = add(&add(&r, &r), &r); } r }
fn gcd(a: u64, b: u64) -> u64 { if b == 0 { a } else { gcd(b, a % b) } }

fn b_mod(w: &[u8], p3: &[N], m: &N) -> N {
    // Horner from the right: B(b::v) = b*3^{u(v)} + 2B(v)
    let mut acc = zero(); let mut ones_after = 0usize;
    for i in (0..w.len()).rev() {
        acc = add_mod(&acc, &acc, m);
        if w[i] == 1 { acc = add_mod(&acc, &p3[ones_after], m); ones_after += 1; }
    }
    acc
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let nmax: usize = args.get(1).map(|s| s.parse().unwrap()).unwrap_or(275);
    let xormax: usize = args.get(2).map(|s| s.parse().unwrap()).unwrap_or(30);
    let kmax: usize = args.get(3).map(|s| s.parse().unwrap()).unwrap_or(2); // 2 (default) or 3
    let nmin: usize = args.get(4).map(|s| s.parse().unwrap()).unwrap_or(2);
    assert!(nmax <= 500 && nmin >= 2 && nmin <= nmax && (kmax == 2 || kmax == 3));
    let (mut words, mut hits, mut pairs_tested) = (0u64, 0u64, 0u64);
    for n in nmin..=nmax {
        let two_n = pow2(n);
        let mut xor_n = 0u64; let mut words_n = 0u64;
        for u in (n + 1) / 2..n {
            let t3 = pow3(u);
            if cmp(&t3, &two_n) != std::cmp::Ordering::Less { break; }
            if gcd(u as u64, n as u64) != 1 { continue; }
            let d = sub(&two_n, &t3);
            let c: Vec<u8> = (0..n).map(|i| (((i + 1) * u) / n - (i * u) / n) as u8).collect();
            let mut p3 = vec![small(1)];
            for j in 1..=u { let x = p3[j - 1]; p3.push(add_mod(&add_mod(&x, &x, &d), &x, &d)); }
            let mut p2 = vec![small(1)];
            for i in 1..n { let x = p2[i - 1]; p2.push(add_mod(&x, &x, &d)); }
            let bc = b_mod(&c, &p3, &d);
            // signed transposition terms for non-wrap positions i in 0..n-1
            let mut kappa = vec![0usize; n + 1];
            for i in 0..n { kappa[i + 1] = kappa[i] + c[i] as usize; }
            let pos: Vec<usize> = (0..n).filter(|&i| c[i] != c[(i + 1) % n]).collect();
            let mut term = vec![zero(); n];
            for &i in &pos {
                if i + 1 < n {
                    let p = mul_mod(&p3[u - 1 - kappa[i]], &p2[i], &d);
                    term[i] = if c[i] == 1 { p } else { neg_mod(&p, &d) }; // 10->01 adds, 01->10 subtracts
                }
            }
            let mut record = |w_mod: &N, desc: &str, xr: &mut u64, wn: &mut u64| {
                *wn += 1; *xr ^= w_mod[0];
                if is_zero(w_mod) { println!("HIT n={} u={} {}", n, u, desc); hits += 1; }
            };
            record(&bc, "k=0", &mut xor_n, &mut words_n);
            let cyc = |a: usize, b: usize| { let x = (a + n - b) % n; x.min(n - x) };
            let transpose = |w: &mut Vec<u8>, i: usize| { let j = (i + 1) % n; w.swap(i, j); };
            for (ai, &i) in pos.iter().enumerate() {
                let wi = if i + 1 < n { add_mod(&bc, &term[i], &d) } else {
                    let mut w = c.clone(); transpose(&mut w, i); b_mod(&w, &p3, &d) };
                record(&wi, &format!("k=1 i={}", i), &mut xor_n, &mut words_n);
                for &j in &pos[ai + 1..] {
                    if cyc(i, j) < 2 { continue; }
                    let wij = if i + 1 < n && j + 1 < n { pairs_tested += 1; add_mod(&wi, &term[j], &d) } else {
                        let mut w = c.clone(); transpose(&mut w, i); transpose(&mut w, j); b_mod(&w, &p3, &d) };
                    record(&wij, &format!("k=2 i={} j={}", i, j), &mut xor_n, &mut words_n);
                    if kmax < 3 { continue; }
                    for &l in &pos[ai + 1..] {
                        if l <= j || cyc(i, l) < 2 || cyc(j, l) < 2 { continue; }
                        let wijl = if i + 1 < n && j + 1 < n && l + 1 < n { add_mod(&wij, &term[l], &d) } else {
                            let mut w = c.clone(); transpose(&mut w, i); transpose(&mut w, j); transpose(&mut w, l);
                            b_mod(&w, &p3, &d) };
                        record(&wijl, &format!("k=3 i={} j={} l={}", i, j, l), &mut xor_n, &mut words_n);
                    }
                }
            }
        }
        words += words_n;
        if n <= xormax { println!("XOR n={} words={} fold={:016x}", n, words_n, xor_n); }
    }
    if nmin == 2 {
        println!("n<={} words={} incremental_pairs={} hits={}", nmax, words, pairs_tested, hits);
    } else {
        println!("n={}..={} words={} incremental_pairs={} hits={}", nmin, nmax, words, pairs_tested, hits);
    }
}
