# Offset-one reduction of the pair absorption input

2026-12-24, Claude. Status: the lemma is PROVED (unrefereed derivation, elementary); the corollaries are CONDITIONAL on external absorption results for the single offset D=1. Both global obligations (divergence, nontrivial cycles) remain OPEN. Nothing here shows that any integer reaches 1. 2026-12-25: Corollary 4 adds the level-one affine-row relation and the dilation identities, conditional on level-one absorption, and records why they do not close the low-frequency range. 2026-12-26: Corollary 5 unrolls (4.3) with an explicit exponent bookkeeping and records the threshold exponent of that unrolling.

## Placement (STRATEGY_MAP entry filters)

1. Line: density / almost all. Its known limit is that a density statement leaves an exceptional set that can hold a divergent orbit or a cycle.
2. Escape: none. This note lowers the premise of an existing conditional result (GROWING_ODD_MODULUS §1–2) from the uniform-in-D bound S to statements about D=1 only. It is a refinement of the line and is scored as one.
3. Model test: the lemma uses only that balanced merging is an equivalence relation and a residue predicate, so it holds verbatim for 3x−1 and 3x+q. That is consistent, because the conclusion is an equidistribution of invariant labels across residue classes, not convergence. The argument uses nothing specific to 3x+1 beyond its external input, so it cannot settle the conjecture.
4. Prior work: the union bound itself is in Said Duran, *Arbitrarily Long Runs of Consecutive Integers with the Same Collatz Height* (Zenodo 10.5281/zenodo.23003526, 27 September 2026, unrefereed), Lemma 3.1 and Proposition 3.2 (`AlpacasGarner.bloque`, `bloque_fusion`), in block form: if K(2^t+K−|S_t|)<2^t then K consecutive residues are merged. The lemma below is therefore a rediscovery of a published formal step (read 2026-12-24, §§1–6 and 8). His Lemma 4.1 also notes that 2^t−1 is never merged, so f_h(1)>=2^(−h). Leen's bound already carries the much better factor 1+log(1+|D|) (Quantitative Synchronization, Theorem 1.5; Exact Rates, Theorem 2.11). The union bound below is elementary and is recorded as an import-level observation, not a new result. Said Duran (Zenodo 10.5281/zenodo.23003524, v1, 2026-09-27; Lean sources 10.5281/zenodo.23003500) proves qualitative absorption at D=1 in Lean.

## Setting

T is the shortcut map. For h>=1 write x ~_h y when T^h(x)=T^h(y) and the first h terms of x and y contain the same number of odd terms. Merging is absorbing: once equal values and equal counts occur at some time t<=h they persist, so "balanced-merged by time h" is exactly x ~_h y. Let F_h(d) be the set of residues n mod 2^h with n not ~_h n+d, and f_h(d)=|F_h(d)|/2^h, as in GROWING_ODD_MODULUS_SYNCHRONIZATION.md §1. It is a residue predicate: replacing n by n+2^h shifts both endpoints by 3^j, where j is the common or separate odd count, so equality of counts and of endpoints is unchanged.

## Lemma (offset-one union bound)

For every h>=1 and every integer d, f_h(d) <= |d| f_h(1).

Proof. ~_h is an equivalence relation. Let d>0. If n is not ~_h n+d then, by transitivity along n, n+1, ..., n+d, some i<d has n+i not ~_h n+i+1, that is, n+i lies in F_h(1). So F_h(d) is contained in the union of the translates F_h(1)−i for 0<=i<d, each of size |F_h(1)|. For d<0, the pair (n, n+d) is the pair (m, m+|d|) with m=n+d, so F_h(d)=F_h(|d|)+d and f_h(d)=f_h(|d|). For d=0 both sides vanish.

## Corollary 1 (fixed modulus; premise D1-qualitative)

Premise D1-qualitative: f_h(1) -> 0 as h -> infinity. This is Said Duran, Theorem 3.1 (`MartasGao.martas`): his chain started at (0,1) is driven by the base parity, and by his Proposition 2.2 (`TejonasGao.transporte`) the residues fused at time t number 2^t P(sigma<=t), so P(sigma>h)=f_h(1). The author reports a Lean 4.32.2 / Mathlib 905b95818eb3 build with axioms propext, Classical.choice and Quot.sound and a leanchecker replay. That build was not reproduced here.

