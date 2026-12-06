# Lowest-position splitting and multilevel mixing (2026-12-07)

Scope: elementary finite-histogram inequalities, conditional analytic corollary, and exact limitations of lifting to positive integer ancestors. No novelty or convergence claim.

Sources: Petojević–Tamura arXiv:2611.39424v1, Definition 8.2, Proposition 8.3, §§9.1–9.3, Lemma 9.1; Allikvere Theorem 4.1 through SENTINEL_SYRACUSE_MIXING.md. Existing study note extended: https://app.notion.com/42eef561cf928185991eda78c8273904 . Related open task https://github.com/bruscaj/open-collatz/issues/102 . Compare literature before any novelty claim.

## 1. Exact transfer

Let H(N,q;R) count q-subsets of positions 1..N by offset V=sum_i 3^i 2^{m_i} (positions decreasing), modulo 3^R. Set H=0 outside 0<=q<=N. Write sigma for multiplication by 2 and tau_a for translation. Partition the (N+1,q+1) words by membership of position 1:
H(N+1,q+1;R)=sigma H(N,q+1;R)+tau_(2*3^q) sigma H(N,q;R).
This is an identity of unnormalized nonnegative integer histograms.

For h>=1 let L(N,q,h) be one half the L1 norm of the difference between H(N,q;q+h) and its shift by 3^(q+h-1). Define A(N,h)=2^-N sum_q L(N,q,h). In the displayed identity fix R=q+h, h>=2. Taking the top-digit signed difference and applying the triangle inequality gives
L(N,q,h)<=L(N+1,q+1,h-1)+L(N,q+1,h-1).
Indeed, sigma sends a generator of the order-three translation subgroup to its inverse; these two differences have equal norm. Translation commutes with the signed difference. Summing gives A(N,h)<=2 A(N+1,h-1)+A(N,h-1). Since A(N,1)=D_N^(1), and D_N^(1) is nonincreasing (Lemma 9.1), A(N,h)<=3^(h-1)D_N^(1).

Flatten the top j digits successively, from modulus 3^(q+j) to 3^q. At each stage the full L1 norm of the difference is at most (4/3)L(N,q,h), by averaging the three translates. Uniform lifts preserve L1 norms. For each q the TV distance between two translates by multiples of 3^q is at most twice the distance to the fully flattened histogram. The initial cylinder pair is fixed across q in Definition 8.2; summing the per-q upper bounds before taking the maximum is legitimate. Thus
D_N^(j) <= min(1, (4/3) sum_(h=1)^j A(N,h)) <= min(1, (2/3)(3^j-1)D_N^(1)).
For j=1 the sharper identity is D_N^(1)=A(N,1).

Consequences: any first-level decay gives a quantitative higher-level bound. Conditional on Allikvere's Theorem 4.1 and the sentinel transfer, sup_(1<=j<=C log N) D_N^(j)=O_{A,C}(N^-A) for every fixed A,C>0. If D_N^(1)<=K exp(-cN), then j<=alpha N with alpha log 3<c also enjoys exponential mixing. Neither conditional corollary proves the first-level exponential rate. The elementary reduction itself uses no Allikvere theorem.

## 2. Weighted integer-fiber lift

For fixed N,q, flatten H to parent residues c modulo 3^q, with parent count p_c. If a child residue mod3^(q+j) has count below (1-eps)p_c/3^j, the TV defect (half L1, unnormalized) in that parent is >=eps p_c/3^j. Thus the probability (under uniform length-N words) of drawing a parent with any such underfull child is <=(3^j/eps)*2^-N sum_q TV(H,H_flat). This is <= (2*3^j/(3 eps)) sum_h A(N,h). Under the external superpolynomial hypothesis this is superpolynomially small for j=O(log N) and fixed eps>0, even polynomially shrinking eps. It is a mass-weighted assertion, not counting parent classes uniformly.

For an integer target y>0, a word whose offset V satisfies V=2^(N+1)y mod3^q defines x=(2^(N+1)y-V)/(2*3^q). All V are even. The maximum offset over q positions is 2^(N+1)((3/2)^q-1), achieved by selecting the q highest positions. Hence y>(3/2)^q-1 ensures positivity. Reverse affine branches A(z)=2z and B(z)=(2z-1)/3 preserve positivity when integral; any noninteger reduced denominator power of 3 remains noninteger under either branch. Final integrality therefore guarantees every reverse step is legal. Thus T^N(x)=y and distinct words give distinct x by determinism. For good parent c=2^(N+1)y mod3^q, choosing the child V=2^(N+1)y-2*3^q r mod3^(q+j) chooses x=r mod3^j. This gives relative lower counts and every requested residue in each good fiber. It does NOT assert that a particular fixed y hits a good parent, and does NOT assert x<y.

## 3. Quantified obstruction to coefficient-contractive inverse coverage

A reverse word has slope 2^N/3^q. Strict slope contraction requires q>alpha N, alpha=log(2)/log(3)~0.63092975, well outside the central binomial window q~N/2 used in sentinel mixing. Each word allows one target residue modulo 3^q (integrality), so the Haar measure of unit or nonunit target residues admitting a coefficient-contractive word of length N is bounded by
sum_(q>alpha N) binom(N,q) 3^-q
<= exp(-c0 N),
c0=log 2-H(alpha)>0, H(p)=-p log p-(1-p)log(1-p), c0~0.0346881852.
Proof: tilt to Bin(N,1/4), multiply by (4/3)^N, and apply Chernoff at alpha. Equivalently, optimize exp(-lambda alpha N)(1+exp(lambda)/3)^N. Since alpha log 3=log 2, the exponent is H(alpha)-log 2. The bound also controls the natural density for a fixed finite range of N by finite union; for infinitely many N it is a 3-adic Haar bound only, not an automatic density bound for ordinary integers. A slope >=1 may still produce a smaller positive predecessor via the additive correction. Thus the obstruction excludes neither all smaller-source strategies nor Collatz. It explains precisely why central-slice mixing is insufficient to force a smaller predecessor of the minimum hypothetical counterexample. Need separate rare-slice, additive-offset, or variable-clock arguments.

## 4. Validation and community handoff

Local exact Python check: N=0..9, h=2..4, 165 split/TV inequalities; N=0..9,j=1..4, 40 aggregate checks, including the stronger sum of per-q maxima. Example N=12: D_12^(1)=1383/4096, D_12^(2)=777/1024, D_12^(3)=3751/4096, using maximum after summing q. No float used for histogram identities. Lean arithmetic patch commit 890983a12da0278b95ecf0f59432874cf293c384, CI run 47706591693; check actual conclusion before claiming verified. Full counting/TV and entropy arguments are written proofs. This note and the earlier sentinel result form a scoped #102 contribution candidate, not yet posted. AI-assisted derivation with ChatGPT GPT-6.2; human review, source audit, overlap and license confirmation pending. The first-level rate and the classical pointwise conjecture remain open.
