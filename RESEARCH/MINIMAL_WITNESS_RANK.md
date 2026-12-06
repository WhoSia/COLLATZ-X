# Minimal witness rank and mixed valuation exclusion

Status: elementary paper proof, conditional on the existence of a counterexample. No solution, novelty claim, or Lean check. Builds on SINGLE_CLASS_TRIPLING.md.

Let U be the shortcut map, R convergence to 1. For z>0, z=2 mod3, write z=2^a u, u odd, h=a+3, X=3^h u-1, b=v2(X).
U(8z-1)=12z-1; U^h(8z-1)=X.
Define rho(z)=8z-1 if b=1; (32z-13)/9 if b>=2 and z=8 mod27; 4z-1 otherwise.
If b>=2, the odd run from 4z-1 has h-1 steps and ends at V=(X-2)/3=2 mod4. U^2(V)=X/4, hence U^(h+1)(4z-1)=U^(h+2)(8z-1). For z=27t+8, p=96t+27 satisfies U^3(p)=108t+31=4z-1. Thus rho(z) always coalesces with 12z-1. Also rho(z)>=27z/8: the special branch has z>=8; the other branches have z>=2.

If m is the least nonconvergent positive integer, m=min rho(z) over all z=2 mod3 with nonconvergent 12z-1. The inequality m<=rho(z) follows by coalescence. Conversely apply the rank table in SINGLE_CLASS_TRIPLING: all ordinary decreasing branches are impossible. For its conditional branch with m=1 mod3, z=(m+1)/4 and the terminal odd-run value of m is 2 mod4, so the terminal value from 8z-1 is 0 mod4 and rho(z)<=m. For m=0 mod3 and h_m>=3, z=(m+1)/8 and b=1, rho(z)=m. For the exceptional h_m=2 branch, w=(9m+5)/8=3 mod4, m=27 mod96 and z=(w+1)/4=(9m+13)/32=8 mod27. The odd-run terminal of w is 2 mod4, so b>=2 and rho(z)=m. In each case the conditional tripling edge yields a nonconvergent target and z<m, by ordinary coalescence and the affine parametrization. This proves equality.

Now choose z attaining that minimum. Set v=X/2^b, c=v3(v+1). Odd inverse I(v)=(2v-1)/3 is legal when v=2 mod3; I(v)+1=2(v+1)/3. After exactly c inverse odd steps, p=2^c(v+1)/3^c-1 is positive odd and U^c(p)=v. All these states are in the nonconvergent component, so p>=m and v>=m. Hence
  (m+1)*3^c*2^b <= 2^c*(3^h*u+2^b-1).
Since 2^b<=X/m<8*(3/2)^a<2^(a+4), b<=h. If b odd, v=1 mod3 and c=0. If b even, elementary LTE gives v3(2^b-1)=1+v3(b)<h (as b<=h, h>=3). Since 2^b(v+1)=3^h*u+2^b-1, c=1+v3(b). Furthermore p<3^h*u*2^(-b)*(2/3)^c; m>=27z/8 yields the strict necessary condition
  2^b*(3/2)^c < 8*(3/2)^a,
equivalently b+c*log2(3/2)<3+a*log2(3/2).
No density or convergence conclusion. For a=0 only b=1,2 remain; for a=7 b=6 is excluded but b=7 allowed by this bound. b=1 survives for arbitrarily large a: choose u odd with 3^(a+3)u=3 mod4 and 2^a u=2 mod3 by CRT. The rank and inverse condition alone do not imply contradiction. Next investigate successive mixed runs at the SAME minimal-rank component, not a larger fixed residue sieve.

Exact local replay: 100000 admissible z<=300000, plus 8208 long controls a<=512, odd u<=95. 50000 ordinary b>=2, 5556 special rank branches, 18111 ordinary p<rho(z). All assertions passed. Those 18111 are exclusions for the minimum-rank witness only, not proof of convergence or density of exceptions. No engine changes. The earlier chat's five-row reduction/count was not reproduced and is not used here. No new literature was needed; pending missing-literature ledger not changed in this round.
