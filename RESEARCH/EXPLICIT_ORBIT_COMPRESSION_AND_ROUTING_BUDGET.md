# Explicit orbit compression and routing budget lower bounds

2026-12-07. No claim to resolve Collatz. No novelty claim for classical compression or reciprocal summability.

## Sources and study

Garcia & Tal (1999), Acta Arithmetica 90(3), 245–250, DOI 10.4064/aa-90-3-245-250. Full held PDF and public pp.248–249 inspected: https://matwbn.icm.edu.pl/ksiazki/aa/aa90/aa9033.pdf . Study note https://app.notion.com/p/42fef561cf9281518975e3e7df242e1b . Theorem 1, eq. (6) imply uniform interval count O(L^beta log(2L)), beta<1, for synchronous-class representatives. An infinite orbit is such a representative subset; hence reciprocal summability already follows without recent analytic predecessor estimates. For finite cycles, count distinct cycle points, not repeated time indices.

lyapunov_weaver (2026), rStation 37v4, https://rstation.ai/problems/collatz/papers/37/v4 . Read §§1,10.1–10.5,11 and references; study note https://app.notion.com/p/42fef561cf92818fa782c1cf1a493453 . External Theorem D claims source-independent O_epsilon(k^(1+epsilon)) total inverse valuation for all unit targets modulo 3^k, with fixed word length b and total 2b. Analytic stopped renewal, joint mixing beyond natural conductor, and selected atom floor dependencies not independently certified. §§2–9 and Appendix A remain partial.

## 1. Elementary explicit specialization of Garcia–Tal

T(x)=x/2 if even, (3x+1)/2 if odd. Let q=oddCount(k,u). By induction using 2T(u)=u or 3u+1:
  2^k (T^k(u)+1) <= 3^q (u+2^k).
For 0<=u<2^k, nonnegative endpoint is strictly below 2*3^q. Classical parity-vector bijection gives exactly binom(k,q) such residues per q. One can prove the bijection by lifting each parity word of length k with u and u+2^k: their k-step difference is 3^q, which is odd, so the next branch splits the two lifts.

In an aligned block [j*2^k,(j+1)*2^k), two representatives with the same signature (q,T^k(u)) would synchronously merge after k by walkDyadicShift. Thus count at most the number of signatures.

Set k=5r. Low q<=3r: at most sum_{q=0}^{3r} 2*3^q=3*27^r-1 signatures. High q>3r: count <=(3/2)^(-3r)*(5/2)^(5r)=(3125/108)^r<=29^r by binomial expansion. Hence each aligned block admits <=4*29^r representatives. Any length 32^r interval meets at most two such blocks. Consequently for every set P of pairwise synchronously inequivalent positive integers,
  #P intersect [a,a+32^r) <= 8*29^r.
For arbitrary integer length L>=1, choose least r with L<=32^r; bound <=232 L^beta with beta=log(29)/log(32)<1 (also for r=0). Constants deliberately simple, not optimized.

A nonrepeating orbit O consists of pairwise synchronously inequivalent values: equality after k steps for indices i,j contradicts injectivity of the time-indexed orbit. The bound therefore holds independently of the start, time, and hypothetical convergence status. It also holds for distinct cycle points. Partition [32^r,32^(r+1)) into 31 blocks of length 32^r. For any integer R>=0:
  sum_{v in O, v>=32^R} 1/v <= 248 sum_{r>=R}(29/32)^r
    = (7936/3)*(29/32)^R.
For an accelerated nonrepeating odd orbit y_i, E_k=sum_{i<k} log(1+1/(3y_i)) converges; if every future y_i for i>=k is >=32^R then
  E_infty-E_k <= (7936/9)*(29/32)^R.
In particular log y_k = log y_0 + k log 3 - s_k log 2 + E_k, with s_k cumulative exact valuations. Tail minimum tending to infinity is automatic for an injective positive integer orbit, not a proof of its impossibility. This estimate turns the additive correction into a uniformly controlled error. For any least counterexample m on a nonrepeating orbit, all states >=m, so the entire log error admits this bound with 32^R<=m. Exponential growth remains compatible.

## 2. Necessary modular inverse routing budgets

I_e(x)=(2^e x-1)/3, positive exponents e. For a word w of b positive letters and total s, I_w(x)=2^s(x-beta_w)/3^b, where beta_w=sum_{i=1}^b 3^(i-1) 2^(-E_i), E_i prefix totals. beta_w is a 3-unit. For normalized Haar probability on units (or exact finite averaging modulo 3^L, L>=s), integrality requires exactly one unit residue mod3^b. Probability 1/(2*3^(b-1)). Requiring actual legal positive path, unit intermediates and unit terminal can only decrease the count. All unit residue classes have positive odd integer representatives, so a routing guarantee for every such integer gives a uniform lower count of reached classes even in the finite average.

If every positive odd unit source reaches all 2*3^(k-1) unit targets mod3^k with total valuation <=L, count at most one target per legal word, including the empty word. Average over source residues:
  2*3^(k-1) <= 1 + sum_{s=1}^L sum_{b=1}^s binom(s-1,b-1)/(2*3^(b-1))
              = 1 + (3/2)*((4/3)^L-1).
Thus necessary worst-source cost L >= (log 3/log(4/3))*k-O(1), approximately 3.81884 k-O(1). This is a necessary counting bound, not a construction and not a claim of novelty.

If one common length b and exact total 2b works for every source and target, fix one unit a modulo 3^k. Vary x over all unit residues mod3^(b+k). Required beta_w=x-3^b*2^(-2b)*a then ranges over every unit at that precision. Therefore binom(2b-1,b-1) >= 2*3^(b+k-1). Using binom<=4^b/2 gives b >= (k log 3+log(4/3))/log(4/3). Total >= 7.63768 k+2. Stirling adds a logarithmic lower-order cost. Exact total 2b makes slope (4/3)^b>1; the modular routing result cannot by itself ensure descent. Need height/correction constraints simultaneously.

## 3. Verified Lean scope

Commit 50be1d323fc53ed1a806099b9638201e6b0c776d; Actions run 47772460596, both Rust and Lean jobs succeeded. Lean job 146471841034, MixedLadder.lean SHA256 c6b2e576b748ffe9d3685f99030a015d20d0a32841ec68973786e9c4353f1fcb. New declarations shortcutNonneg, walkAffineUpper, cylinderEndpointUpper, injectiveOrbitNoSync, fiveBitCompressionCertificate. Only standard propext, Classical.choice, Quot.sound as applicable. No new conjectural axiom. The complete counting, binomial expansion, reciprocal series and routing budget arguments are written mathematics, not claimed kernel-checked. No Python mathematical exploration used.

## 4. Custody

Checked latest 00_INTAKE and canonical ledger; newly observed finance preprint arXiv 2304.07619v6 already normalized and moved by another lab with same ID and SHA256 a410e809cfffc39badcfb46bad31021aad3573f7f1800365507fb3fa6f8c3ca8. No duplicate move. El Jaouhari uniform atoms and Nikzad et al. reciprocal paper confirmed in canonical PDF shelf. Added two missing sources (Heppner 1978 and Gonçalves–Greenfeld–Madrid 2025) to latest 9 entries, total 11; remote readback SHA256 59d400daa401bfd67920ebd4c3e693450ea278ac4bc315d70353e4917fc7f7ea. ArXiv PDF download attempt failed DNS. No external contribution posted.

Next research focus: audited El Jaouhari uniform atom floor and Nikzad et al. existing reciprocal/residue estimates, followed by simultaneous height and residue control. Distinguish actual pointwise descent from modular reachability.
