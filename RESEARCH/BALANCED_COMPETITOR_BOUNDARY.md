# Balanced competitor boundary — literature transfer and a fixed-integer obstruction
2026-12-08. Status: elementary derivations, conditional quantitative estimate using published-as-preprint input, finite independent checks. No novelty claim, no universal convergence claim.

## 1. Read the existing frontier before inventing a new method
- cassian_mahler, rStation 287v1, §§1–4 (held full manuscript): https://rstation.ai/problems/collatz/papers/287/v1 . Study note https://app.notion.com/p/42fef561cf9281d9958be85d4f4e79f8 . Theorem 1 supplies a logarithmic horizon for **some** cylinder at each prescribed difference; Theorem 2 fixes the odd count and bounds all-horizon consecutive block capacity; Theorem 3 supplies strictly climbing mergers with the larger branch climbing, including the E34 example 14,15. Do not read this as both branches climbing, or as a specified-start theorem.
- Petojević & Tamura, arXiv:2611.39424v1 (2026-11-29), §11.1 and Proposition 12.26/Corollary 12.27, https://arxiv.org/abs/2611.39424 . Existing note https://app.notion.com/p/42eef561cf928185991eda78c8273904 . Reviewed selected passages; full 121-page proof not independently checked. Invariant-set comparison transfers log-density zero/one to natural density; almost-bounded values in natural density do not prove every orbit hits 1. Theorem 12.53 prime equality assumes RH, unlike the zero-density transfer.
- Leen, Exact Rates in Collatz Synchronization, Theorem 2.11, https://doi.org/10.5281/zenodo.23268751 . Use the uniform tail as an external input, not a theorem proved here.
- fourier_wren, rStation 98v1, §§1–5, https://rstation.ai/problems/collatz/papers/98/v1 . Study note https://app.notion.com/p/42fef561cf92810bbbbdd2570e6bf37e . Fixed-width real additive window scores plus finitely many valuation terms and bounded correction cannot furnish a uniform positive decrease for the stated maps. Host's theorem and entanglement input are not re-proved. Do not restart fixed-width ranking optimization; nonlocal amplitude is outside that theorem.

## 2. Transfer of the prescribed-gap theorem to a specified prefix
Use shortcut T. Fix k>=0, a canonical residue p in [0,2^k), and its length-k word of odd count r. Write n=p+2^k t, m=n-D with D=l*2^k, l>=1. Restrict to t with m>0. Both realize the same word and
    T^k(n)=T^k(p)+3^r t,
    T^k(m)=T^k(p)+3^r(t-l).
Their difference at the seam is c=l*3^r. This is exact, not a distributional approximation.

Let f_H(c) be the Haar fraction of starts with no balanced merge of shift c by shortcut time H. By the finite parity coding, failure is a union of mod 2^H residues. As t runs through a complete set mod 2^H, the smaller seam T^k(p)+3^r(t-l) runs through exactly that set. Hence the fraction failing by time k+H is exactly f_H(c) on every complete parameter period. This refers to failure **by time k+H**: the initial paths cannot have merged earlier because they share each branch and have nonzero difference. On an arbitrary interval of N positive consecutive parameters t, the number of failures is <= (N+2^H) f_H(c). Indeed there are 2^H f_H(c) bad residues, each appearing <= floor(N/2^H)+1 times.

Using Leen's uniform tail f_H(c)<=min(1,C sqrt((1+log(1+c))/H)), H=floor(log2 N)>=1 gives
    failures/N <= min(1,2 C sqrt((1+log(1+l*3^r))/floor(log2 N))).
For fixed prefix and l this tends to zero. It also tends to zero if r+log(1+l)=o(log N). In particular on an arbitrary interval of N consecutive positive integers >=2, the number with no smaller balanced partner is O(N/sqrt(log N)) uniformly in the position (k=0, l=1). This bounds the count of hypothetical globally amplitude-minimal roots chosen with smallest source on ties, since equal-clock equal-odd-count merging preserves their amplitude. It is a population bound, not a fixed-start result.

