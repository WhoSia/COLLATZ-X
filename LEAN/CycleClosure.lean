import BlockLattice

/-! E90: close the affine-cycle to normalized-span proof chain. -/
namespace CollatzX.BlockLattice

/-- A finite chain of integer numerators with a common denominator parameter q. -/
def Chain (P Q q : ℤ) : List ℤ → ℤ → ℤ → Prop
  | [], x, y => y = x
  | b :: bs, x, y => ∃ z, P*z = Q*x+q*b ∧ Chain P Q q bs z y

theorem chainEval (P Q q : ℤ) (bs : List ℤ) (x y : ℤ)
    (hc : Chain P Q q bs x y) :
    P^bs.length*y = Q^bs.length*x+q*evalDigits P Q bs := by
  induction bs generalizing x y with
  | nil =>
    change y = x at hc
    simp [evalDigits, hc]
  | cons b bs ih =>
    change ∃ z, P*z = Q*x+q*b ∧ Chain P Q q bs z y at hc
    obtain ⟨z, hz, ht⟩ := hc
    have he := ih z y ht
    simp only [List.length_cons, evalDigits]
    calc
      P^(bs.length+1)*y = P*(P^bs.length*y) := by rw [pow_succ]; ring
      _ = P*(Q^bs.length*z+q*evalDigits P Q bs) := by rw [he]
      _ = Q^bs.length*(P*z)+q*P*evalDigits P Q bs := by ring
      _ = Q^(bs.length+1)*x+q*(Q^bs.length*b+P*evalDigits P Q bs) := by
        rw [hz, pow_succ]; ring

theorem geometricEval (P Q : ℤ) (ds : List ℤ) :
    P^ds.length-Q^ds.length = (P-Q)*evalDigits P Q (ds.map fun _ => (1 : ℤ)) := by
  induction ds with
  | nil => simp [evalDigits]
  | cons d ds ih =>
    simp only [List.length_cons, List.map_cons, evalDigits, List.length_map, mul_one]
    rw [pow_succ P ds.length, pow_succ Q ds.length]
    calc
      P^ds.length*P-Q^ds.length*Q = P*(P^ds.length-Q^ds.length)+(P-Q)*Q^ds.length := by ring
      _ = (P-Q)*(Q^ds.length+P*evalDigits P Q (ds.map fun _ => (1 : ℤ))) := by rw [ih]; ring

theorem evalNonneg (P Q : ℤ) (hp : 0 ≤ P) (hq : 0 ≤ Q) (ds : List ℤ)
    (hb : ∀ d ∈ ds, 0 ≤ d) : 0 ≤ evalDigits P Q ds := by
  induction ds with
  | nil => simp [evalDigits]
  | cons d ds ih =>
    have hd := hb d (by simp)
    have ht := ih (fun e he => hb e (List.mem_cons_of_mem _ he))
    exact add_nonneg (mul_nonneg (pow_nonneg hq _) hd) (mul_nonneg hp ht)

theorem evalPositive (P Q : ℤ) (hp : 0 < P) (hq : 0 < Q) (ds : List ℤ)
    (hb : ∀ d ∈ ds, 0 ≤ d) (d : ℤ) (hd : d ∈ ds) (hdp : 0 < d) :
    0 < evalDigits P Q ds := by
  induction ds with
  | nil => simp at hd
  | cons a ds ih =>
    have ha := hb a (by simp)
    have ht : ∀ e ∈ ds, 0 ≤ e := fun e he => hb e (List.mem_cons_of_mem _ he)
    rcases List.mem_cons.mp hd with h | h
    · subst a
      exact add_pos_of_pos_of_nonneg (mul_pos (pow_pos hq _) hdp)
        (mul_nonneg (le_of_lt hp) (evalNonneg P Q (le_of_lt hp) (le_of_lt hq) ds ht))
    · exact add_pos_of_nonneg_of_pos (mul_nonneg (pow_nonneg (le_of_lt hq) _) ha)
        (mul_pos hp (ih ht h))

def geom (P Q : ℤ) (ds : List ℤ) : ℤ := evalDigits P Q (ds.map fun _ => (1 : ℤ))
def residual (P Q q g : ℤ) (ds : List ℤ) : ℤ := Int.gcd (q*g) (geom P Q ds)

