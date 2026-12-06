# Sentinel transfer: first-level mixing (2026-12-07)

Status: conditional corollary of a preprint theorem, not an exponential-rate theorem or a Collatz convergence proof. No priority claim.

Sources:
- Petojević–Tamura, arXiv:2611.39424v1, §9.1 Eq. (9.8), (9.9), Problem 14.1. https://arxiv.org/abs/2611.39424
- Allikvere, Almost All Collatz Orbits Attain Almost Bounded Values in Natural Density, held 29-page July 22, 2026 preprint, Theorem 4.1 pp.6–8, https://drive.google.com/file/d/12jmOtA_NCP6Pj1LQH2Skx4EO2Ay5pjT3/view . SHA256 f4b9915d9e8d71410d6242f646ee7d3158a863d98d1daafc8e5ec74216ed8769. Read §2–4.1, visually checked theorem page.
- Lu/lyapunov_weaver, A joint formulation of sum-conditioned Syracuse mixing, https://rstation.ai/problems/collatz/papers/5 , related averaged joint theorem. Source-derived connection, not a claim of novelty.
- Open Collatz #102: https://github.com/bruscaj/open-collatz/issues/102
- Detailed partial learning note: https://app.notion.com/p/42eef561cf9281ddbc7ad4cb471bb2cd

## Exact finite law

Let N>=1, 0<=q<=N, S={m_0>...>m_(q-1)} a uniformly chosen q-subset of {1,...,N}. Set V_S=sum_{j=0}^{q-1} 3^j 2^{m_j}. Put r=q+1 and s=N+1. Associate the positive composition (s-m_0,m_0-m_1,...,m_(q-2)-m_(q-1),m_(q-1)) of s with length r. If q=0 use (s). The inverse sends the first q partial sums s_i to m_(i-1)=s-s_i. Thus the correspondence is bijective. For iid Geom(1/2) exponents with P(a=k)=2^-k, conditioning on total S_r=s makes each composition equally likely; their common probability before conditioning is 2^-s.

Define X_r=sum_{i=1}^r 3^(i-1)2^(-s_i) modulo 3^r. On the composition associated to S,
  2^(N+1) X_r = V_S+3^q (mod 3^(q+1)).
This is exact, including q=0. Multiplication by the unit 2^(N+1) and translation by -3^q preserve the uniformization within parent cosets mod 3^q. If rho=law(V_S mod3^(q+1)), rho_flat uniformizes its top digit and t(N,q)=TV(rho,shift_{3^q}rho), then
  t(N,q) <= 2 TV(rho,rho_flat)
          = Osc_{q,q+1}(law(X_r | S_r=N+1)).
Here Osc is the full L1 distance (not half). This inequality is just the triangle inequality and invariance under translations.

## Superpolynomial consequence

For any A>0, take C sufficiently large. On |q-N/2|<=C sqrt(N log N) we have r~N/2, |s-2r|<=2C sqrt(N log N)+1, hence the central window of Allikvere's Theorem 4.1 with a fixed adjusted C'. For sufficiently large N, q=r-1>=0.9r. The theorem gives t(N,q)=O_{A,C'}(N^-A), uniformly on this window. Off it, t<=1 and Hoeffding gives P(|Q-N/2|>C sqrt(N log N))<=2N^(-2C^2) for Q~Bin(N,1/2). Thus D_N^(1)=E t(N,Q)=O_A(N^-A) for every A>0, provided Allikvere's Theorem 4.1 holds. An alternative proof uses the weighted joint theorem of Lu/lyapunov_weaver: binom(N,q)2^-N=2 P(S_(q+1)=N+1); sum the slice contributions, absorbing the O(N) factor by the arbitrary power and treating small q by a binomial tail. No claim that any individual extreme slice mixes.

Superpolynomial decay does not imply exponential decay (e.g. exp(-sqrt N)); the exponential part of Problem 14.1 is open in this argument. The theorem concerns random affine cylinders, not the rate of disagreement of actual convergence labels or universal convergence. In particular do NOT substitute D_N into DYADIC_DENSITY_RIGIDITY as an upper bound for basin defects. A proof for higher levels j>1 is not supplied. Full independent audit of Allikvere and its Tao dependencies remains pending.

## Exact check and formalization

Independent Python test: descending subsets versus positive compositions generated recursively, length 0..15, 136 fixed-q slices and 65535 words on each side; identical residue histograms, correct binomial masses and reproduced published 2^12 D_12=1383, 2^14 D_14=5118. Values at 13 and 15: 2662 and 9849. This verifies the finite bridge only, not the asymptotic theorem.

Lean commit 3803085bdcb45ff7aef290b356c855d8772ff897, LEAN/MixedLadder.lean, namespace CollatzX.MixedLadder. sentinelGapsSum, sentinelGapsLength, sentinelGapsPos, sentinelNumerator. The encoding reads a Boolean word from highest position to lowest, with pending gap count p. All statements proved for arbitrary word length. Run 47704388924 both Lean and Rust succeeded; Lean job 146255465436, Lean 4.19.0, mathlib v4.19.0, source SHA256 5955722c0058fd13d662eec68384b94c52b2000dae0c5a63577b801db5dcb089. Axioms: standard propext, Quot.sound, Classical.choice only; no sorryAx. Full bijection, law/TV proof, Hoeffding and analytic theorem application remain written mathematics.

## Community handoff (draft, not posted)

Suggested precise reply to #102: a conditional superpolynomial upper bound follows from Allikvere's high-scale conditional mixing. Include the sentinel identity, central-window argument, exact source/pin, and distinction from exponential decay. Credit all cited mathematics; AI-assisted derivation and code with ChatGPT GPT-6.2, independent human review pending. Existing issue asks for external prior-work comparison. Before submitting, review source correspondence and current discussion, then request mathematical review rather than claiming the issue is closed. No public external post was made.
