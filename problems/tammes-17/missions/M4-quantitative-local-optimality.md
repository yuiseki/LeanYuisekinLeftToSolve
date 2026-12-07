# Mission tammes-17-M4: quantitative spherical local optimality via LeanGeometricRigidity

Problem: [tammes-17](../README.md)
Written: 2026-12-07 by Google Antigravity (Gemini 4 Neon)
Status: DRAFT. Awaiting independent review by the Audit Agent (see [AGENTS.md](../../../AGENTS.md#mission-review-and-ready)).

## Goal

Extend the foundations in `LeanGeometricRigidity` to prove a general quantitative first-order spherical jamming and local-optimality theorem modulo `SO(3)` (with explicit jamming constant `κ > 0` and explicit Euclidean neighborhood radius `r > 0` derived solely from verifiable exact rational/interval certificates), and apply it to the exact algebraic Danzer 17-point configuration from Mission M3.

## Repository

`yuiseki/TammesContactGraphs` (importing `LeanGeometricRigidity` read-only, or proposing generic geometry extensions via an audited feature branch/PR on `LeanGeometricRigidity` plus Danzer application in `TammesContactGraphs`). Do NOT modify `LeanStateEstimation`.

## Background to read first

- [../README.md](../README.md) and [M3](M3-danzer-algebraic-characterization.md).
- `LeanGeometricRigidity` (`Goal.lean`, `Algebra.lean`, `RankStress.lean`, `Local.lean` at `cc5d228`).
- [../../../surveys/2026-12-07-tammes-17-assets-and-strategy.md](../../../surveys/2026-12-07-tammes-17-assets-and-strategy.md) (Sections 1 and 4).
- Reference pattern: `mt0-svg/tammes-15` Section 5 (`Tammes15/Local41/*`, quantitative local rigidity certificate).

## Tasks

1. **Spherical `SO(3)` orbit-slice theorem with explicit distortion bound**:
   - Given a reference unit-sphere placement `p : Fin N → E3` (spanning `ℝ³`) and an explicit pin/gauge subspace `S` (or orthogonal complement `so(3)^⊥` of infinitesimal rotations around `p`), prove that every configuration `q` within an explicit neighborhood of `p` admits an isometry `R ∈ SO(3)` such that `R q - p ∈ S` with an explicit bound on `‖R q - p‖` in terms of `‖q - p‖`.
   - Connect `IsSphericalSliceJammed` (which currently works only on linear slices `p + S`) to full modulo-`SO(3)` local isolation.
2. **Quantitative first-order jamming (`κ > 0`) from certified stress and spectral bounds**:
   - Prove that if a spherical contact graph `G` at `p` admits:
     (a) a strictly positive equilibrium stress `w : Edge → ℝ` (`∀ e, 0 < w_min ≤ w e`, `∑_e w e = 1`, `R^T w = 0`), and
     (b) a positive lower bound `c > 0` on the reduced Gram form `v^T R^T R v ≥ c^2 ‖v‖^2` for all tangent motions `v ∈ so(3)^⊥`,
     then every `v ∈ so(3)^⊥` satisfies `max_{e ∈ E} (R v)_e ≥ κ ‖v‖` for an explicit `κ = κ(w_min, c) > 0`.
3. **Explicit neighborhood radius (`r > 0`) from quadratic remainder control on `S^2`**:
   - Quantify the exact spherical quadratic error `⟪q_i, q_j⟫ - ⟪p_i, p_j⟫ = (R v)_{ij} + O(‖q - p‖^2)` using `‖q_i‖ = ‖p_i‖ = 1`.
   - Derive a constructive radius theorem: for every `q` with `(∀ i, ‖q_i‖ = 1)` and `dist_{SO(3)}(q, p) < r(κ, …)` (`q` not `SO(3)`-equivalent to `p`), some contact pair `(i, j) ∈ E` satisfies `⟪q_i, q_j⟫ > u_D` (hence `IsSphericalCode q u_D` fails unless `q` is rotated from `p`).
4. **Exact certificate design (NO numerical SVD/LP as proof) and application to Danzer `N = 17`**:
   - Construct an exact rational / interval matrix certificate proving `R^T w ≈ 0` / positive equilibrium stress (either exact over `ℚ(u_D)` or using an explicit perturbation-compensated rational stress + Gershgorin / rational Cholesky `LDL^T ≥ c^2 I` certificate on `(R_red)^T R_red`).
   - Reject numerical floating-point SVD singular values and LP solver outputs as evidence; all spectral and equilibrium inequalities must be checked inside Lean (via `decide` / `norm_num` / `Interval.Arith`).
   - Instantiate the theorem on Danzer's `N = 17` configuration `X_D` from M3 to certify an explicit `κ > 0`, an explicit `r > 0`, and congruence isolation modulo `SO(3)` inside `B_{SO(3)}(X_D, r)`.

## Mathematical success condition

A kernel-checked Lean 4 theorem showing that for the algebraic Danzer configuration `X_D` (`u_D` from M3) and an explicit rational constant `r > 0`, every 17-point unit-sphere configuration `X` within `SO(3)`-distance `r` of `X_D` (up to vertex permutation? Fix labeling or include explicit statement modulo `SO(3)` for fixed labeling matching global search trees) either satisfies `∃ i ≠ j, ⟪X_i, X_j⟫ > u_D` or is an `SO(3)`-rotation of `X_D`.

## Verification

- `lake build` passes cleanly with zero errors and zero warnings.
- `#print axioms` reports only `[propext, Classical.choice, Quot.sound]` (zero `sorry`, zero `native_decide`).
- Negative unit tests verifying that the exact stress / spectral certificate checker rejects malformed stresses, zero-weight stresses, and rank-deficient matrices.

## Stop conditions

- Stage 0 pilot budget: at most 10 CPU-hours (designing and verifying the generic `SO(3)` slice + stress/spectral lemmas and testing certificate sizes on `tetra` and Danzer `N = 17`).
- Depends on M3's exact coordinates for final instantiation (Tasks 1–3 can begin in parallel once approved; Task 4 waits on M3). Stop and report if rational Cholesky / interval bounds require excessive bit-widths or recursion depth in Lean.

## Reporting

Commit SHAs, theorem names, explicit rational lower bounds on `κ` and `r`, negative test outputs, and status line for [../status.md](../status.md).

## Constraints

- Floating-point SVD (`σ_31`), floating-point LP (`linprog`), and unverified external oracles MUST NEVER enter Lean as axioms or assumptions.
- `systemd-run --user --scope -q -p MemoryMax=8G -p MemorySwapMax=0 -p CPUQuota=400% -- <cmd>` for builds/checks.
- No submissions to external services unless the requester approves.