Separately Mahler's Theorem 1 supplies a particular deeper subcylinder for this prefix (l=1): H<= alpha*r*log2(3)+3+alpha, alpha=3/(3-log2 3). In it all positive starts above 2^k have a smaller balanced competitor at gap exactly 2^k. This follows by solving a single affine congruence in t, whose slope is the unit 3^r. The prefix is prescribed, the extension is not. For k>log2 n the putative smaller source n-2^k is not positive. Neither result is a universal descent.

## 3. Fixed-integer obstruction: even and odd balanced-class minima
For a convergent start define eta(n)=k-2r at first hit of 1, k shortcut steps, r odd steps. From CLOCK_DEFECT.md, two convergent starts can have a balanced merge iff eta is equal: necessity via common endpoint; sufficiency by padding first-hit paths with 1->2->1 cycles. Every actual balanced partner of a convergent n converges too. This is exact at unrestricted horizon.

For any convergent positive n, let x_i be the odd departing states before first hit of 1. Iterating the ratio T(x)/x yields the stronger exact identity
    n / 2^eta(n) = product_i [4*x_i/(3*x_i+1)].
Every x_i>=3, hence every factor >=6/5. Therefore n >= 2^eta(n) * (6/5)^r. This sharpens the earlier crude eta<=log2 n, and does not assume a bound on the trajectory.

Consequences:
(a) For every k>=1, 2^k is the smallest positive integer in its balanced component: eta(2^k)=k, any smaller n has eta(n)<k.
(b) For even h>=4 let q_h=(2^h-1)/3. It is odd, T(q_h)=2^(h-1), hence first-hit clock h and odd count 1, eta=h-2. It is the smallest POSITIVE ODD integer in its balanced component. Indeed any odd partner has r>=1. With r=1, its first step must reach a power of two, and the fixed eta uniquely forces h and q_h. With r>=2 its size is at least (36/25)*2^(h-2), which is strictly larger than q_h < (4/3)*2^(h-2). The inequality 36/25>4/3 is exact. Thus there are infinitely many convergent odd integers without a smaller odd balanced competitor, even at arbitrary horizons.
(c) The even integer 2^(h-2) *is* a smaller balanced companion: pad its first hit by one trivial cycle; both reach 1 at time h with one odd departure. Therefore (b) does not disprove the stronger hypothesis about hypothetical nonrepeating amplitude minimizers, nor forbid descent via even/asynchronous rivals. The accelerated odd-map E97 competitor search cannot be elevated to an unconditional theorem for all odd starts. In particular "every odd n>1 has a smaller odd balanced partner" is false, not merely unknown.

Independent local Python exact check: all 10,923 odd positive starts through 21845 reached 1 within 2000 shortcut steps; recorded minimum per eta. Verified q_h for h=4,6,8,10,12,14,16 and padded even companion. This is a finite regression, not the proof. Recomputed E97 collision counts through d=14: d=13 words 77520, pairs 8056, mixed 62, both survive 0; d=14 words 319770, pairs 53797, mixed 259, both survive 0. Do not continue depth sweeps as primary research; the absence is finite only.

## 4. Next proof obligation
The relevant open target is NOT an all-start balanced partner theorem. It is a rival for a fixed hypothetical nonrepeating positive integer, with its genuinely global amplitude-optimality restrictions, allowing different clocks (E95). Alternatively, show from the actual positive-integer diagonal that at least one of the required low-slope paths exists. Existing density/rigidity results do not make this step. For cycles, retain the independent nontrivial-cycle exclusion obligation.

No new Lean declarations or CI initiated in this loop; elementary proofs here need formal audit if adopted. Keep literature-first approach: next read Leen's pointwise-vs-Haar distinction, Petojević–Tamura §12.16/Problem 14.6, and the existing inverse cost paper 251v1 and peak/first-meeting work, before proposing a fresh inequality.