/-- No integral-mean hypothesis: derive the integer directly from a closed chain. -/
theorem cycleMean (P Q q g b0 K z : ℤ) (ds : List ℤ)
    (hp : 0 < P) (hQ : 0 < Q) (hK : 0 < K)
    (hb : ∀ d ∈ ds, 0 ≤ d ∧ d ≤ K) (hzero : (0 : ℤ) ∈ ds) (hmax : K ∈ ds)
    (hc : Chain P Q q (ds.map fun d => b0+g*d) z z) :
    ∃ t : ℤ, 0 < t ∧ t < residual P Q q g ds*K ∧
      residual P Q q g ds*evalDigits P Q ds = t*geom P Q ds ∧
      q*g*t = residual P Q q g ds*((P-Q)*z-q*b0) := by
  let S := geom P Q ds
  let T := evalDigits P Q ds
  let H := residual P Q q g ds
  have hS : 0 < S := by
    refine evalPositive P Q hp hQ (ds.map fun _ => (1 : ℤ)) ?_ 1 ?_ (by norm_num)
    · intro d hd
      obtain ⟨e, he, rfl⟩ := List.mem_map.mp hd
      norm_num
    · exact List.mem_map.mpr ⟨0, hzero, rfl⟩
  have hT : 0 < T := evalPositive P Q hp hQ ds (fun d hd => (hb d hd).1) K hmax hK
  have hTS : T < K*S := by
    have hcpos : 0 < evalDigits P Q (ds.map fun d => K-d) := by
      refine evalPositive P Q hp hQ (ds.map fun d => K-d) ?_ K ?_ hK
      · intro a ha
        obtain ⟨d, hd, rfl⟩ := List.mem_map.mp ha
        exact sub_nonneg.mpr (hb d hd).2
      · exact List.mem_map.mpr ⟨0, hzero, by ring⟩
    have hf : (fun d : ℤ => K-d) = (fun d => (-1 : ℤ)*d-(-K)) := by funext d; ring
    rw [hf, evalShift] at hcpos
    change 0 < (-1 : ℤ)*T-(-K)*S at hcpos
    linarith
  have hH : 0 < H := by
    change 0 < (Int.gcd (q*g) S : ℤ)
    exact_mod_cast Int.gcd_pos_of_ne_zero_right (q*g) (ne_of_gt hS)
  have hclosure := chainEval P Q q _ z z hc
  simp only [List.length_map] at hclosure
  have hgeom : P^ds.length-Q^ds.length = (P-Q)*S := geometricEval P Q ds
  have heval : evalDigits P Q (ds.map fun d => b0+g*d) = g*T+b0*S := by
    have hf : (fun d : ℤ => b0+g*d) = (fun d => g*d-(-b0)) := by funext d; ring
    rw [hf, evalShift]
    change g*T-(-b0)*S = g*T+b0*S
    ring
  rw [heval] at hclosure
  have hd : (P^ds.length-Q^ds.length)*z = q*(g*T+b0*S) := by
    rw [sub_mul, hclosure]; ring
  rw [hgeom] at hd
  have hrel : S*((P-Q)*z-q*b0) = q*g*T := by
    calc
      S*((P-Q)*z-q*b0) = (P-Q)*S*z-q*b0*S := by ring
      _ = q*(g*T+b0*S)-q*b0*S := by rw [hd]
      _ = q*g*T := by ring
  have hbez : H = (q*g)*Int.gcdA (q*g) S+S*Int.gcdB (q*g) S := Int.gcd_eq_gcd_ab _ _
  let t := Int.gcdA (q*g) S*((P-Q)*z-q*b0)+Int.gcdB (q*g) S*T
  have hm : H*T = t*S := by
    calc
      H*T = Int.gcdA (q*g) S*(q*g*T)+Int.gcdB (q*g) S*S*T := by rw [hbez]; ring
      _ = t*S := by rw [← hrel]; dsimp [t]; ring
  have ht0 : 0 < t := by
    by_contra! hn
    have h1 := mul_pos hH hT
    have h2 := mul_nonpos_of_nonpos_of_nonneg hn (le_of_lt hS)
    linarith
  have ht1 : t < H*K := by
    by_contra! hn
    have h1 := mul_lt_mul_of_pos_left hTS hH
    have h2 := mul_le_mul_of_nonneg_right hn (le_of_lt hS)
    nlinarith
  have hscale : q*g*t = H*((P-Q)*z-q*b0) := by
    apply (mul_left_cancel₀ (ne_of_gt hS))
    calc
      S*(q*g*t) = q*g*(t*S) := by ring
      _ = H*(q*g*T) := by rw [← hm]; ring
      _ = S*(H*((P-Q)*z-q*b0)) := by rw [← hrel]; ring
  exact ⟨t, ht0, ht1, hm, hscale⟩

