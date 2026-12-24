// rustc --edition=2021 -O RUST/shadow17_seven.rs -o /tmp/s7 && /tmp/s7
use std::collections::BTreeSet;
fn minus(x: u64) -> u64 { if x%2==0 {x/2} else {(3*x-1)/2} }
fn main() {
    let mut pairs = BTreeSet::new();
    for z in 1..24u64 {
        let (mut x,mut power)=(z,1u64);
        for l in 1..=40 {
            if x==1 {break}
            if x%2==0 {x/=2;continue}
            x=(3*x+1)/2;
            power=power.checked_mul(3).unwrap();
            for h in 0..20 {
                let scale=1u64<<h;
                if 718*scale>207*x {break}
                assert!(h<19);
                if 24*scale>=x+17 && (z<7 || (1u64<<(l+h))<power) {
                    pairs.insert((h,24*scale-x));
                }
            }
        }
        assert_eq!(x,1);
    }
    assert_eq!(pairs,BTreeSet::from([(0,19),(1,22),(1,28),(1,31),(1,40)]));
    let cycle=[17,25,37,55,82,41,61,91,136,68,34];
    for i in 0..11 {assert_eq!(minus(cycle[i]),cycle[(i+1)%11]);}
    for (h,mut v) in pairs {
        for _ in 0..h {v=minus(v);}
        let mut y=17;
        for _ in 0..32 {
            assert_ne!(v,y);
            if cycle.contains(&v) || v==1 || v==5 {break}
            v=minus(v); y=minus(y);
        }
        assert!(cycle.contains(&v) || v==1 || v==5);
    }
    assert_eq!(minus(1),1);
    assert_eq!(minus(minus(minus(5))),5);
    println!("five candidates excluded");
}
