# Mission tammes-17-M3: exact algebraic characterization and Lean attainment of Danzer's 17-point configuration

Problem: [tammes-17](../README.md)
Written: 2026-12-07 by Google Antigravity (Gemini 4 Neon)
Revised: 2026-12-07 before independent audit by OpenAI ChatGPT (GPT-6.2)
Status: READY. Approved in [../reviews/M3-danzer-algebraic-characterization.md](../reviews/M3-danzer-algebraic-characterization.md) (see [AGENTS.md](../../../AGENTS.md#mission-review-and-ready)).

## Goal

Algebraically characterize Danzer's conjectured optimal 17-point configuration in Lean 4 on a single unified rational root interval `I_D`, construct all 17 exact coordinates via `C_{2v}` symmetry, verify unit norms and all 136 pairwise inner-product constraints in Lean 4, and prove exact attainment `T(17) ≥ arccos(u_D)` together with the minimal contact/non-contact separation required by Mission M4.

## Repository

`yuiseki/TammesContactGraphs` (Lean `v4.35.0`, Mathlib `56a00585...`), matching/reusing read-only statement definitions from `LeanGeodesy` and Leaps in Bounds' `Tammes.lean` where appropriate. Do NOT extend libraries unnecessary for `T(17)` resolution (such as `LeanStateEstimation`).

## Background to read first

- [../README.md](../README.md) and [../statement.md](../statement.md).
- [../../../surveys/2026-12-07-tammes-17-assets-and-strategy.md](../../../surveys/2026-12-07-tammes-17-assets-and-strategy.md) (Section 4, Danzer `N = 17` numerical evidence).
- Reference pattern: `mt0-svg/tammes-15` Section 3 (`Tammes15/Attained/*`, excluding unlicensed `EM8`).

## Scope Priority & Non-Blocking Items

- **Primary (Required to resolve `T(17)` and unblock M4)**:
  1. Existence and uniqueness of `u_D` in the single unified interval `I_D := [157 / 250, 629 / 1000]` (`[0.628, 0.629]`),
  2. Exact `C_{2v}` algebraic coordinates `X_D : Fin 17 → E3` over `ℚ(u_D)` with strictly positive radicands proved on `I_D`,
  3. Unit norms (`‖X_D i‖ = 1` for all `i : Fin 17`) and all `136` pairwise inner-product bounds (`⟪X_D i, X_D j⟫ ≤ u_D`), yielding `Achievable 17 (Real.arccos u_D)` and numeric lower bounds,
  4. The exact contact/non-contact split needed by M4: `⟪X_D i, X_D j⟫ = u_D` on the 34 contact edges `E_D`, and `⟪X_D i, X_D j⟫ ≤ u_D - δ_noncontact` for an explicit rational `δ_noncontact > 0` on the remaining 102 pairs.
- **Explicitly Out of Scope / Optional (Not required to determine `T(17)`)**:
  - Formal Lean proof that `P_17` is irreducible over `ℚ` (not needed once `u_D` is uniquely pinned in `I_D`),
  - Detailed combinatorial contact-graph classification (proving planar face enumeration into 8 triangles and 11 rhombi or full isomorphism-class invariants beyond unit norms + all 136 pairwise inner products).

## Tasks

1. **Unified rational root interval `I_D` for `P_17(u)`**:
   - Define `P_17(u) = 4u^10 - 92u^9 + 24u^8 + 128u^7 - 58u^6 - 78u^5 + 35u^4 + 32u^3 - 4u^2 - 6u - 1`.
   - Set the single unified proof interval `I_D := Set.Icc (157 / 250 : ℝ) (629 / 1000)` (`[0.628, 0.629]`).
   - Prove in Lean 4 that `P_17 (157/250) < 0 < P_17 (629/1000)` and `deriv P_17 u > 0` for all `u ∈ I_D` (hence `∃! u : ℝ, u ∈ I_D ∧ P_17 u = 0`).
   - Whenever tighter rational bounds `[u_lo, u_hi] ⊂ I_D` (e.g., `[628094/1000000, 628095/1000000]`) are convenient to verify radicand positivity or `δ_noncontact`, derive `u_D ∈ [u_lo, u_hi]` as an elementary corollary of monotonicity on `I_D` (never introducing a conflicting uniqueness interval).
2. **Exact `C_{2v}` coordinate construction over `ℚ(u_D)`**:
   - Align `C_{2v}` axes (`v_{10} = (0, 0, 1)` plus 2 mirrors `x = 0`, `y = 0`, 7 vertex orbits, 9 edge orbits) and express every coordinate over `ℚ(u_D)` and explicit square roots whose radicands are proved strictly positive across `I_D`.
3. **Unit norms and all 136 pairwise inner-product constraints (Primary Success Condition)**:
   - Prove `∀ i : Fin 17, ‖X_D i‖ = 1` directly from the algebraic relations (using `P_17 u_D = 0`).
   - Prove `∀ i j : Fin 17, i ≠ j → ⟪X_D i, X_D j⟫ ≤ u_D`.
   - Deduce `arccos(u_D)` lower-bound attainment and numeric consistency (`≥ 51.09032855°`).
4. **Contact/non-contact separation interface for M4**:
   - Prove `⟪X_D i, X_D j⟫ = u_D` for the 34 pairs in `E_D`, and `⟪X_D i, X_D j⟫ ≤ u_D - δ_noncontact` (explicit rational `δ_noncontact > 0`, empirically `≈ 0.064`) for the 102 pairs outside `E_D`.

## Mathematical success condition

A kernel-verified Lean 4 theorem establishing:
- `∃! u : ℝ, (157 / 250 : ℝ) ≤ u ∧ u ≤ (629 / 1000 : ℝ) ∧ P_17 u = 0`, and
- for that unique root `u_D ∈ I_D`, an explicit configuration `X_D : Fin 17 → E3` satisfying:
  - `∀ i : Fin 17, ‖X_D i‖ = 1`,
  - `∀ i j : Fin 17, i ≠ j → ⟪X_D i, X_D j⟫ ≤ u_D`,
  - exact contact equality on the 34 pairs `E_D` and strict margin `≤ u_D - δ_noncontact` (`δ_noncontact > 0`) on the 102 non-contact pairs.

## Verification

- `lake build` succeeds with zero errors and zero warnings inside the shared cgroup.
- `#print axioms` reports strictly `[propext, Classical.choice, Quot.sound]` (zero `sorry`, zero `native_decide`, zero custom axioms).
- Independent SymPy / PARI-GP algebraic script (recorded outside Lean's trust boundary) confirming polynomial elimination from the 15 `C_{2v}` equations to `P_17(u_D) = 0`.

## Stop conditions

- Stage 0 compute budget is shared across **all** Tammes `N = 17` missions (`≤ 10` CPU-hours cumulative total, including the `~0.252` CPU-hours already consumed in M1 Stage 0).
- Stop and report immediately if symbolic elimination reveals an inconsistency in `P_17` or any orbit equation, or if any non-contact pair violates `< u_D`.

## Reporting

Commit SHAs in `yuiseki/TammesContactGraphs`, `lake build` and `#print axioms` logs, exact rational `δ_noncontact`, shared-cgroup telemetry (`memory.peak`, `cpu.stat`, disk usage, OOM status), cumulative Stage 0 CPU consumption, and status line for [../status.md](../status.md).

## Constraints

- **Awaiting Audit**: Do NOT implement Lean proofs for M3 until OpenAI ChatGPT (GPT-6.2) approves this mission.
- Resource isolation: run all workers and child processes under the shared cgroup slice (`app-tammes17research.slice`, `MemoryMax=8G`, `MemorySwapMax=0`, `CPUQuota=400%`) and record `memory.peak`, `cpu.stat`, disk usage, and OOM status.
- No unverified external numerical axioms; no unrelated library extensions; no unapproved large-scale enumerations; no edits to existing approved missions; no external submissions without requester approval.
