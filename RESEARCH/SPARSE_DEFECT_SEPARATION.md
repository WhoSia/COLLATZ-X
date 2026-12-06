# Sparse defect blocks and S-unit seam separation

2026-12-07. Paper proof using Evertse–Schlickewei–Schmidt (ESS). No novelty claim; does not establish unrestricted Collatz.

## 1. Exact shifted block dynamics

On x=3 mod8 the shortcut word odd, odd, even gives G(x)=(9x+5)/8. On x=1 mod8 the word odd, even gives H(x)=(3x+1)/4. Consider an actual positive orbit tail composed entirely of these blocks, with odd boundary states. The coordinate X=x+5 sends G to 9X/8 and H to 3X/4+3/2. Infinitely many H must occur: otherwise a fixed positive X would be divisible by 8^L for every L, from integrality of all remaining G blocks. At the states X_i immediately after H, let L_i>=0 count the G blocks preceding the next H. Then
    X_(i+1)=A_i X_i+3/2, A_i=(3/4)*(9/8)^L_i.
For sufficiently late seams the input of H is 1 mod3 (both G,H output 1 mod3). Thus v3(X_i)=1 since X_i=3*(X_pre+2)/4 and 3 divides X_pre. At the end of the next G run, x=1 mod8, so v2(X_pre)=1. Hence v2(X_i)=3L_i+1. Write X_i=6*8^L_i*u_i, gcd(u_i,6)=1; then
    3^(2L_i+1)*u_i+1=4*8^L_(i+1)*u_(i+1).
This is a convenient exact seam normalization, not a claim all divergent orbits obey this restricted block alphabet.

## 2. Fixed-support separation, allowing arbitrarily long G runs

Let S be any finite prime set; enlarge to S'=S union {2,3}. Assume X_i and X_(i+r) are S'-smooth positive integers, r>=1 fixed. Expand r episodes:
    X_(i+r)=(prod A_j)*X_i+(3/2)*sum_{k=i}^{i+r-1} prod_{j=k+1}^{i+r-1} A_j.
After dividing by X_(i+r), this is a sum of r+1 positive rational S'-units equal to 1. No nonempty subsum vanishes. ESS Theorem 1.1 supplies finitely many such tuples for fixed S',r, independently of the L_j. The last coordinate is 3/(2 X_(i+r)); it determines the final integer. Thus the possible endpoints are finite even across all such finite segments, not merely a single orbit. Moreover A_i...A_(i+r-1)=(3/4)^r*(9/8)^sum L, and positivity plus X_i>=1 bounds sum L once the final value is bounded. The initial values are bounded as well. On a non-eventually-periodic actual orbit all states are distinct, so only finitely many pairs at distance r have S-smooth endpoints. Union over 1<=r<=R yields eventual gaps >R, and hence zero upper asymptotic density in the seam index for each fixed S. The same applies to reduced units u_i, since adjoining 2,3 preserves smoothness. No claim about natural density over initial integers or about cycles.

The important difference from using ESS with a fixed raw time horizon is that sum L is not assumed bounded. Positivity removes degeneracy and the fixed terminal correction identifies the endpoint. Generalizes to finite menus of positive affine corrections and arbitrary homogeneous S-unit stretches with the final correction chosen from a finite positive set. For unrestricted shortcut blocks in shifted coordinates the odd step has negative correction -2, so cancellation is a real obstacle; this theorem does not automatically apply there. Nor is there any forcing result that a nonperiodic orbit must frequently visit smooth seams. Do not claim resolution or proximity from this necessary condition.

## 3. Literature and formal verification

ESS, Linear equations in variables which lie in a multiplicative group, Annals of Mathematics 155 (2002), 807–836, https://annals.math.princeton.edu/2002/155-3/p04 and https://arxiv.org/abs/math/0409604 . Existing Drive holding verified by arXiv identifier: https://drive.google.com/file/d/1HsY2GyQv0jaljcBRrAXb6S3U6mOyvusD/view . No new missing item. Existing canonical ledger not modified; prior pending ledger issue remains.

Prior MixedLadder 13 declarations: run 47670228906 both jobs passed; Lean job 146147410413, Lean 4.19.0, mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b, source SHA256 a0a8f499dd7b7cd0f028219aa0043c75b557642a8f51e472c78cd730175179f2. All 13 printed axiom dependencies are subsets of propext, Quot.sound, Classical.choice, no sorryAx.

Added seven elementary declarations in MixedLadder.lean at 6ca469c7cd32db8552fd3f3a659cc67c96870ebc: halfBlock, episodePath, episodeGainPos, episodeExpansion, episodeOffsetsPos, terminalOffset, normalizedTerminalInjective. Run 47679919601 in progress at first query. No intentional sorry or new axioms. ESS theorem and smoothness/finiteness/density argument are not Lean-checked; the deep theorem is not inserted as an axiom. No new Python or engine module. Next: seek actual forcing of bounded prime supports, or move to general signed affine offsets and control degeneracy; retain independent cycle attacks. Generalized Collatz undecidability is a uniform barrier, not proof of independence of the classical statement. Both universal obligations OPEN.