/-- End-to-end normalized span obstruction for closed integer affine chains. -/
theorem closedChainSpan (P Q q g b0 K z : ℤ) (ds : List ℤ)
    (hp : 0 < P) (hQ : 0 < Q) (hK : 0 < K) (hcop : Int.gcd P Q = 1)
    (hb : ∀ d ∈ ds, 0 ≤ d ∧ d ≤ K) (hzero : (0 : ℤ) ∈ ds) (hmax : K ∈ ds)
    (hc : Chain P Q q (ds.map fun d => b0+g*d) z z) :
    P < residual P Q q g ds*K := by
  obtain ⟨t, ht0, ht1, hm, _⟩ := cycleMean P Q q g b0 K z ds hp hQ hK hb hzero hmax hc
  have hz := Int.gcd_eq_gcd_ab P Q
  rw [hcop] at hz
  norm_num at hz
  have hbez : Int.gcdB P Q*Q+Int.gcdA P Q*P = 1 := by linarith
  have hH : 0 ≤ residual P Q q g ds := by unfold residual; positivity
  exact mixedSpanLower P Q (Int.gcdB P Q) (Int.gcdA P Q) _ K t ds hp hbez hH ht0 ht1 hb hzero hm

/-- Positive multiples below twice P are uniquely P. -/
theorem oneMultiple (P t : ℤ) (hp : 0 < P) (ht : 0 < t) (hu : t < 2*P)
    (hd : P ∣ t) : t = P := by
  obtain ⟨k, hk⟩ := hd
  have h0 : 1 ≤ k := by
    by_contra! hn
    have hh := mul_nonpos_of_nonneg_of_nonpos (le_of_lt hp) (show k ≤ 0 by omega)
    linarith
  have h1 : k ≤ 1 := by
    by_contra! hn
    have hh := mul_le_mul_of_nonneg_left (show 2 ≤ k by omega) (le_of_lt hp)
    nlinarith
  have he : k = 1 := by omega
  simp [hk, he]

