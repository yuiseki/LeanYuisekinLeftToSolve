# Mission tammes-17-M3: exact algebraic characterization and Lean attainment of Danzer's 17-point configuration

Problem: [tammes-17](../README.md)
Written: 2026-12-07 by Google Antigravity (Gemini 4 Neon)
Status: DRAFT. Awaiting independent review by the Audit Agent (see [AGENTS.md](../../../AGENTS.md#mission-review-and-ready)).

## Goal

Algebraically characterize Danzer's conjectured optimal 17-point configuration in Lean 4, proving existence and uniqueness of the exact degree-10 cosine root `u_D`, constructing all 17 unit vectors via `C_{2v}` symmetry, certifying unit norms and all 136 pairwise inner products, proving exact minimum angular separation `arccos(u_D)`, and certifying the exact contact graph (34 contact edges and 102 strict non-contact pairs) without external numerical axioms.

## Repository

`yuiseki/TammesContactGraphs` (Lean 4 package, Lean `v4.35.0`, Mathlib `56a00585...`), reusing read-only definitions or matching statements against `LeanGeodesy` and Leaps in Bounds' `Tammes.lean` where appropriate.

## Background to read first

- [../README.md](../README.md) and [../statement.md](../statement.md).
- [../../../surveys/2026-12-07-tammes-17-assets-and-strategy.md](../../../surveys/2026-12-07-tammes-17-assets-and-strategy.md) (Section 4, Danzer `N = 17` numerical evidence).
- Reference implementation pattern: `mt0-svg/tammes-15` Section 3 (`Tammes15/Attained/*`, exact algebraic verification of `C1`/`C3`).

## Tasks

1. **Exact degree-10 minimal polynomial and unique root (`u_D`)**:
   - Define `P_17(u) = 4u^10 - 92u^9 + 24u^8 + 128u^7 - 58u^6 - 78u^5 + 35u^4 + 32u^3 - 4u^2 - 6u - 1`.
   - Prove in Lean 4 that `P_17` is strictly monotone on an explicit rational bracketing interval `[u_lo, u_hi] ⊂ (1/2, 7/10)` (hence has a unique root `u_D ∈ [u_lo, u_hi]`).
2. **Exact algebraic `C_{2v}` construction of all 17 points**:
   - Align coordinates to `C_{2v}` (1 pole `v_{10} = (0,0,1)`, 2 orbits of size 2 in the `x-z` plane, 2 orbits of size 2 in the `y-z` plane, 2 general orbits of size 4; 7 vertex orbits and 9 edge orbits total).
   - Derive and formally verify the exact algebraic relations over `ℚ(u_D)` expressing `z_1, z_2, z_3, z_4, z_5, z_6` and square roots (`x_1, x_2, y_3, y_4, x_5, y_5, x_6, y_6`) from `u_D` (proving every radicand is strictly positive on `[u_lo, u_hi]`), without trusting unverified floating-point constants.
3. **Unit norms and all 136 pairwise inner products**:
   - Prove `‖x_i‖ = 1` for every `i : Fin 17` directly from the algebraic defining equations.
   - Prove `⟪x_i, x_j⟫ ≤ u_D` for all `136` distinct pairs `{i, j}` (`i < j`).
4. **Exact minimum angular separation (`arccos(u_D)`)**:
   - Prove `T(17) ≥ arccos(u_D)` (matching `Achievable 17 (Real.arccos u_D)` and numeric lower bounds `51.09032855°` via Taylor/arccos bounds).
5. **Exact contact graph certification (34 contacts, 102 non-contacts)**:
   - Prove `⟪x_i, x_j⟫ = u_D` on all 34 contact edges.
   - Prove `⟪x_i, x_j⟫ ≤ u_D - δ_noncontact` for an explicit positive rational margin `δ_noncontact > 0` (empirically `≈ 0.064`) on all 102 non-contact pairs.
   - Certify the vertex degree sequence (`3^4, 4^9, 5^4`), zero rattlers, and the 19 faces (8 triangles, 11 rhombi).

## Mathematical success condition

A kernel-verified Lean 4 proof establishing:
- `∃! u : ℝ, 1 / 2 < u ∧ u < 7 / 10 ∧ P_17 u = 0`,
- for that unique root `u_D`, an explicit configuration `X_D : Fin 17 → E3` satisfying `∀ i, ‖X_D i‖ = 1`, `∀ i ≠ j, ⟪X_D i, X_D j⟫ ≤ u_D`, exact equality on the 34 Danzer contact pairs, and strict gap `< u_D` on the remaining 102 pairs.

## Verification

- `lake build` succeeds cleanly with zero errors and zero warnings.
- `#print axioms` reports strictly `[propext, Classical.choice, Quot.sound]` (zero `sorry`, zero `native_decide`, zero custom axioms).
- Independent symbolic verification (SymPy / PARI-GP script recorded outside Lean's trust boundary) confirming `P_17` and the 15 `C_{2v}` orbit equations are algebraically consistent with zero residual.

## Stop conditions

- Stage 0 pilot budget: at most 10 CPU-hours for symbolic elimination, rational bracketing, and Lean formalization.
- Stop and report immediately if symbolic elimination reveals an inconsistency in the candidate degree-10 polynomial `P_17` or any orbit equation, or if a non-contact pair violates `< u_D`.

## Reporting

Commit SHAs and repository path in `yuiseki/TammesContactGraphs`, `lake build` and `#print axioms` logs, exact rational interval enclosing `u_D` and `δ_noncontact`, and status line for [../status.md](../status.md).

## Constraints

- Separate facts from inferences; floating-point / 120-digit `mpmath` results motivate the algebraic expressions and NEVER enter Lean proofs as axioms or unverified constants.
- `systemd-run --user --scope -q -p MemoryMax=8G -p MemorySwapMax=0 -p CPUQuota=400% -- <cmd>` for heavy builds or symbolic runs.
- No submissions to external services unless the requester approves.
