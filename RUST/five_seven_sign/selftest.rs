// Self-test for E108: exact boundaries, controls and malformed inputs. No data files needed.
use crate::orbit::{classify, is_unit, step, Cl};
use crate::{census, merge::merge};

pub fn run() {
    // T1: the witness and the cycles
    assert_eq!(classify(31, -1, 1000), Cl::Cyc(17));
    assert_eq!((classify(155, -1, 1000), classify(217, -1, 1000)), (Cl::One, Cl::One));
    assert_eq!((classify(5, -1, 1000), classify(27, -1, 1000)), (Cl::Cyc(5), Cl::Cyc(5)));
    assert_eq!(classify(31, 1, 1000), Cl::One, "offset +1 must not reproduce q = 31");
    let c = census(-1, 100).unwrap();
    assert_eq!((c.cex.clone(), c.ctl.len(), c.r[3], c.units), (vec![31], 13, 1, 33));
    assert!(!c.cex.contains(&27) && !is_unit(27), "q = 27 is a non-unit and is excluded");
    // T3 control: 3x+1 has no counterexample and every q, 5q, 7q reaches 1
    let p = census(1, 1000).unwrap();
    assert_eq!((p.cex.len(), p.r[0], p.r[3], p.units), (0, 333, 333, 333));
    // T4 dictionary: T_-(-n) = -T_+(n); the sign-blind identity T_-(-n) = T_+(n) is false
    assert!(crate::sign_dictionary(50, 30));
    assert_ne!(step(-3, -1), step(3, 1));
    assert_eq!(step(-3, -1), Some(-5));
    // T5: merge of the two orbits at q = 31, and the exact boundary of the cap
    let m = merge(31, -1);
    assert_eq!((m.m, m.balanced), (Some(43), false));
    assert_eq!(classify(31, -1, 3), Cl::Unres, "a short cap reports UNRESOLVED, never a class");
    assert_eq!(step(i128::MAX, -1), None, "overflow is refused");
    // malformed inputs
    assert!(census(-1, 0).is_err() && census(-1, -4).is_err() && census(2, 10).is_err() && census(0, 10).is_err());
    for q in [0, -5, 4, 9, 27, 33] { assert!(!is_unit(q), "{q}"); }
    assert!(is_unit(1) && is_unit(31) && is_unit(35));
    println!("SELF-TEST PASS");
}
