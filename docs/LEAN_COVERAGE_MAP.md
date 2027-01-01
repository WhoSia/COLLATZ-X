# LEAN_COVERAGE_MAP — Python ↔ Lean 정직 대응표 (2026-12-31)

> 현행 정본 포인터(2027-01-02): 이 표는 2026-12-31 기준이다. 그 뒤 추가된 `SignSensitive.lean`(E108)·`NonFirstMeeting.lean`(E110)·`FutureMeeting.lean`(E111)의 커널 영수증과 대응은 `LEAN/README.md`와 `docs/ARCHITECTURE_MAP.md` §5를 정본으로 본다.

기준 커밋 `884e71f` (`WhoSia/COLLATZ-X` `main`). 이 표는 **무엇이 Lean 커널로 증명됐고, 무엇이 아니며, 아닌 이유가 무엇인지**만 적는다. Lean 라벨은 "형식 증명 완료"를 뜻할 뿐 수학적 참·새로움의 판정이 아니다. Collatz 추측(발산 배제·비자명 순환 배제)은 여전히 OPEN이다.

## 0. 검증 환경과 재현

- 도구: `elan 4.1.2`, Lean `4.19.0 (6caaee842e94)`, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` (v4.19.0, `lake-manifest.json`).
- `ParityClock.lean`은 **Mathlib 없이 core Lean 4만**으로 컴파일된다: `~/.elan/toolchains/leanprover--lean4---v4.19.0/bin/lean LEAN/ParityClock.lean` → exit 0, `#print axioms`는 `propext, Quot.sound` (일부 `Classical.choice`)만.
- `AttractorAudit.lean`은 좁은 import(`Mathlib.Tactic.Ring`, `NormNum`)만 쓴다: `cd LEAN && lake env lean AttractorAudit.lean` → exit 0 (약 30초), `sorryAx` 0.
- `grep -nE 'sorry|admit|native_decide' LEAN/*.lean` → 0건 (2026-12-31). `axiom` 선언 0건.
- CI `.github/workflows/verify-lemmas.yml`는 기존 17개 파일만 컴파일한다. 이번 작업 환경의 GitHub App에는 `workflows` 권한이 없어 워크플로에 새 두 파일을 추가하지 못했다(workflow 파일 push 거부). 따라서 `ParityClock.lean`·`AttractorAudit.lean`의 커널 검증은 위 로컬 `lean`/`lake env lean` 실행이 전부이며, 호스팅 CI 통과는 주장하지 않는다.

## 1. 이번에 추가한 Lean 정리 (2026-12-31)

### 1.1 `LEAN/ParityClock.lean` (core Lean, sorry 없음) — 16 theorems

쇼트컷 map `T(n)=n/2` (짝수), `(3n+1)/2` (홀수)에 대해 `T^k(n) = (3^{S_k(n)} n + B_k(n)) / 2^k`를 정확한 자연수 항등식으로 세운다. `B_{k+1}=3B_k+2^k`(홀수 스텝)·`B_{k+1}=B_k`(짝수 스텝)는 `PYTHON/necessary_tree.py`의 `replay_word`가 쓰는 재귀다.

| 정리 | 내용 | Python에서 가정하던 곳 |
|---|---|---|
| `affine_repr` | `2^k T^k(n) = 3^{S_k(n)} n + B_k(n)` | `necessary_tree.py` `replay_word`, `terras_stopping_check.py` (B) |
| `shift_clock` | `T^k(n+2^k t) = T^k(n) + 3^{S_k(n)} t`, `S_k`·`B_k` 불변 | `variable_length.py`, `audit_tree.py`의 class 대표성 |
| `word_shift` | 길이 `k` 패리티 워드는 `n mod 2^k`에만 의존 | `necessary_tree.py`, `audit_tree.py` |
| `word_eq_congr`, `word_injective` | 같은 워드 ⟺ `n ≡ m (mod 2^k)`; `2^k` 미만에서 단사 | `terras_stopping_check.py` (D) 주기성(전단사) |
| `stopping_coeff_lt` | `0<n`, `T^k(n)<n` ⟹ `3^{S_k(n)} < 2^k` | `terras_stopping_check.py` (A) `tau ≤ sigma` |
| `cycle_no_multiple_of_three` | `T`의 주기 궤도에 3의 배수는 없다 | `documented classical fact` (이전 Lean 0) |
| `advance`/`iterate_halve`/`pred_multiple_of_three` 등 보조 5개 | 위 정리의 보조 정리 | — |