/-- Low normalized height allows only alternating binary edges. -/
theorem binaryLowHeightEdge (P Q H t t' a b : ℤ)
    (hQ : 0 < Q) (hp : Q < P) (hH : H ≤ 2*P)
    (ht : 0 < t) (htu : t < H) (ht' : 0 < t') (ht'u : t' < H)
    (ha : a = 0 ∨ a = 1) (hb : b = 0 ∨ b = 1)
    (haD : P ∣ t-H*a) (hbD : P ∣ t'-H*b)
    (he : P*t' = Q*t+H*(P-Q)*a) : a ≠ b ∧ H = P+Q := by
  have hp0 : 0 < P := by linarith
  have hzero (v : ℤ) (hv : 0 < v) (hvu : v < H) (hd : P ∣ v- H*0) : v = P := by
    apply oneMultiple P v hp0 hv (by linarith)
    simpa using hd
  have hone (v : ℤ) (hv : 0 < v) (hvu : v < H) (hd : P ∣ v-H*1) : v = H-P := by
    have hh : P ∣ H-v := by
      obtain ⟨k, hk⟩ := hd
      exact ⟨-k, by nlinarith⟩
    have h := oneMultiple P (H-v) hp0 (by linarith) (by linarith) hh
    linarith
  rcases ha with rfl | rfl <;> rcases hb with rfl | rfl
  · have h1 := hzero t ht htu haD
    have h2 := hzero t' ht' ht'u hbD
    rw [h1, h2] at he
    simp only [mul_zero, add_zero] at he
    have hpos := mul_pos hp0 (sub_pos.mpr hp)
    exfalso; nlinarith
  · have h1 := hzero t ht htu haD
    have h2 := hone t' ht' ht'u hbD
    rw [h1, h2] at he
    refine ⟨by norm_num, ?_⟩
    have hz : P*(H-(P+Q)) = 0 := by nlinarith
    have hz' := (mul_eq_zero.mp hz).resolve_left (ne_of_gt hp0)
    linarith
  · have h1 := hone t ht htu haD
    have h2 := hzero t' ht' ht'u hbD
    rw [h1, h2] at he
    refine ⟨by norm_num, ?_⟩
    have hz : P*(H-(P+Q)) = 0 := by nlinarith
    have hz' := (mul_eq_zero.mp hz).resolve_left (ne_of_gt hp0)
    linarith
  · have h1 := hone t ht htu haD
    have h2 := hone t' ht' ht'u hbD
    rw [h1, h2] at he
    have hpos := mul_pos hp0 (sub_pos.mpr hp)
    exfalso; nlinarith

/-- Both adjacent digits equal a binary digit: the nonzero distance to its
endpoint is divisible by PQ. This does not assume H is a cycle denominator. -/
theorem sameDigitLarge (P Q H t d u v : ℤ)
    (hp : 0 < P) (hq : 0 < Q) (hbez : u*Q+v*P=1)
    (ht : 0 < t) (htu : t < H) (hd : d=0 ∨ d=1)
    (hP : P ∣ t-H*d) (hQ : Q ∣ t-H*d) : P*Q < H := by
  obtain ⟨k, hk⟩ := hQ
  have hkP : P ∣ Q*k := by rw [← hk]; exact hP
  obtain ⟨l, hl⟩ := cancelFactor P Q u v k hbez hkP
  have he : t-H*d = P*Q*l := by rw [hk, hl]; ring
  have hpq := mul_pos hp hq
  rcases hd with rfl | rfl
  · have hlpos : 1 ≤ l := by
      by_contra! hn
      have hh := mul_nonpos_of_nonneg_of_nonpos (le_of_lt hpq) (show l≤0 by omega)
      nlinarith
    have hh := mul_le_mul_of_nonneg_left hlpos (le_of_lt hpq)
    nlinarith
  · have hlneg : l ≤ -1 := by
      by_contra! hn
      have hh := mul_nonneg (le_of_lt hpq) (show 0≤l by omega)
      nlinarith
    have hh := mul_le_mul_of_nonneg_left hlneg (le_of_lt hpq)
    nlinarith

/-- Transfer an actual numerator edge to the normalized integer coordinate. -/
theorem normalizedStep (P Q q g b0 H z z' t t' d : ℤ)
    (hn : q*g ≠ 0)
    (hz : P*z'=Q*z+q*(b0+g*d))
    (ht : q*g*t=H*((P-Q)*z-q*b0))
    (ht' : q*g*t'=H*((P-Q)*z'-q*b0)) :
    P*t'=Q*t+H*(P-Q)*d := by
  apply (mul_left_cancel₀ hn)
  calc
    (q*g)*(P*t') = P*(q*g*t') := by ring
    _ = P*(H*((P-Q)*z'-q*b0)) := by rw [ht']
    _ = H*((P-Q)*(P*z')-P*q*b0) := by ring
    _ = H*((P-Q)*(Q*z+q*(b0+g*d))-P*q*b0) := by rw [hz]
    _ = Q*(H*((P-Q)*z-q*b0))+(q*g)*(H*(P-Q)*d) := by ring
    _ = (q*g)*(Q*t+H*(P-Q)*d) := by rw [← ht]; ring

/-- A normalized edge supplies its forward and backward residue constraints. -/
theorem normalizedResidues (P Q H t t' d u v : ℤ)
    (hbez : u*Q+v*P=1)
    (he : P*t'=Q*t+H*(P-Q)*d) :
    (P ∣ t-H*d) ∧ (Q ∣ t'-H*d) := by
  have heq : Q*(t-H*d) = P*(t'-H*d) := by linear_combination -he
  have hP : P ∣ Q*(t-H*d) := ⟨t'-H*d, heq⟩
  have hQ : Q ∣ P*(t'-H*d) := ⟨t-H*d, heq.symm⟩
  have hbez' : v*P+u*Q=1 := by linarith only [hbez]
  exact ⟨cancelFactor P Q u v _ hbez hP, cancelFactor Q P v u _ hbez' hQ⟩

/-- Equal binary labels on adjacent normalized edges require height above PQ. -/
theorem repeatedBinaryEdge (P Q H t₀ t₁ t₂ d u v : ℤ)
    (hp : 0 < P) (hq : 0 < Q) (hbez : u*Q+v*P=1)
    (ht : 0 < t₁) (htu : t₁ < H) (hd : d=0 ∨ d=1)
    (hleft : P*t₁=Q*t₀+H*(P-Q)*d)
    (hright : P*t₂=Q*t₁+H*(P-Q)*d) :
    P*Q < H := by
  have hP := (normalizedResidues P Q H t₁ t₂ d u v hbez hright).1
  have hQ := (normalizedResidues P Q H t₀ t₁ d u v hbez hleft).2
  exact sameDigitLarge P Q H t₁ d u v hp hq hbez ht htu hd hP hQ

#print axioms normalizedStep
#print axioms normalizedResidues
#print axioms repeatedBinaryEdge
#print axioms chainEval
#print axioms geometricEval
#print axioms cycleMean
#print axioms closedChainSpan
#print axioms binaryLowHeightEdge
#print axioms sameDigitLarge
end CollatzX.BlockLattice
