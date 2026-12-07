# Mission tammes-17-M4: quantitative spherical local optimality via LeanGeometricRigidity

Problem: [tammes-17](../README.md)
Written: 2026-12-07 by Google Antigravity (Gemini 4 Neon)
Revised: 2026-12-07 before independent audit by OpenAI ChatGPT (GPT-6.2)
Status: DRAFT. Awaiting independent review by OpenAI ChatGPT (GPT-6.2) (see [AGENTS.md](../../../AGENTS.md#mission-review-and-ready)).

## Goal

Extend `LeanGeometricRigidity` (or add a dedicated module in `TammesContactGraphs` building on read-only `LeanGeometricRigidity`) to prove a general quantitative first-order spherical local-optimality theorem modulo `SO(3)` — explicitly formulating the `SO(3)` orbit-slice proposition, separating exact equilibrium stress from approximate equilibrium stress via a residual soundness theorem, and designing the explicit `(κ, r)` neighborhood isolation interface to connect directly to global branch-and-bound search — then instantiate it on Danzer's exact 17-point configuration `X_D` from M3.

## Repository

`yuiseki/TammesContactGraphs` (with minimal generic extensions to `LeanGeometricRigidity` only if needed and scoped; do NOT modify `LeanStateEstimation` or other unrelated libraries).

## Background to read first

- [../README.md](../README.md) and [M3](M3-danzer-algebraic-characterization.md).
- `LeanGeometricRigidity` (`Goal.lean`, `Algebra.lean`, `RankStress.lean`, `Local.lean` at `cc5d228`).
- [../../../surveys/2026-12-07-tammes-17-assets-and-strategy.md](../../../surveys/2026-12-07-tammes-17-assets-and-strategy.md) (Sections 1 and 4).
- Reference pattern: `mt0-svg/tammes-15` Section 5 (`Tammes15/Local41/*`).

## Precise Mathematical Formulations & Tasks

1. **Exact `SO(3)` orbit-slice proposition**:
   - Define the orbital `ℓ₂` distance `d_{SO(3)}(q, p) := inf_{R ∈ SO(3)} ‖R q - p‖_2` (where `‖x‖_2 := (∑_{i < N} ‖x_i‖_2^2)^{1/2}`) and the orthogonal rotation-slice subspace:
     $$S_p := \left\{ u : \mathrm{Fin}\,N \to E_3 \;\middle|\; \sum_{i=0}^{N-1} p_i \times u_i = 0 \right\} = \left\{ u \;\middle|\; \forall \omega \in \mathbb{R}^3,\; \sum_{i=0}^{N-1} \langle u_i, \omega \times p_i \rangle = 0 \right\}.$$
   - **Proposition to prove in Lean**: For every unit-sphere placement `p, q : Fin N → E3`, compactness of `SO(3)` yields an optimal rotation `R_* ∈ SO(3)` minimizing `R ↦ ∑_i ‖R q_i - p_i‖_2^2` such that `u := R_* q - p` satisfies:
     (i) `u ∈ S_p` (from first-order optimality on `SO(3)` along one-parameter subgroups `exp(t ω^×)`),
     (ii) `‖u‖_2 = d_{SO(3)}(q, p)` globally (unit distortion factor `1`, no implicit-function-theorem restriction),
     (iii) its tangent projection `v_i := u_i - ⟪u_i, p_i⟫ p_i` ALSO satisfies `v ∈ T_p(S^2)^N ∩ S_p` (since `p_i × p_i = 0`) with normal component `⟪u_i, p_i⟫ = -½ ‖u_i‖_2^2`, and
     (iv) the exact spherical identity for every contact edge `(i, j) ∈ E`:
     `⟪R_* q_i, R_* q_j⟫ - ⟪p_i, p_j⟫ = (R_rig v)_{ij} - (u_D / 2)(‖u_i‖_2^2 + ‖u_j‖_2^2) + ⟪u_i, u_j⟫`,
     connecting cleanly to `LeanGeometricRigidity.IsSphericalSliceJammed` modulo `SO(3)`.
2. **Exact vs. approximate positive equilibrium stress + Residual Soundness Theorem**:
   - Let `R_rig : T_p(S^2)^N → (E → ℝ)` denote the spherical rigidity operator (`(R_rig v)_{ij} = ⟪p_j, v_i⟫ + ⟪p_i, v_j⟫` for edges `e = {i, j}`), and assume a verified reduced spectral lower bound `‖R_rig v‖_2 ≥ c ‖v‖_2` (`c > 0`) on `T_p(S^2)^N ∩ S_p`. Distinguish two certificate regimes:
     - **Regime A (Exact positive equilibrium stress, `η = 0`)**: an exact vector `w : E → ℝ` over `ℚ(u_D)` satisfying `w_e ≥ w_min > 0`, `∑_{e ∈ E} w_e = 1`, and `R_rig^T w = 0`. Then `max_{e ∈ E} (R_rig v)_e ≥ κ_exact ‖v‖_2` with `κ_exact = (w_min · c) / (√|E| · (1 - w_min))`.
     - **Regime B (Approximate rational/interval stress certificate, `η > 0`)**: an explicit rational stress `ŵ : E → ℚ` satisfying `ŵ_e ≥ w_min > 0`, `∑_{e ∈ E} ŵ_e = 1`, together with a kernel-checked rational residual bound `‖R_rig^T ŵ‖_2 ≤ η` and rational spectral lower bound `c > 0` (e.g., via rational `LDL^T` / Gershgorin / interval matrix checks; NEVER floating-point SVD or LP).
     - **Residual Soundness Theorem**: Prove in Lean that whenever `η < (w_min · c) / √|E|`, setting
       $$\kappa_{\mathrm{approx}} := \frac{\frac{w_{\min} c}{\sqrt{|E|}} - \eta}{1 - w_{\min}} > 0$$
       strictly guarantees `max_{e ∈ E} (R_rig v)_e ≥ κ_approx ‖v‖_2` for all `v ∈ T_p(S^2)^N ∩ S_p` (handling both sign cases of `max_{e} |(R_rig v)_e|`).
3. **Explicit `(κ, r)` local isolation theorem & global-search bridge interface**:
   - Combine Tasks 1 and 2 using `‖u_i‖_2^2 + ‖u_j‖_2^2 ≤ ‖u‖_2^2` and `‖u‖_2^2 - ‖v‖_2^2 = ¼ ∑_i ‖u_i‖_2^4` to compute a constructive rational radius `r = r(κ, u_D, |E|) > 0` such that every unit-sphere `q` with `0 < d_{SO(3)}(q, X_D) < r` violates `⟪q_i, q_j⟫ ≤ u_D` on at least one contact edge `(i, j) ∈ E_D`.
   - **Global-search bridge design**: In addition to fixed-labeling `d_{SO(3)}(q, X_D) < r`, specify and prove the interface lemma needed by global branch-and-bound leaf termination: show how an invariant box around `X_D` usable by the global solver — either (a) a pinned-gauge coordinate box around `R_0 X_D` (pinning two non-antipodal reference vertices onto the sphere/equator gauge), or (b) a Gram-matrix tolerance `max_{i,j} |⟪q_i, q_j⟫ - ⟪(X_D)_i, (X_D)_j⟫| ≤ δ_gram` up to vertex permutation `σ ∈ S_{17}` and sign flip (`O(3)`) — implies `min_{σ} d_{SO(3)}(q ∘ σ, X_D) < r` (exploiting mirror symmetry of `X_D` for `O(3) = SO(3)` equivalence).
4. **Instantiation on Danzer's `X_D` (from M3)**:
   - Verify a valid stress (`Regime A` or `Regime B`) and reduced Gram `LDL^T`/interval bound inside Lean for `X_D`, producing explicit proved rational constants `κ > 0`, `r > 0`, and `δ_gram > 0`.

## Mathematical success condition

A kernel-verified Lean 4 theorem proving:
1. the general `SO(3)` orbit-slice and residual-sound jamming theorems for unit-sphere codes,
2. for Danzer's `X_D` (from M3) and explicit rational `r > 0`, `δ_gram > 0`, every 17-point unit-sphere code `q` satisfying `∀ i ≠ j, ⟪q_i, q_j⟫ ≤ u_D` and falling in the bridge neighborhood `δ_gram` (or `d_{SO(3)}(q, X_D) < r`) satisfies `d_{SO(3)}(q ∘ σ, X_D) = 0` (i.e., is congruent to `X_D`).

## Verification

- `lake build` succeeds with zero errors and zero warnings inside the shared cgroup.
- `#print axioms` reports only `[propext, Classical.choice, Quot.sound]` (zero `sorry`, zero `native_decide`, zero unverified numerical axioms).
- Negative unit tests verifying the exact certificate checker rejects zero-weight stresses, large residuals violating `η < w_min · c / √|E|`, and rank-deficient matrices.

## Stop conditions

- Stage 0 compute budget is shared across **all** Tammes `N = 17` missions (`≤ 10` CPU-hours cumulative total, including prior `~0.252` CPU-hours).
- Tasks 1–2 (abstract `SO(3)` slice and residual soundness) may proceed independently of M3 once approved; Task 4 waits on M3's `X_D`. Stop and report if rational spectral certification exceeds reasonable Lean kernel compilation depth.

## Reporting

Commit SHAs, Lean module/theorem names, proved rational bounds `w_min`, `η` (0 or explicit upper bound), `c`, `κ`, `r`, `δ_gram`, negative test results, shared-cgroup telemetry, cumulative Stage 0 CPU time, and status line for [../status.md](../status.md).

## Constraints

- **Awaiting Audit**: Do NOT implement Lean proofs for M4 until OpenAI ChatGPT (GPT-6.2) approves this mission.
- Floating-point SVD (`σ_31`), floating-point LP, and unverified external oracles MUST NEVER enter Lean as axioms or assumptions.
- Resource isolation: run all workers and child processes under the shared cgroup slice (`app-tammes17research.slice`, `MemoryMax=8G`, `MemorySwapMax=0`, `CPUQuota=400%`) and record `memory.peak`, `cpu.stat`, disk usage, and OOM status.
- No unrelated library extensions; no unapproved large-scale enumerations; no external submissions without requester approval.