Insert the lemma into the total variation bound of GROWING_ODD_MODULUS §1. With g=gcd(q,2^h):
(1/q) sum_{d<q} min(1, g f_h(d)) <= g (q−1)/2 · f_h(1).
For fixed q (odd or even, so g<=q is bounded), fixed relative width delta>0, fixed R0 and h=floor(log2(X)/2), every label invariant under C above R0 satisfies
sup_b TV(empirical label on I∩(b mod q), empirical label on I) -> 0 as X -> infinity, for I=[X, X+floor(delta X)).
Uniformity holds over b and over all such labels. No density of the label is assumed.

## Corollary 2 (slowly growing modulus; premise D1-rate)

Premise D1-rate: f_h(1) <= A h^(−1/2) for an absolute A. This is the D=1 case of Leen's Theorem 1.5. The Gao note (Leen, *Gao's Dyadic Density-One Coalescence Conjecture*, October 2026, §4) says its square-root tail is kernel-checked as `Collatz.ShortcutPair.square_root_tail`, in a development that is not public. The same note's exact asymptotic 1−d_k ~ beta k^(−1/2) cites Exact Rates, Theorem A, which was not read here.

Under D1-rate, TV <= A' g q (log X)^(−1/2) + O_delta(q X^(−1/2)). Hence odd q = o(sqrt(log X)) suffices. Uniform S allows q <= exp((log X)^beta) for every beta<1. The offset-one premise buys a weaker hypothesis at the cost of range. The power-modulus statement of §2 (q <= X^epsilon, relative density >= d_A/2) still needs uniform S, and the density corollary still needs D and P.

## Corollary 3 (Fourier form; premise D1-qualitative or D1-rate)

Let a_n be a function with |a_n|<=1 that is invariant under C above R0 (for instance the indicator of one label cell). Let I=[X,X+N) with X>=R0 2^h, so that a_n=a_m whenever n,m>=X and n ~_h m: every shortcut state through time h is >=X/2^h>=R0 and the intermediate ordinary states are larger. For real alpha put S(alpha)=sum_{n in I} a_n e(alpha n) and K_D(alpha)=(1/D) sum_{d<D} e(alpha d).

Claim. For D>=2 and alpha not an integer,
(1−|K_D(alpha)|) |S(alpha)| <= (D−1) (1 + (f_h(1) N + 2^h)/2).
Taking D=ceil(1/||alpha||), where ||.|| is the distance to Z, gives
|S(alpha)|/N <= (f_h(1) + (2+2^h)/N)/||alpha||.

Proof. (i) Shift: for 0<=d<D, sum_{n in I} a_{n+d} e(alpha(n+d)) differs from S by at most 2d terms of modulus <=1. Averaging over d, S differs from (1/D) sum_d sum_{n in I} a_{n+d} e(alpha(n+d)) by at most D−1. (ii) Replace a_{n+d} by a_n whenever n ~_h n+d; the error is at most (1/D) sum_{d<D} B_d with B_d=#{n in I: n not ~_h n+d}. What remains is S K_D(alpha). (iii) By transitivity, B_d <= sum_{i<d} #{n in I+i: n not ~_h n+1}, and each term is at most f_h(1) N + 2^h, since the predicate has period 2^h (residue predicate, §Setting). So (1/D) sum_d B_d <= ((D−1)/2)(f_h(1) N+2^h). Combining, |S| <= |K_D||S| + (D−1)(1+(f_h(1)N+2^h)/2). (iv) |K_D(alpha)| <= 1/(2D||alpha||) <= 1/2 for D>=1/||alpha||, and D−1 <= 1/||alpha||.

