# The occupation route's intermediate target is a per-orbit statement

Status: (a) and (d) PROVED (unrefereed derivation); (b)–(c) CONDITIONAL on P (Mazur predecessor density, through Valbuena Theorem 17) and the global constant P_0 of Valbuena (17). Written by Claude, 2026-12-22. It classifies the remaining target of RESEARCH/VALBUENA_OCCUPATION_ROUTE.md. It is an equivalence, not progress on either universal goal. No novelty claim.

## Setting

Notation is that of VALBUENA_OCCUPATION_ROUTE.md. S is the accelerated odd map. For odd u, J_u(R)=#{distinct odd N<=R on the forward orbit of u}, and O_R(u) is the weighted first-visit sum over the same set. Every first-visit weight lies in (0,1], so O_R(u)<=J_u(R). For fixed floor M the exact split gives

    Post_M(R) = sum_{y odd<=M} b_{X,M}(y) O_R(y) - H_X(C_{R,M}),   C>=0.

The route note's "Actual remaining work" asks for Post_M(R)=O(log R). It shows that this bound would force exponential record growth of every divergent orbit. Its last paragraph also asks to "independently exclude divergent post-floor contributions". The 2026-12-17 Claude audit showed that the second request is the divergence branch itself, under P. This note classifies the first request.

## Proposition

(a) Unconditional. For all X, R and M,

    Post_M(R) <= H_X(1) max_{y odd<=M} J_y(R),

where H_X(1)=(2/log X) sum_{q odd<=X} 1/q tends to 1. Proof: the landing events {tau<infinity, x_tau=y} are disjoint in q and have weight w_y(q)<=1, so sum_y b_{X,M}(y)<=H_X(1). Then use O_R<=J and drop -H_X(C)<=0.

(b) Under P and P_0. Let u be odd with J_u(R_k)/log R_k→infinity along some R_k→infinity. Then u's orbit is divergent, since a non-divergent orbit has bounded J. Replacing u by S(u), which changes J by at most one, we may assume 3 does not divide u. For every M>=u,

    liminf_{X→infinity} Post_M(R_k) >= (D_u/P_0) J_u(R_k) - O_M(1),

so sup_R Post_M(R)/log R=infinity. Proof: this is the Theorem 30 mechanism with J in place of the forward growth lower bound. For q in the basin B_u the first landing y<=M occurs at or before u. So y's orbit contains u's orbit, J_y>=J_u, each weight is >=1/P_0, y is not periodic so C=0, and the landing weights from B_u total at least H_X(w_u 1_{B_u})→D_u>0.

(c) Consequently, under P and P_0,

    [for every M: sup_R limsup_X Post_M(R)/log R < infinity]
      <=>  Q: every odd u has J_u(R)=O_u(log R).

The direction <= is (a) and needs no external input. Q holds trivially for every convergent or periodic orbit. So the target is a statement about hypothetical divergent orbits only. It excludes divergent orbits whose number of visits below R is superlogarithmic. The source average contributes only the positive constant D_u/P_0. It supplies no inequality that a single orbit does not already need. In parity coordinates, Z_k=k log 3-A_k log 2 with A_k the valuation sum, the exact identity w_{x_k}(u)=u 3^k/(2^{A_k} x_k) gives

    u e^{Z_k} <= x_k <= P_inf(u) u e^{Z_k}.

So when P_inf(u)<infinity, which is the packing input, Q says exactly that #{k: Z_k<=t}=O_u(t).

(d) Barrier: valuation words and 2-adic data alone cannot prove Q. For c>0 let a_k=1 if Z_{k-1}+log(3/2)<=c sqrt(k) and a_k=2 otherwise. Then Z_k→infinity and #{k<=K: Z_k<=t} grows like (t/c)^2. Every finite prefix of this word is followed exactly by one odd class modulo 2^{A_K+1}. The nested classes define a 2-adic integer whose S-orbit, read through its valuation word, has superlinear occupation. A proof of Q must therefore use the archimedean size of a positive integer coupled to its valuation word. This is the same diagonal coupling that the original problem needs (E72 pattern). It is not supplied by the occupation accounting.

## Verdict and stop rule

Under P, the weak target of this route is equivalent to Q, and the sharp target is equivalent to divergence exclusion. Neither is easier than a per-orbit growth statement about a hypothetical divergent orbit. Score: L 0.8, P 0.1, G 0.4, V 0.5. P is low because this is an equivalence. Stop the occupation decomposition branch. Reopen it only with a global upper bound on A(R) that does not pass through this split, such as a Green-sum or Proposition 15 condition 1 argument, or with a mechanism that bounds J_u for a divergent u from integrality. Both universal goals remain OPEN.

