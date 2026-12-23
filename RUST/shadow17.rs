// rustc --edition=2021 -O RUST/shadow17.rs -o /tmp/shadow17 && /tmp/shadow17
fn minus(x: u128) -> u128 {
    if x % 2 == 0 { x/2 } else { (3*x-1)/2 }
}
fn main() {
    let cycle = [17u128,25,37,55,82,41,61,91,136,68,34];
    for i in 0..11 { assert_eq!(minus(cycle[i]),cycle[(i+1)%11]); }
    for mut x in 1..21u128 {
        if x == 17 {continue}
        for _ in 0..50 {
            assert!(!cycle.contains(&x));
            if x==1 || x==5 {break}
            x=minus(x);
        }
        assert!(x==1 || x==5);
    }
    let loss: u128 = (21..=71u128).step_by(2).filter(|v| !cycle.contains(v))
        .map(|x| (1_000_000+3*x-1)/(3*x)).sum();
    assert_eq!(loss,171438);
    assert!(250*2048u128.pow(3)<207*2187u128.pow(3));
    for (m,f,a,y) in [(5u128,19,8,1),(7,25,13,5)] {
        let (mut x,mut count)=(17*m,0u32);
        for _ in 0..f {count+=(x%2) as u32;x=minus(x);}
        assert_eq!((count,x),(a,y));
        assert!(m*3u128.pow(a)<1u128<<f);
    }
    println!("shadow constants passed");
}
