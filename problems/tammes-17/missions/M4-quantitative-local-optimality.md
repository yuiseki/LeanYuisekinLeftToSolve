# Mission tammes-17-M4: quantitative spherical local optimality via LeanGeometricRigidity

Problem: [tammes-17](../README.md)
Written: 2026-12-07 by Google Antigravity (Gemini 4 Neon)
Revised: 2026-12-07 after REVISE verdict by OpenAI ChatGPT (GPT-6.2)
Status: READY. Approved in [../reviews/M4-quantitative-local-optimality.md](../reviews/M4-quantitative-local-optimality.md) (see [AGENTS.md](../../../AGENTS.md#mission-review-and-ready)).

## Goal

Extend `LeanGeometricRigidity` (or add a dedicated module in `TammesContactGraphs` building on read-only `LeanGeometricRigidity`) to prove a quantitative spherical first-order jamming and local-isolation theorem modulo `SO(3)` and `O(3)`/`S_{17}`, using the conservative explicit radius `r = min(1, κ / 2)` and a **mandatory** bridge theorem connecting Gram-matrix tolerances or global-search pinned coordinate boxes to `r`, then instantiate it on Danzer's exact configuration `X_D` from M3.

## Repository

`yuiseki/TammesContactGraphs` (with minimal generic extensions to `LeanGeometricRigidity` only if needed and scoped; do NOT modify `LeanStateEstimation` or other unrelated libraries).

## Background to read first

- [../README.md](../README.md) and [M3](M3-danzer-algebraic-characterization.md).
- `LeanGeometricRigidity` (`Goal.lean`, `Algebra.lean`, `RankStress.lean`, `Local.lean` at `cc5d228`).
- [../../../surveys/2026-12-07-tammes-17-assets-and-strategy.md](../../../surveys/2026-12-07-tammes-17-assets-and-strategy.md) (Sections 1 and 4) and `https://wkusner.github.io/atlas/tammes/best-n17/`.
- Reference pattern: `mt0-svg/tammes-15` Section 5 (`Tammes15/Local41/*`).

## Precise Mathematical Formulations & Tasks

1. **Exact `SO(3)` orbit-slice proposition & rigorous symmetry distinctions**:
   - Explicitly distinguish four configuration equivalence relations on `Fin N → E3`:
     1. **Fixed-label `SO(3)`**: `q ~_{SO(3)} p ↔ ∃ R ∈ SO(3), q = R p`, with distance `d_{SO(3)}(q, p) := inf_{R ∈ SO(3)} ‖R q - p‖_2`.
     2. **Fixed-label `O(3)`**: `q ~_{O(3)} p ↔ ∃ R ∈ O(3), q = R p`, with distance `d_{O(3)}(q, p) := inf_{R ∈ O(3)} ‖R q - p‖_2`. Note that reflections `M ∈ O(3) \ SO(3)` map `X_D` to `X_D ∘ τ` for a non-identity permutation `τ ∈ S_{17}`, so fixed-label `SO(3)` neighborhoods around `X_D` and around `M X_D` are distinct components in fixed-label space!
     3. **Permuted `SO(3) × S_N`**: `∃ R ∈ SO(3), σ ∈ Perm(Fin N), q = R (p ∘ σ)`.
     4. **Permuted `O(3) × S_N`**: `∃ R ∈ O(3), σ ∈ Perm(Fin N), q = R (p ∘ σ)`. Because `X_D` possesses `C_{2v}` mirror symmetry (`M_x X_D = X_D ∘ τ_x`), prove explicitly that for `p = X_D`, `(O(3) × S_{17})` congruence and `(SO(3) × S_{17})` congruence agree, whereas fixed-label `SO(3)` vs fixed-label `O(3)` remain distinct unless mirrored permutations are accounted for.
   - Define the orthogonal rotation-slice subspace `S_p := { u : Fin N → E3 | ∑_{i=0}^{N-1} p_i × u_i = 0 }`.
   - **Proposition to prove in Lean**: For unit-sphere placements `p, q : Fin N → E3`, compactness of `SO(3)` yields `R_* ∈ SO(3)` minimizing `R ↦ ∑_i ‖R q_i - p_i‖_2^2` such that `u := R_* q - p` satisfies:
     (i) `u ∈ S_p`, (ii) `‖u‖_2 = d_{SO(3)}(q, p)`,
     (iii) the tangent projection `v_i := u_i - ⟪u_i, p_i⟫ p_i` satisfies `v ∈ T_p(S^2)^N ∩ S_p` and `⟪u_i, p_i⟫ = -½ ‖u_i‖_2^2`, and
     (iv) for every contact edge `(i, j) ∈ E`, `⟪R_* q_i, R_* q_j⟫ - ⟪p_i, p_j⟫ = (R_rig v)_{ij} - (u_D / 2)(‖u_i‖_2^2 + ‖u_j‖_2^2) + ⟪u_i, u_j⟫` (using the conservative quadratic remainder lower bound `-(u_D / 2)(‖u_i‖_2^2 + ‖u_j‖_2^2) + ⟪u_i, u_j⟫ ≥ -((1 + u_D) / 2)(‖u_i‖_2^2 + ‖u_j‖_2^2) ≥ -((1 + u_D) / 2) ‖u‖_2^2` via Cauchy–Schwarz whenever `‖u‖_2 ≤ 1`).
2. **Exact vs. approximate positive equilibrium stress + Residual Soundness Theorem**:
   - **Explicit mandatory hypotheses**: Assume `(hE_nonempty : E.Nonempty)` (`|E| ≥ 1`), `(hw_min_range : 0 < w_min ∧ w_min < 1)`, normalized positive weights `∀ e ∈ E, w_min ≤ w e` and `∑_{e ∈ E} w e = 1` (which together with `0 < w_min < 1` forces `|E| ≥ 2` and `1 - w_min > 0`), and reduced spectral lower bound `∀ v ∈ T_p(S^2)^N ∩ S_p, ‖R_rig v‖_2 ≥ c ‖v‖_2` (`c > 0`).
   - **Regime A (Exact positive equilibrium stress, `η = 0`)**: `R_rig^T w = 0`, yielding `max_{e ∈ E} (R_rig v)_e ≥ κ_exact ‖v‖_2` with `κ_exact = (w_min · c) / (√|E| · (1 - w_min)) > 0`.
   - **Regime B (Approximate rational/interval stress certificate, `η > 0`)**: rational `ŵ : E → ℚ`, checked residual `‖R_rig^T ŵ‖_2 ≤ η`, checked spectral bound `c > 0` (via exact rational/interval `LDL^T` or Gershgorin checks; NEVER float SVD/LP).
   - **Residual Soundness Theorem**: Under `E.Nonempty`, `0 < w_min < 1`, `0 < c`, and `η < (w_min · c) / √|E|`, prove in Lean:
     $$\kappa_{\mathrm{approx}} := \frac{\frac{w_{\min} c}{\sqrt{|E|}} - \eta}{1 - w_{\min}} > 0 \quad\Longrightarrow\quad \forall v \in T_p(S^2)^N \cap S_p,\; \max_{e \in E} (R_{\mathrm{rig}} v)_e \ge \kappa_{\mathrm{approx}} \|v\|_2.$$
3. **Conservative explicit radius `r = min(1, κ / 2)` from tangent-projection norm lower bound**:
   - On `0 < ‖u‖_2 ≤ r` with `r ≤ 1`, prove `‖v‖_2^2 = ∑_i (‖u_i‖_2^2 - ¼ ‖u_i‖_2^4) ≥ (1 - r^2 / 4) ‖u‖_2^2 ≥ (3 / 4) ‖u‖_2^2`, hence **`‖v‖_2 ≥ (√3 / 2) ‖u‖_2`**.
   - Combine with the quadratic remainder estimate `⟪u_i, u_j⟫ - (u_D / 2)(‖u_i‖^2 + ‖u_j‖^2) ≥ -((1 + u_D) / 2) ‖u‖_2^2` (`u_D ∈ [0, 1]`): setting **`r := min 1 (κ / 2)`** gives on `0 < d_{SO(3)}(q, p) ≤ r`:
     $$\max_{e \in E} \bigl(\langle R_* q_i, R_* q_j\rangle - u_D\bigr) \ge \left(\frac{\sqrt{3}}{2}\kappa - \frac{1 + u_D}{2} r\right) \|u\|_2 \ge \left(\frac{\sqrt{3}}{2} - \frac{1 + u_D}{4}\right) \kappa \|u\|_2 > 0$$
     (since `√3 / 2 ≈ 0.866 > 1/2 ≥ (1 + u_D) / 4`), proving fixed-label `SO(3)` isolation on `d_{SO(3)}(q, p) ≤ min(1, κ / 2)` (and `O(3)` isolation modulo reflection+permutation).
4. **Mandatory Global-Search Bridge Theorem (`δ_gram` / Coordinate Box → `r`)**:
   - **Fixed-label local optimality alone does NOT complete M4.**
   - Formulate and prove in Lean an explicit bridge theorem taking a solver-facing certificate neighborhood — either (a) an empirical Gram-matrix tolerance `max_{i,j} |⟪q_i, q_j⟫ - ⟪(X_D)_{σ i}, (X_D)_{σ j}⟫| ≤ δ_gram` for some labeling `σ ∈ S_{17}`, OR (b) a concrete pinned-frame coordinate box `∀ i, q_i ∈ Box_i` used by branch-and-bound leaves — and proving that every `q` satisfying the box/Gram condition maps under some `R ∈ SO(3)` (after separating orientation by `det` and applying `τ_x` if `det = -1`) into `d_{SO(3)}(q', X_D) < min(1, κ / 2)`.
5. **Instantiation on Danzer's `X_D` (from M3)**:
   - Instantiate Tasks 1–4 on `X_D` to certify explicit rational constants `w_min`, `η` (0 or explicit rational bound), `c`, `κ`, `r = min(1, κ / 2)`, and `δ_gram` (or box radius).

## Mathematical success condition

ALL of the following kernel-verified in Lean 4:
1. Residual-sound jamming theorem with explicit `E.Nonempty` and `0 < w_min < 1` hypotheses,
2. Exact symmetry classification (`fixed-label SO(3)`, `fixed-label O(3)`, `S_{17}` permutation equivalence),
3. Conservative explicit isolation theorem with `r = min(1, κ / 2)` instantiated on `X_D`, AND
4. **Mandatory bridge theorem**: every 17-point spherical code `q` inside the explicit Gram-matrix or global-search coordinate box around `X_D` (without fixed vertex labels or fixed orientation) either violates `⟪q_i, q_j⟫ ≤ u_D` or is congruent to `X_D` modulo `O(3) × S_{17}` (equivalently `SO(3) × S_{17}`).

## Verification

- `lake build -j 2` passes with zero errors and zero warnings inside the locked shared cgroup.
- `#print axioms` reports only `[propext, Classical.choice, Quot.sound]` (zero `sorry`, zero `native_decide`).
- Negative unit tests verifying the stress/spectral certificate checker rejects empty edges, invalid `w_min ∉ (0, 1)`, large residuals `η ≥ w_min · c / √|E|`, and rank-deficient matrices.

## Stop conditions

- Stage 0 compute budget is shared across **all** Tammes `N = 17` missions (`≤ 10` CPU-hours cumulative total via `run_in_shared_cgroup.sh`).
- Tasks 1–3 may proceed in parallel with M3 only AFTER M4 is approved; Task 5 uses M3's verified `X_D`.

## Reporting

Commit SHAs, Lean module/theorem names, explicit rational constants (`w_min, η, c, κ, r, δ_gram`), negative test logs, shared-cgroup telemetry, cumulative Stage 0 CPU time, and status line for [../status.md](../status.md).

## Constraints

- **Awaiting Re-Audit**: Remains `Status: DRAFT`. Do NOT begin M4 Lean proof implementation until OpenAI ChatGPT (GPT-6.2) approves this revised mission.
- Resource isolation: run all workers and child processes via `scripts/run_in_shared_cgroup.sh` under locked `app-tammes17research.slice` (`MemoryMax=8G`, `MemorySwapMax=0`, `CPUQuota=400%`), enforcing the shared 10 CPU-hour automatic stop watchdog, recording `memory.peak`, `cpu.stat`, disk usage (NO `du`), and OOM status. Never use `|| true` to mask tool failures.
- No float SVD/LP axioms; no unrelated library extensions (`LeanStateEstimation`, etc.); no unapproved large-scale enumerations; no external submissions without requester approval.
