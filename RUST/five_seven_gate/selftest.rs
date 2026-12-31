// E109 self-test: exact witness rows at q = 31 (both signs), boundary values and negative controls.
use crate::orbit::{is_pow2, is_unit, step};
use crate::row::eval;
use crate::table::Tab;
use crate::{cycle_sig, reaches, run, sign_dictionary};

pub fn run_test() {
    assert_eq!(step(-3, -1), Some(-5)); assert_eq!(step(3, 1), Some(5));
    assert!(is_pow2(1) && is_pow2(8) && !is_pow2(0) && !is_pow2(6));
    for q in [0, -5, 4, 9, 27, 33] { assert!(!is_unit(q), "{q}"); }
    assert!(is_unit(1) && is_unit(31) && is_unit(35));
    let (mut t7, mut t2) = (Tab::new(12), Tab::new(12));
    let a = eval(31, -1, &mut t7, &mut t2);
    assert_eq!((a.reach_q, a.reach5, a.reach7, a.found), (false, true, true, true));
    assert_eq!((a.m, a.i, a.j), (43, 5, 15));
    assert_eq!((a.g5, a.g7, a.gm), (64, 64, 64));
    assert!(a.m_in1 && !a.m_pow2 && !a.m_on_q);
    let b = eval(31, 1, &mut t7, &mut t2);
    assert_eq!((b.reach_q, b.m, b.i, b.j), (true, 92, 42, 6));
    assert_eq!((b.g5, b.g7, b.gm, b.m_pow2, b.m_on_q, b.m_in1), (8, 8, 8, false, true, true));
    let c = eval(1, 1, &mut t7, &mut t2);
    assert_eq!((c.m, c.g5, c.gm, c.m_on_q), (5, 8, 8, false));
    let neg = run(-1, 100); let one = run(1, 1000);
    assert_eq!((neg.units, neg.cex, neg.c5, neg.c17, neg.unres), (33, 1, 0, 1, 0));
    assert_eq!((one.units, one.cex, one.rows, one.m_pow2, one.m_on_q), (333, 0, 333, 33, 235));
    assert_eq!((one.g5eqg7, one.m_lt_q, one.m_gt1), (300, 285, 333));
    assert!(sign_dictionary(200, 20));
    assert!(!reaches(-31, 1, -1, 2000) && reaches(-155, 1, -1, 2000) && reaches(-217, 1, -1, 2000));
    assert_eq!(cycle_sig(17, -1), (11, 7, -139));
    assert_eq!(cycle_sig(1, 1), (2, 1, 1));
    println!("SELF-TEST PASS");
}