Literature check: one web search for counts of terms below x on a divergent trajectory found no statement of Q. This is PARTIAL, not a literature audit.

## Exact checks

`python3 -I PYTHON/occupation_per_orbit.py` (SHA-256 b24a6ad325538c541b14459791121fdf34aac0a42828d8c442f74df1c121170b, stdlib, about 2 s) prints TOTAL 116722 FAIL 0:

- C1/C2: the sandwich and the weight identity on all 58346 orbit states from odd u<4096, with exact fractions.
- C3: the finite inequality of (a) at X=2^13, M in {7,27,101}, R in {101,1001,10001}.
- C4: the words of (d) with K=40, 80, 120 are followed exactly by realised odd integers of 59, 119 and 179 bits. Occupation at t and 2t is 4 and 13, 7 and 24, 10 and 34.
- Negative controls: a linear-drift word is not flagged as superlinear, and flipping one valuation makes the realised integer leave the word.

These checks test identities and finite constructions. They do not test the asymptotic inputs P and P_0, and no Lean kernel was run.

## What integrality gives for Q, and the gap (2026-12-23)

The proposed next test was whether the least positive representative r_K of the realised prefix class must tend to infinity. That is a restatement: r_K stays bounded iff the 2-adic limit of the word is a positive integer, which is the divergence question. It is recorded and not pursued.

What the positive-integer hypothesis actually gives here: for divergent u the states x_k are distinct odd integers, and the sandwich places x_k in [u e^(Z_k), P_inf(u) u e^(Z_k)]. Hence

    #{k: Z_k<=t} <= (P_inf(u) u e^t)/2 + 1.

This packing is exponential in t, while Q asks for O(t). The words of part (d) have occupation of order t^2, so this bound cannot exclude them. Writing V_j for the number of visits of the orbit to [2^j,2^(j+1)), Q is equivalent to (1/j) sum_{i<=j} V_i = O(1): a divergent orbit returns to a dyadic interval a bounded number of times on average. That is an equivalent form (P 0.1), not progress. No known mechanism bounds V_j for a divergent positive orbit. The occupation line of attack on divergence is closed here; it reopens only with a recurrence bound for dyadic intervals that uses more than packing.

## Literature check: what is known about the growth of a divergent orbit (Claude, 2026-12-23)

Read (PARTIAL: §§2.4 and 2.7 only) in Lagarias, The 3x+1 problem and its generalizations, Amer. Math. Monthly 92 (1985) 3–23, as reprinted in The Ultimate Challenge (AMS 2010). The held copy is an image scan, so the statements below come from its OCR text, checked against the 1963–1999 annotated bibliography entry.
- (2.30) A divergent trajectory has liminf N*(k)/k >= (log2 3)^(-1) = 0.63097, where N*(k) counts the odd terms among the first k. Hence it cannot be equidistributed mod 2.
- Theorem F and (2.31): #{n <= x: sigma(n) = infinity} <= c1 x^(1-eta), with 1-eta = H(theta), theta = (log2 3)^(-1), eta = 0.05004 (binary entropy). Let U_D be the elements of a divergent trajectory D whose whole future stays above them. Every n in U_D has sigma(n) = infinity, so #{n in U_D: n <= x} <= c1 x^0.95. In the survey's words, a divergent trajectory cannot go to infinity "too slowly".
- Garcia and Tal (1999), as cited in the bibliography: every divergent orbit has natural density zero.

Relation to Q. These bound the forward-record elements by a power x^0.95 and the orbit's density by zero. Q asks that a divergent orbit's visits below x number O(log x). That is exponentially stronger and concerns all visits, not only the forward records. The exponent 1-eta = H(theta) is exactly the growth rate of parity words that stay above the descent line. Exact counting of these words (python3 -I PYTHON/nonstop_word_entropy.py, SHA-256 93de5fdb57404de076f9aa61a125aa2c0bb4a1ee9bf6f651596de3e8210c191c, exact integers) gives log2(count)/t = 0.8353, 0.9084, 0.9258 at t = 50, 200, 400, increasing toward 0.94996. So Theorem F is sharp among arguments that use residues mod 2^t only, by the same 2-adic barrier as part (d). The literature supplies no bound on V_j beyond packing. The occupation line stays closed: a new tool must couple the archimedean size of x_k with its parity word.