### 1.2 `LEAN/AttractorAudit.lean` (Mathlib 좁은 import, sorry 없음) — 13 theorems

arXiv `2611.11641`(Dağlı et al., 2026)의 "Lean 4 20 theorems, 0 sorry" 주장을 독립 재구현으로 감사한 것이다. arXiv 소스의 `anc/CollatzAttractor.lean`은 **LICENSE 파일이 없고**(헤더에 MIT/Apache 문구만 있고 arXiv 라이선스는 non-exclusive distribution) 코드를 복사하지 않았으며, 공개된 20개 정리는 전부 `c=±1`, `s_pi=0`을 형식 매개변수로 둔 **유리수 항등식**(`ring`/`norm_num`)일 뿐 실해석·`π`·`sin/cos`·복소동역학·2-adic 측도는 전혀 형식화하지 않았다.

| 정리 | 내용 |
|---|---|
| `cycle_multiplier_O12`, `cycle_multiplier_O142` | 두 기본 주기의 승수 `3/4` (논문과 일치) |
| `second_iterate_jet_at_1/_2` | `g''(1)/π² = 39/16`, `g''(2)/π² = 27/16` (일치) |
| `schwarzian_even_formula` | 짝수 정수 `n=2k`: `S(f)=3π² − (3/8)(1+4k)²π⁴` (일치, eq.16) |
| `schwarzian_odd_formula` | 홀수 정수 `n=2k+1`: `S(f)=−π² − (3+4k)²π⁴/24` |
| `paper_schwarzian_odd_erratum` | 논문 eq.(17)의 계수 `1/6`은 `1/24`의 4배 오식 — `P=π²≠0`에서 불일치 |
| `koenigs_c2_true`, `koenigs_d2_true` | 논문 자신의 식 `2c₂(μ²−μ)+g''=0`의 해는 `+13π²/2`, `+9π²/2` |
| `koenigs_c2_paper`, `koenigs_d2_paper` | 논문·arXiv Lean이 적은 `−13π²/2`, `−9π²/2`는 부호 반대 |
| `ten_cycle_damping`, `haar_block_contraction` | `(3/4)^10=59049/1048576<3/50`, `2^10(1/2)^5(3/2)^5=243<1024` (일치) |

**감사 결론**: 20개 "machine-checked" 정리는 기초 산술이고, 해석·동역학 주장(Thm 3.1, 4.1, 5.1, 6.1)은 Lean 밖이다. 그중 eq.(17)와 Koenigs 계수 부호 2건은 논문 본문 자체와 어긋난다.

## 2. 기존 Lean 17파일 ↔ Python 대응 (모두 그대로 유효)