Consequences, with h=floor(log2(X)/2), N=floor(delta X), fixed R0: under D1-qualitative, sup over ||alpha||>=epsilon and over all such labels of |S(alpha)|/N tends to 0 for every fixed epsilon>0; under D1-rate, |S(alpha)|/N = O(||alpha||^(−1) (log X)^(−1/2)), uniform for ||alpha|| >= psi(X) (log X)^(−1/2) with any psi -> infinity. Rational alpha=c/q recovers fixed-modulus equidistribution, but with a worse dependence on q than Corollary 1; the new content is irrational alpha: an invariant label is asymptotically uncorrelated with every character e(alpha n), alpha bounded away from Z. Frequencies alpha -> 0 at scale 1/N are not controlled. They measure density variation across the whole window, which local coalescence of n and n+d cannot see; that needs the density theorem D of GROWING_ODD_MODULUS §2.

Placement. Same line and no escape step: this is equidistribution of invariant sets, and it holds verbatim for 3x−1 and 3x+q given their own pair absorption, where cycle basins are nontrivial invariant sets. It cannot exclude a divergent orbit or a cycle. Prior work: Yates, *Fourier uniformity of invariant sets of the 2-adic 3x+1 map, via coalescence of affine rows* (Zenodo 10.5281/zenodo.25513157, v3, 22 December 2026, unrefereed) claims Fourier uniformity of inverse-invariant sets uniformly over all frequencies, including those tending to 0, by coalescence of 3^a n+c and 3^b n+d. Only the record abstract was read. If that claim holds, Corollary 3 is a special case of it. L=0.9, P=0.1, G=0.6, V=0.5.

## Corollary 4 (2026-12-25): affine-row coalescence and the dilation identities

Status: the identities below are PROVED (unrefereed derivation), CONDITIONAL on level-one pair absorption: that the canonical pair process of Leen, started from the state (1,c), c ∈ {0,1,2}, is absorbed almost surely. That is the second sentence of Leen, *Quantitative synchronization of Collatz trajectories*, Theorem 1.5 ("every initial state (s,D), s >= 0, is absorbed almost surely"), behind the one-reader audit in PAIR_ABSORPTION_AUDIT_2026-12-24.md (sections 2–4). No density theorem is used. The full-frequency statement claimed by Yates is NOT proved here; the last part records where these identities stop.

### Lemma 4.1 (affine-row relation)

Let a: N -> [-1,1] be T-invariant above R0: a(T(n)) = a(n) for n >= R0. (C-invariance above R0 as in Corollary 3 implies this: for odd n, C(n)=3n+1 and C(3n+1)=T(n); for even n, T(n)=C(n).) For c in {0,1,2} put b_c(M) = #{1 <= n <= M : a(3n+c) != a(n)} and b(M) = b_0(M)+b_1(M)+b_2(M). Then for every horizon h >= 1 and every M >= 1,

    b_c(M) <= M f_h(c) + 2^h + R0 2^h,    f_h(c) := P_{(1,c)}(tau_c > h),                       (4.1)
    |d_{3M} - d_M| <= (b(M)+4)/(3M),       |d_{2M} - d_M| <= (b_2(M)+R0+1)/(2M),    d_M = M^{-1} sum_{n<=M} a(n).   (4.2)

Since f_h(c) -> 0 (a.s. absorption), b(M)/M -> 0 as M -> infinity.

Proof. Run the canonical pair process of Leen from the state (1,c) with base X = n: Y = 3X + c = 3n+c. Every step replaces the two entries by their T-images simultaneously (the six-row kernel of PYTHON/pair_absorption_check.py; the last row swaps which entry is called the base), so at time t the entries are T^t(n) and T^t(3n+c), and absorption (state (0,0)) means T^h(n) = T^h(3n+c). If h <= H and n >= R0 2^H, then T(x) >= x/2 gives T^t(n) >= n/2^t >= R0 and T^t(3n+c) >= R0 for t <= h; hence

    a(3n+c) = a(T^h(3n+c)) = a(T^h(n)) = a(n).

