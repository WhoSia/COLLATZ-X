// Independent direct shortcut replay of E45. Bounded integer experiment only.
fn step(n: u128) -> u128 {
    if n % 2 == 0 { n / 2 } else { n.checked_mul(3).unwrap().checked_add(1).unwrap() / 2 }
}
fn run(mut x: u128, k: u32) -> u128 {
    for _ in 0..k { x = step(x); }
    x
}
fn main() {
    let mut checked = 0u64;
    let mut witnesses = 0u64;
    for n in (3u128..=1_000_003).step_by(4) {
        let r = (n+1).trailing_zeros();
        let q = (n+1) >> r;
        let trigger = (if r % 2 == 0 { 3 } else { 1 }) * (q % 4) % 4 == 3;
        let x = run(n, r-1);
        let first_nonone = (3*x+1).trailing_zeros();
        assert!(first_nonone >= 2);
        assert_eq!(trigger, first_nonone >= 3);
        if trigger {
            let m = (n-1)/2;
            assert!(m > 0 && m < n);
            assert_eq!(run(n,r+2),run(m,r+1));
            witnesses += 1;
        }
        checked += 1;
    }
    println!("checked={checked}; witnesses={witnesses}");
}
