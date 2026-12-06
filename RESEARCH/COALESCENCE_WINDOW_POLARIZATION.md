# Coalescence window polarization — 2026-12-07

Status: conditional research deduction, not a proof of Collatz. Standard shortcut T, b(n)=1 if n reaches 1, otherwise 0. No finite experiment can determine the latter label in general.

## External inputs and reading

- Petojević & Tamura, arXiv:2611.39424v1, Lemma 2.1, §11, Remark 12.14, Remark 12.31. Shared partial study note: https://app.notion.com/42eef561cf928185991eda78c8273904
- Leen, Exact Rates in Collatz Synchronization, Theorem 2.11 and Lemmas 10.1–10.2: https://drive.google.com/file/d/1xWh5qXRXKnqlbzW13ERKGobBnEb2liqV/view . Use its uniform bound f_m(c) <= min(1,B sqrt((1+log(1+|c|))/m)) for balanced coalescence failure. Fixed c nonabsorption is of order m^(-1/2); this is not a lower bound for basin disagreement.
- Natural-density existence for the invariant basin is a separate external input cited by Petojević–Tamura, Remark 12.31.
- Mazur positive lower predecessor density (external, not imported as a Lean axiom): if valid for a fixed positive 3-coprime representative of every component, a counterexample forces positive lower density of the nonconvergent set. The same result for 1 forces positive lower density of its basin. Thus with density existence, a counterexample implies 0<d<1. These external results require independent validation; the conclusions below do not establish them.

## Exact cylinder identity

T^m(x+2^m t)=T^m(x)+3^(q_m(x)) t, with the same odd count. If two starts have the same endpoint AND same odd count after m steps, the equality persists under simultaneous shifts by 2^m t. Consequently failure of balanced coalescence by m is periodic mod 2^m. This uses integer arithmetic, not independent random bits for a fixed integer orbit. Lean commit 4a15246970d45baec4090a3ab3c7c18bb6058218, MixedLadder.lean: shortcutShift, walkDyadicShift, balancedLift, reachesWalkIff, balancedLiftBasin.

## Counting in a full shell

I_k=[2^k,2^(k+1)), k>=1. Every shifted I_k is a complete residue system modulo 2^k. Since b is exactly T-invariant, any disagreement of b(n),b(n+c) implies failure of balanced coalescence. For c>=0,
  avg_{n in I_k}|b(n+c)-b(n)| <= f_k(c).
In particular the dyadic refinement defect delta_k=avg_{n in I_k}|b(2n+1)-b(n)| is <=2f_{k+1}(1) by b(2n)=b(n), and because 2I_k occupies the even half of I_{k+1}. Thus the external synchronization theorem supplies delta_k -> 0. It does NOT establish strong subsequential compactness: c of order h 2^k has log(c)/k approaching log 2 for fixed h>0, rather than zero.

## Subexponential-window polarization

Let A_{k,H}(n)=H^(-1) sum_{c=0}^{H-1} b(n+c), H>=1. By averaging the preceding inequality,
  avg |A_{k,H}-b| <= B sqrt((1+log H)/k).
For log H=o(k), avg A(1-A) -> 0 since A(1-A)<=|A-b|. If d=natural density of b exists, the shell averages d_k -> d. For every Lipschitz phi on [0,1], avg phi(A) -> (1-d)phi(0)+d phi(1). This follows from the Lipschitz bound and binary b, not from independence. Conditional on the density inputs, a counterexample forces both near-zero and near-one local windows at positive frequency.

## Full-window version and sufficient condition

For H consecutive starts, a mixed label implies an adjacent mismatch at one of H-1 edges. For each edge the anchor interval is again a full residue system modulo 2^k. Union bound gives mixed-window frequency <=(H-1) f_k(1)<= BH/sqrt(k). Thus if H=o(sqrt(k)), all but o(2^k) anchors have homogeneous windows. A counterexample would force a limiting positive fraction 1-d of entirely nonconvergent windows. More quantitatively, H=floor(alpha sqrt(k)) with 0<alpha<(1-d)/(2B) forces liminf frequency of entirely nonconvergent windows >=1-d-B alpha>0.

Hence, conditional on the external inputs, to prove Collatz it suffices to find integers H_k>=1 with H_k=o(sqrt(k)) such that the proportion of anchors in I_k whose window has no certified convergent member tends to zero along some infinite subsequence. A stronger sufficient target is a proof of eventual uniform coverage by such windows. This is a reformulation, not an established coverage theorem. A finite computation of large maximum gaps cannot prove the asymptotic claim. Existing early-merger results already provide the coalescence side; no originality claimed.

Next attack: seek constructive inverse-basin coverage certificates, test coverage heuristics separately from verified convergence, and continue auditing external density inputs and the harmonic-profile sections of Petojević–Tamura. Do not promote local polarization to global rigidity or infer a counterexample from long unverified windows.