{tau_c > h} is a union of residue classes mod 2^h (Leen's cylinder statement: each parity word of length h is one class mod 2^h, of measure 2^{-h}), so it has density f_h(c) in every interval. Counting it on [1,M] and adding the excluded n < R0 2^h gives (4.1); h -> infinity gives b(M)/M -> 0. Integrating (4.3)–(4.4) at x = 0 gives (4.2). ∎

### Lemma 4.2 (dilation identities)

With e(x) = exp(2 pi i x), mu_3(x) = 1+e(x)+e(2x), mu_2(x) = 1+e(x) and S_M(x) = sum_{n<=M} a(n) e(x n):

    S_{3M}(x) = mu_3(x) S_M(3x) + O(b(M)+4),              (4.3)
    S_{2M}(x) = mu_2(x) S_M(2x) + O(b_2(M)+R0+1).          (4.4)

Proof. For (4.3) split m in [1,3M] as m = 3n+c: c=0 with n=1..M, c=1,2 with n=0..M-1; the n=0 terms a(c)e(cx) and the range shift by one cost O(1), and replacing a(3n+c) by a(n) costs b_c(M). For (4.4) split m <= 2M into even m = 2n (a(2n) = a(n) above R0, n=1..M) and odd m = 2n+1 (a(2n+1) = a(T(2n+1)) = a(3n+2) above R0, n=0..M-1); the n < R0/2 exceptions and the a(3n+2) -> a(n) replacement cost O(R0 + b_2(M)). ∎

### Lemma 4.3 (exact telescoping)

For every real x and every k >= 1,

    prod_{j<k} |mu_3(3^j x)| = |sin(3^k pi x)/sin(pi x)|,     3^{-k} prod_{j<k} |mu_3(3^j x)| <= pi/2.      (4.5)

Proof. |mu_3(x)| = |1+e(x)+e(2x)| = |sin(3 pi x)/sin(pi x)| and the product telescopes. For the bound let rho = ||x||_Z: |sin(pi x)| >= 2 rho and |sin(3^k pi x)| <= min(1, pi 3^k rho); if pi 3^k rho <= 1 the deflated ratio is at most pi/2, otherwise 3^{-k}/(2 rho) < pi/2. ∎

### Obstruction: the identities do not close the low-frequency range

Unrolling (4.3) from N = 3^k N_0 to the scale N_0 gives, for every frequency alpha,

    D_N(alpha) = [prod_{j<k} mu_3(3^j alpha)] D_{N_0}(3^k alpha) + sum_{l<k} [prod_{j<l} mu_3(3^j alpha)] E_l,

with D_M(x) = S_M(x) - d_M C_M(x) (C_M(x) = sum_{n<=M} e(xn)) and |E_l| <= b(M_l)+8. By (4.5) the l-th error is weighted by |sin(3^l pi alpha)/sin(pi alpha)|. At alpha = c/N with c fixed: 3^k alpha = c/N_0, so the terminal sum sits again at the same relative frequency c/N_0, the prefactor equals |sin(pi c/N_0)|/|sin(pi c/N)| ~ N/N_0 = 3^k, and the main term is bounded by (N/N_0) N_0 = N: the recursion is exactly self-similar and does not contract. The deflated transfer factors 3^{-k} prod_{j<k}|mu_3(3^j alpha)| tend to 1 at alpha = c/N (0.994 at N = 3^8*16, k=8, c=1; 0.99992 at k=6; PYTHON/fourier_dilation_check.py E5) while they decay geometrically at alpha = 1/4 (E5). The error weights |sin(3^l pi alpha)/sin(pi alpha)| ~ 3^l cancel the scale shrink: the total error is of order N sum_l b(M_l)/M_l, which grows with the number of levels k (deep scales have no small b/M). The 2-dilation (4.4) behaves the same way at alpha = c/N since |mu_2(alpha)| -> 2. So pair absorption plus the coupling n <-> 3n+c alone does not give sup_alpha |D_N(alpha)| = o(N): the failing step is the self-similarity at alpha ~ 1/N and the accumulation of k o(N) errors. What the identities do give is a correlation transfer: with R_N(alpha) = |S_N(alpha)|/N, (4.3) and (4.4) give R_{N/Q}(Q alpha) >= R_N(alpha) - o(1) along every Q = 2^a 3^b (since |mu_3| <= 3 and |mu_2| <= 2), and the density drift (4.2).

The low-frequency uniformity therefore still needs one of two inputs this note does not supply: an orthogonality or averaging statement for the (2,3)-dilates (the mechanism Yates's abstract describes), or a quantitative form of the density theorem D (a rate for |F(x) - d x|). This closes the test "derive it from pair absorption plus the multiplicative coupling alone" with a recorded obstruction.

Placement. Same line (density / almost all), no escape step: equidistribution of invariant sets, verbatim for 3x−1 and 3x+q with their own pair absorption. Prior work: Yates (Zenodo 10.5281/zenodo.25513157 v3, abstract only; zenodo.org answers HTTP 403 from this workspace, 2026-12-24 and 2026-12-25); his route also rests on coalescence of affine rows. The identities are elementary consequences of Leen's state (1,c); no novelty is claimed. L 0.9, P 0.1, G 0.6, V 0.6.

## Corollary 5 (2026-12-26): quantitative threshold of the dilation unrolling

Status: the identities below are PROVED (unrefereed derivation), CONDITIONAL on level-one pair absorption exactly as in Corollary 4 (no new external input, no density theorem). The threshold is a statement about what unrolling (4.3) can deliver; it neither proves nor refutes Fourier uniformity at frequencies near 1/N.

Let F_h = max_{c in {0,1,2}} f_h(c), with f_h(c) = P_{(1,c)}(tau_c > h) as in Corollary 4. For an integer interval I = [L+1, L+N] write S_I(y) = sum_{n in I} a(n) e(y n).

### Lemma 5.1 (unrolling to a high-frequency window)

For real x in (0, 1/2] put k = floor(log_3(1/(2x))) and y = 3^k x in [1/6, 1/2). Let I_0 = I and, for l < k, let I_{l+1} = [L_{l+1}+1, L_{l+1}+M_l] be the interval of integers m with 3m+c in I_l for some c in {0,1,2}; then L_{l+1} = L_l/3 + O(1) and M_l = |I_{l+1}| = N/3^{l+1} + O(1). For every horizon h with R0 2^h <= L_l/3,

    S_{I_l}(3^l x) = mu_3(3^l x) S_{I_{l+1}}(3^{l+1} x) + E_l,    |E_l| <= b(M_l) + 8,    (5.2)

and telescoping from l = 0 to k-1,

    |S_I(x)| <= |sin(pi y)/sin(pi x)| |S_{I_k}(y)| + sum_{l<k} |sin(3^l pi x)/sin(pi x)| (b(M_l) + 8).    (5.3)

Proof. Split n in I_l as n = 3m+c: for each c the m's form an interval J_c with |J_c| <= M_l + 1 differing from I_{l+1} by at most one point, and S_{I_l}(3^l x) = sum_c e(c 3^l x) sum_{m in J_c} a(3m+c) e(3^{l+1} x m). For m in J_c, m >= L_l/3 >= R0 2^h, and an absorbed pair T^h(m) = T^h(3m+c) gives a(3m+c) = a(T^h(3m+c)) = a(T^h(m)) = a(m), because T(u) >= u/2 keeps every intermediate iterate above R0. The set of m with T^h(m) != T^h(3m+c) is a union of residue classes mod 2^h (the cylinder statement of Corollary 4), so it meets J_c in at most |J_c| f_h(c) + 2^h integers. Summing over c = 0,1,2 and using (4.1) at M_l gives (5.2) with the R0 2^h term and the O(1) endpoint terms inside the +8. Telescoping (5.2) gives (5.3): the product is exact, prod_{j<l} mu_3(3^j x) = (e(3^l x) - 1)/(e(x) - 1) = e^{i pi (3^l - 1) x} sin(3^l pi x)/sin(pi x) (Lemma 4.3 in its telescoped form). ∎

### Theorem 5.2 (threshold exponent)

Assume the rate hypothesis

    F_h <= A h^(-gamma) for all h >= 1, with A >= 1.    (R_gamma)

For a window I = [L+1, L+N] with L >= R0^2 3^{k(x)} for the frequencies x below:

(a) If gamma > 1, then for every function omega(N) -> infinity (as slowly as desired)

    sup_{omega(N)/N <= x <= 1/2} |S_I(x)|/N -> 0.

(b) If gamma = 1, then the same holds over x >= N^{-eps(N)} for every eps(N) -> 0 with eps(N) log N -> infinity.

(c) If 0 < gamma < 1, then for every fixed delta > 0 the bound (5.4)-(5.5) is of order (log_2 N)^{1-gamma} on x >= N^delta and no o(1) follows from the unrolling.

(d) At x = tau/N with tau bounded, |I_k| = O(tau) is a bounded window: (5.3) gives no o(1) there for any gamma.

Proof. From (4.5), |sin(pi 3^l x)| <= pi 3^l x and |sin(pi x)| >= 2x for x <= 1/2 give |sin(3^l pi x)/sin(pi x)| <= (pi/2) 3^l; and |sin(pi y)/sin(pi x)| <= (pi y)/(2x) = (pi/2) 3^k. Since |I_k| <= N/3^k, dividing (5.3) by N gives

    |S_I(x)|/N <= (pi/2) |S_{I_k}(y)|/|I_k| + (pi/2) sum_{l<k} (b(M_l) + 8)/M_l.    (5.4)

Bottom term: y in [1/6, 1/2), so ||y|| >= 1/6, and Corollary 3 applies to the window I_k (whose left end L_k = L/3^k + O(1) satisfies L_k >= R0 2^{h'} for h' = floor(log2 L_k / 2) once L_k >= R0^2, as L >= R0^2 3^k ensures): |S_{I_k}(y)|/|I_k| <= 6 (f_{h'}(1) + (2 + 2^{h'})/|I_k|) -> 0 whenever |I_k| ~ Nx/y >= 2Nx -> infinity.

Error sum: in (4.1) take h = h_l = floor(log2(M_l/(3(1+R0)))), so 3(1+R0) 2^{h_l} <= M_l and (b(M_l)+8)/M_l <= sum_c f_{h_l}(c) + 1 + 8/M_l <= 4A h_l^(-gamma) for M_l >= 8. With log_2 M_l = log_2 tau + (k-l-1) log_2 3 + O(1) and log_2 tau = log_2(N/3^k) = log_2(Nx) + O(1),

    sum_{l<k} (b(M_l)+8)/M_l <= C_A sum_{i=0}^{k-1} (log_2 tau + i log_2 3)^(-gamma) =: C_A Sigma(k, gamma, tau),    (5.5)

C_A = 4A(1+o(1)) as tau -> infinity. Gamma > 1: Sigma <= (log_2 tau)^(-gamma) + (log_2 tau)^{1-gamma}/((gamma-1) log 2 3) -> 0, and tau >= 2 omega(N) -> infinity gives (a). Gamma = 1: Sigma = (1/log 3) ln(log N / log tau) + O(1) -> 0 exactly when log tau = (1-o(1)) log N, i.e. x >= N^{-eps(N)} with eps(N) -> 0 and eps(N) log N -> infinity, which is (b). Gamma < 1: the integral comparison gives Sigma = ((log_2 N)^{1-gamma} - (log_2 tau)^{1-gamma})/((1-gamma) log 2 3)(1+o(1)) -> infinity for every tau = N^{o(1)}, which is (c). At x = tau/N with tau bounded, log_2 tau = O(1) and the sum in (5.5) contains the constant term (log_2 tau)^(-gamma), while |I_k| = O(tau) forbids Corollary 3: this is (d). ∎

### Corollary 5.3 (drift along dilation chains)

Under (R_gamma) with gamma > 1 the drift bounds (4.2) sum: sum_{l>=0} (b(3^l M)+4)/(3^{l+1} M) < infinity and sum_{l>=0} (b_2(2^l M)+R0+1)/(2^{l+1} M) < infinity, so (d_{3^l M})_{l>=0} and (d_{2^l M})_{l>=0} are Cauchy and |d_M - d_{3^k M}| = O((log M)^{1-gamma}). This is a rate only along the dilation chains, not the limit along all M of Leen's density theorem D. ∎

Placement. Same line (density / almost all), no escape step: all of it is equidistribution of invariant sets, verbatim for 3x−1 and 3x+q given their own pair absorption, and nothing here excludes a divergent orbit or a cycle. Relative to Corollary 4 the only new content is a threshold statement about the recursion: (5.3) closes every frequency x >= N^{-1+o(1)} exactly when the level-one tail decays faster than h^{-1}; at the rate h^{-1/2} proved by Leen at (0,D) the unrolling gives (log_2 N)^{1/2}, and the boundary x ~ 1/N is out of reach at every exponent because the bottom window has bounded length. The same unrolling with the 2-dilation (4.4) replaces log_2 3 by 1 in (5.5) and leaves the threshold gamma = 1 unchanged; mixing 2 and 3 gives no contraction (E4). Prior work: Yates claims the full range (Zenodo 10.5281/zenodo.25513157 v3, abstract only); nothing here decides that claim. L 0.9, P 0.1, G 0.6, V 0.6.

## Finite checks

`python3 PYTHON/d1_union_check.py` (Python 3, standard library, about 2 s; source SHA-256 316a300c668d498bd2320a0c5d37d7ffdb5a8c89e9377ea771ab852ece79c831):

- integer orbits from X+r, X=7·2^40, against the pair kernel: exact equality of failure counts for h<=12 and d in {1,2,3,5,8,13,−1,−4,27}, 108 cases. The union bound holds in each case.
- kernel union bound for 1<=|d|<=64, h<=20: no violation. The ratio f_h(d)/(|d| f_h(1)) peaks at 1 only at |d|=1; for d=27, f_20(27)/f_20(1)=1.58 against the bound 27.
- negative control: a sign flip in the s>0 odd-odd kernel row is detected by the integer count in 13 of 18 cases.
- f_h(1) = 0.8125, 0.6797, 0.6396, 0.6149, 0.5979 at h = 4, 8, 12, 16, 20. Said Duran reports 1−a(32)/2^32 ≈ 0.564. Slow decay; no rate is inferred.

`python3 -I PYTHON/fourier_label_check.py` (standard library, about 6 s; source SHA-256 a1ad999c6ca6564a9e7e830cce9353bc7b2ccff8fe01f939239e03ad35014aac; `--self-test` needs no data): label = parity of the first C-orbit value below R0=1000, I=[2^22, 2^22+2^15), h=8, D in {1,4,16,64}, 11 frequencies including two irrational ones. The inequality |S| <= |K_D| N + (1/D) sum B_d + D (a weaker form of step (iii) before dividing) holds in all 44 cases, and the transitivity bound on B_d holds for every d<D. Here f_8(1)=0.68, so the bound itself is far from small; the measured |S|/N is between 0.001 and 0.012. Negative control: the non-invariant label n mod 2 violates the inequality at alpha=1/2, D=2 (slack −5246). The self-test also checks that the range guard X>=R0 2^h fires.

`python3 -I PYTHON/fourier_dilation_check.py` (standard library, about 4 s; `--self-test` needs no data): label = parity of the first C-orbit value below R0=1000, as in `fourier_label_check.py`. E1: telescoping identity (4.5), relative error 5.6e-9 over 600 (alpha,k); deflated product <= 0.99983 < pi/2. E2: 3000 kernel steps from random states (s,D) against simultaneous T iteration, Y = 3^s X + D preserved. E3: at H=8, on n in [256000, 256600), absorbed starts c=0: 73, c=1: 309, c=2: 299; label violations a(3n+c) != a(n): 0. E4: (4.3) residual <= b(M)+8 on 4 scales (N = 3888..104976) and 11 frequencies (least slack 1448.6); (4.4) residual <= b_2(M)+R0+4 (least slack 1153.3). E5: deflated product 0.111/0.0123/0.00137/0.00015 at alpha=1/4 for k=2,4,6,8, and 1.00000/1.00000/0.99992/0.99359 at alpha=1/N (self-similar). E6: sup over 46 frequencies of |D_N(alpha)|/N = 0.129, 0.0376, 0.0146, 0.00706 at N = 3888, 11664, 34992, 104976 (alpha = 1/2; context only, not a proof). E7 negative controls: label n mod 2 has b/M = 1.000 and |D_M(1/2)|/M = 0.500; label 1_{3|n} has b/M = 1.333 and |D_M(1/3)|/M = 0.333.

`python3 -I PYTHON/fourier_threshold_check.py` (standard library, about 1.2 s; `--self-test` about 0.06 s): E1 level-one tails exactly over residues mod 2^h (f_h(c) = P(T^h(n) != T^h(3n+c))): f_8 = (0.87500, 0.48438, 0.50000), f_16 = (0.77664, 0.45018, 0.45668). f_h(0) is the largest level-one tail and decays far slower than h^{-1/2} on this range (local exponent 0.17 between h=8 and h=16; no rate inferred). The row h=8 reproduces the absorbed counts of fourier_dilation_check.py E3 (absorbed fractions 0.125, 0.516, 0.500). E2 on the parity label (R0=1000), N = 3888, 34992, 104976 and tau in {1,2,3}: telescoping residual below 3e-12, per-level |E_l| <= b(M_l)+8 (least slack 10.6), and both the main-term bound and the error bound of (5.4) hold in all 9 cases. E3 the threshold sum of (5.5) at log_2 tau = 4: 156.6 (gamma = 0.5), 24.9 (0.75), 5.36 (1), 1.655 (1.25), 0.690 (1.5), 0.193 (2) at k = 10000, matching the integral prediction within 2%; the sum decreases in tau and is bounded only for gamma > 1. E4 mixed (2,3)-dilates at x = c/N: 177 factors with qx <= 0.1, minimum deflated factor 0.984 (no contraction). E5 negative control: the label n mod 2 has b(M)/M = 1 and |S_M(1/2)|/M = 0.5. Finite controls only.

These are finite controls of the definitions and of the kernel; the lemma is the transitivity argument above.

## Relation to PAIR_KERNEL_LEAN

Said Duran's Lemma 2.1 (`TejonasGao.canon_paso`) already proves in Lean that his transition table is exact for counted pairs. He uses a canonical anchor, so offsets at level 0 are kept nonnegative and his row (1,c), c odd, b=1 reads (0,|c−1|/2). LEAN/PairKernel.lean proves the same exactness for the signed, base-tracking form used by Leen and by PYTHON/pair_absorption_check.py, in core Lean 4.19.0. It is an independent re-proof of a published formal lemma, not a new result.

## Scores and next test

L=0.9, P=0.1, G=0.5, V=0.6 (formative, not probabilities). Next: build Said Duran's archived Lean project, if it can be obtained lawfully, to turn D1-qualitative from an author-reported result into a locally replayed kernel receipt. Then check that `MartasGao.martas` states P(sigma>h) -> 0 for the chain that the residue transport uses. Neither step touches the two OPEN obligations.

Follow-up 2026-12-25 (Corollary 4): the level-one affine-row relation and the dilation identities (4.3)–(4.5) are proved conditional on level-one absorption, and the low-frequency gap is narrowed to one precise missing input (an orthogonality statement for the (2,3)-dilates, or a rate for the density theorem D).

Follow-up 2026-12-26 (Corollary 5): the dilation unrolling closes the frequency range x >= omega(N)/N under (R_gamma) with gamma > 1 and x >= N^{-eps(N)} under gamma = 1, and gives nothing for gamma < 1; the boundary x ~ tau/N has a bottom window of bounded length and stays open at every exponent. Next: the actual level-one tail exponent (or a distinct mechanism at x ~ c/N); the measured tails at h <= 16 do not support gamma > 1.

Follow-up 2026-12-28 (E105): the rate hypothesis (R_gamma) is false for every gamma > 1/2. In the pair chain from (1,c) the exponent s moves by ±1 with a fair direction whenever D is odd and absorption needs s = 0, so f_h(c) >= binom(h, floor(h/2))/2^h >= 1/sqrt(2h) (h >= 2). Parts (a) and (b) of Corollary 5 have a false hypothesis and part (c) applies; the unrolling through the absorption tail is exhausted. See BARRIERS/E105.md.
