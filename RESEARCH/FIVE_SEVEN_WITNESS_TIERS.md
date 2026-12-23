# Witness tiers from the 343v1 certificate grammar

CONDITIONAL on the finite replay and height tallies in EVIDENCE/five_seven_si_replay_2026-12-23.txt §5 at c216e86f4473f2b63464b2e8c4aad1485dd1d5e9. Unrefereed deduction. Both universal goals OPEN. No transfer of the older 51/95 clocks.

Assume failure, with least failing positive unit N. Write T for the shortcut. There is a failing odd unit Q with both 5Q and 7Q convergent and N <= Q < 3448209 N. For the SAME selected Q the following nested claims hold.

* Some a in {5,7,25,35,49} admits T^i(aQ)=T^j(z) for a positive unit z<N and nonnegative i,j.
* If Q >= 19889 N, one can take a in {5,7}.
* If Q >= 139221 N, BOTH 5 and 7 admit such routes separately.

Here the substance is the provenance and short route form below. Mere eventual meetings are automatic from convergence. For a marked route with forward clock f and d terminal exponent-one inverses, take i=max(f-t,0), j=d+max(t-f,0) where q=2^t Q is the actual certificate cofactor. Thus t<=21 by the height bound. In particular d=0 forces f>=t (otherwise z>=aQ), giving actual forward descent below N. All grid marks have d=0. Only joint_tail needs a possibly positive d. Numerical maxima for f,d over the original data have not been independently established here.

## Proof

Follow the failing label along ordinary relatives. At each rise or first chained pair, one marked arm descends. If the other converges, stop HERE with a witness. Otherwise follow the failing arm. A terminal ordinary descent cannot be reached carrying failure. Terminal lower, direct, symbolic and joint-tail pairs give two marked routes. The reported intermediate upper ratios 1048576/243 and 5368709120/177147 are both below 139221. These nodes are possible witnesses despite the False flag in record_height. The recorded suprema suffice manually for these data. Future checks should enforce the bound at these nodes too.

In a terminal grid select a failing vertex of greatest degree in the closure. No directly marked vertex fails. Both successors are in the closure and converge. Write q for the selected vertex value, including its grid multiplier. Its ratio to N is at most G=8220835840/59049 < 139221 by the closed-vertex tally. If neither child is directly marked, both belong to the inferred set, so 7q <= G N and Q <= q < 19889 N. At least one grandchild is then directly marked. Otherwise the selected vertex, two children and three distinct grandchildren are all inferred, contradicting the reported maximum of five triangles per leaf (the checker counts the entire inferred set plus rises). The multiplier is 25, 35 or 49. The size cutoff is sharp for abstract grids: marking only degree three produces six inferred vertices.

Removing powers of two preserves all three labels and gives Q>=N by minimality. The clock formula follows by cancelling the initial halvings or appending the remaining halvings to the z side. This proves all tiers. The conditions constrain the witness selected by this argument, not arbitrary failing starts.

## Next discriminating check

Replay the SI with the intermediate guards enabled. Count inferred grid vertices without a directly marked child. If zero, the grandchild exception disappears. Otherwise record their exact clocks, ratios and classes. Separate direct forward descent from inverse-tail meeting. This is a structural audit, not a route to convergence on its own. Do not claim a reduction in practical difficulty without a new argument transferring marked-arm information to Q.