| Lean | theorems | 대응 Python | 커버리지 경계 |
|---|---:|---|---|
| `E45.lean` | 7 | `paired_prefix.py`, `check_e45.py`, `geodesic.py` | E45 항등식만; 최소 반례 정리 전체는 아님 |
| `BlockLattice.lean` | 9 | `block_lattice.py` | 정규화 격자 대수; 실제 Collatz 블록 환원은 paper proof |
| `CycleClosure.lean` | 12 | `normalized_states.py` | 닫힌 affine cycle 평가; valuation 목록 환원은 미형식화 |
| `VariableClock.lean` | 12 | `variable_clock.py` | 가변 비용 워드 항등식; 홀수 끝점 존재성 등 미형식화 |
| `InverseWords.lean` | 12 | `inverse_cost.py`, `inverse_first_passage.py`, `reverse_cover.py` | 역워드 항등식·첫 수축 지수; Haar 합 추정은 Python 증명서 |
| `RecordFrontier.lean` | 7 | `record_frontier.py` | prefix 비율 비교; 전방 열거 완전성은 paper proof |
| `OptimalPrefix.lean` | 6 | `optimal_prefix.py` | almost-injective 손실·suffix 스케일; 궤도 분해는 paper proof |
| `CompetitorEnvelope.lean` | 13 | `h_clock_packing.py`, `optimal_chains.py` | 스칼라 봉투·H-clock; 무한 사슬·점근 봉투는 paper proof |
| `Return27.lean` | 8 | `return27.py` | `Fin 27` 유한 decide; 높이/복귀 deadline은 paper proof |
| `MixedLadder.lean` | 83 | (`record_gaps.py` 계열 사다리 진단) | 사다리 인증 산술; Python 모듈과 1:1 아님 |
| `RotationLocalization.lean` | 12 | `rotation_localization.py`, `cycle_swaps.py` | `lemmaA_core`까지; Lemma A 크기 경계는 paper proof |
| `Shadow17.lean` | 3 | `shadow17_reference.py` | 유리수 차단; 궤도-곱 표현은 가설 |
| `Shadow17Transport.lean` | 6 | `shadow17_excess_oracle.py` | 가상/실제 전송; 전역 배제 주장 아님 |
| `PairKernel.lean` | 12 | `pair_absorption_check.py` | one-step kernel 항등식; drift·Green 함수 경계 미형식화 |
| `OffsetOne.lean` | 16 | `d1_union_check.py`, `fourier_label_check.py` | offset-one 병합·주기; Fourier 라벨 전이는 Python 검산만 |
| `FourierCompletion.lean` | 3 | `fourier_completion_barrier.py` | Parseval은 가설(`hpars`); `ZMod D` Parseval 미형식화 |
| `TranslationWindow.lean` | 3 | `translation_window_barrier.py` | 합산 평균만; 커널 이동불변은 가설 |
| **`ParityClock.lean`** (신규) | **16** | `necessary_tree.py`, `terras_stopping_check.py`, `audit_tree.py`, `variable_length.py` | **§1.1** |
| **`AttractorAudit.lean`** (신규) | **13** | (Python 대응 없음 — arXiv `2611.11641` 감사) | **§1.2** |

## 3. Python 119개 모듈 전수 분류

### A. Lean 대응 있음 (25개)

`affine_descent`, `block_lattice`, `check_e45`, `cycle_swaps`, `d1_union_check`, `fourier_completion_barrier`, `fourier_label_check`, `geodesic`, `h_clock_packing`, `inverse_cost`, `inverse_first_passage`, `normalized_states`, `optimal_prefix`, `pair_absorption_check`, `paired_prefix`, `record_frontier`, `return27`, `reverse_cover`, `rotation_localization`, `shadow17_excess_oracle`, `shadow17_reference`, `terras_stopping_check`, `translation_window_barrier`, `variable_clock`, `necessary_tree`

각 모듈의 대응 Lean과 경계는 §1·§2 표 그대로다. "대응 있음"은 모듈의 모든 주장이 형식화됐다는 뜻이 아니다.

### B. Lean 없음 — 유한·정확 산술 검산/진단 (45개)

정리 주장이 아니라 유한 범위 계산·회귀·모델 진단이므로 Lean 정리 의무가 없다.

`amplitude_series`, `asynchronous_joins`, `audit_tree`, `binary_interval_lift`, `canonical_dyadic_escape`, `clock_defect`, `coefficient_survival`, `cost_size`, `counted_coalescence`, `cross_count`, `cumulative_gap_audit`, `cycle_bw_mod_d_census`, `cycle_defect`, `cycle_integer_m_lower_check`, `defect_approx`, `defect_weighted`, `diagonal_audit`, `distributed_crossing`, `finite_check`, `fixed_horizon_census`, `four_arm_carry`, `four_arm_phase`, `four_arm_renewal`, `four_arm_return_words`, `fourier_dilation_check`, `frontier`, `interval_residue_transport`, `measure_audit`, `minus_one_model`, `mixed_anchor`, `near_return`, `occupation_accounting`, `optimal_chains`, `paper_controls`, `progression_sync`, `qcycle_discrepancy`, `qmodel_basin_defect`, `record_bridge`, `record_gaps`, `rhin_localization_threshold`, `signed_anchor_audit`, `two_sided_correction_audit`, `valuation_collision`, `variable_length`, `verify_crt_barrier`

### C. Lean 없음 — 일반 명제 주장, 형식화 미착수 (45개)

차단 조건은 공통으로 **(i)** 머신러리 부재(현재 Lean 프로젝트에 `ZMod`·p-adic·실해석 기반 정리가 거의 없음), **(ii)** 정리의 일부가 무한·점근 진술(Tao류 밀도, Haar 극한, 무한 사슬), **(iii)** 원 논문/보고서 증명의 핵심 보조정리가 `RESEARCH/`·`BARRIERS/`의 paper proof로만 존재하는 경우다. 하나씩 확인되지 않았으므로 "미착수"로 정직하게 둔다.

`all_shift_check`, `bounded_discrepancy_scale_pinning`, `bounded_discrepancy_short_runs`, `common_endpoint_tail`, `coprime_shift_discrepancy`, `five_seven_cert_check`, `five_seven_mass`, `five_seven_progression`, `five_seven_progression_audit`, `five_seven_qmodel_labels`, `five_seven_si_check`, `five_seven_si_exponent_scan`, `fourier_threshold_check`, `level_one_constant_calibration_check`, `low_discrepancy_all_shift`, `occupation_per_orbit`, `packing_bound`, `pinning_scope_check`, `prefix_residue_clustering_check`, `prime_cylinders`, `repair_chain_identity_check`, `repair_merge_clock_census`, `variable_depth_identity_census`, `wide_mesh_check`, `window_coupling`, `modified_repair`, `negative_cycle_audit`, `ladder_nesting_barrier`, `periodic_shadow_audit`, `sibling_descent_audit`, `scale_decision`, `timed_mesh_check`, `resonant_crossing`, `resonant_exclusion`, `repetition_barrier`, `seam_precision`, `single_class`, `tripling_descent`, `wave_lcm`, `shallow_exponent_check`, `shallow_exponent_check_refined`, `nonstop_word_entropy`, `unit_shift_local_minima`, `local_rank`, `minimal_witness_rank`

### D. 도구·게이트 (4개, Lean 정리 대상 아님)

`commit_attribution`, `direction_router`, `research_gate`, `test_direction_router`

## 4. 다음 Lean 우선순위 (이번에 하지 않은 것)

1. `ZMod 2^k`에서의 패리티 워드 전단사 `Fin (2^k) ≃ {0,1}^k` 완성(`word_injective` + `word_lt`로 카디널리티 논증). 현재는 단사 + `n < 2^k` 정의역만 명시.
2. `Option A`: `Terras` (C') remainder bound `ρ_k ≤ λ_k S_k/3`(Python docstring 유도) — `affine_repr`의 `B_k`와 `λ_k = 3^{S_k}/2^k`가 곧바로 있어 Lean로 옮기기 가장 가깝다.
3. `CollatzAttractor` 논문식 20개를 `Mathlib` 실수 `π`로 재형식화(복소 `sin/cos` 전개) — 현재 `AttractorAudit.lean`은 유리부만 다룬다.
4. E107(`repair_chain_identity_check.py`)의 항등성 — 유한 census와 Leen 정리 가정 분리 필요.
