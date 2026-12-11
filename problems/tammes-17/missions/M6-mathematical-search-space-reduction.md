# Mission tammes-17-M6: mathematical search-space reduction for optimal-value determination

Problem: [tammes-17](../README.md)
Written: 2026-12-11 by Gemini 4 Neon (under explicit requester permission for research drafting only)
Status: DRAFT. Awaiting independent Audit Agent review before any Lean proof implementation or pilot execution.

## Goal

Strengthen the formally proved necessary conditions on `AdmissibleL17` (`TammesContactGraphs/GlobalOpt/Completeness.lean`, proved in M5 on `main` `d2d3248ecf43c500ca5091a9d93de4c69a7899b3`) **before** redesigning or launching M2's large-scale `N = 17` contact-graph enumeration, strictly targeting **optimal-value determination**:
```lean
tammes17 = Real.arccos Danzer17.uD
```
(equivalently, via `ultimate_goal_iff_tammes17_eq` in `GlobalOpt/Attainment.lean`, `∀ X : Fin 17 → Danzer17.E3, (∀ i, ‖X i‖ = 1) → ∃ i j, i ≠ j ∧ Danzer17.uD ≤ ⟪X i, X j⟫`).

Specifically, M6 aims to:
1. Prove **low-cost, high-impact local combinatorial prohibitions** (Track A1–A4) jointly on the same canonical minimal-edge optimal witness `p` and active contact map `M` from M5, without weakening `AdmissibleL17`,
2. Prove the **exact interval split at `2π / 7`** (Track B1), cleanly separating the `m ≤ 6` upper regime `[2π / 7, arccos(3/5))` from the narrow `0.3382°` lower regime `[arccos uD, 2π / 7)`, and tighten **rattler capacity** for 6-gons (Track B3),
3. Prove **aggregate Euler/degree/face and rhombus-area inequalities** (Track C), and run a **bounded small pilot** (`n = 9..14`, `≤ 1` CPU-hour) to measure actual pruning ratios before revising M2's search architecture and compute budget,
4. Decide at a structured gate (`M6d`) whether to pursue narrow-band 7-gon elimination (Track B2) and/or `LeanGeodesy` `BVCert8` upper-bound tightening (Track D1), while explicitly rejecting a new `d = 13` SDP verifier (`BVCert13`),
5. Preserve **M5 Fallbacks 1–3** for any condition not formally proved in Lean 4, and verify every new pruning rule against the **Danzer `N = 17` positive control** (`X_D`).

## Repository

- **Implementation repository**: [`yuiseki/TammesContactGraphs`](https://github.com/yuiseki/TammesContactGraphs) (new modules under `TammesContactGraphs/GlobalOpt/`, e.g., `Pruning.lean`, `RattlerCapacity.lean`, `IntervalSplit.lean`, extending `Completeness.lean` without modifying frozen M3/M4 files or breaking existing M5 theorem signatures).
- **Read-only dependencies**: `LeanGeodesy` (`65757cd`, optional `BVCert8` in `M6d` only). Do NOT modify read-only reference repositories.

## Background to read first

- [../README.md](../README.md), [../status.md](../status.md), [M5](M5-global-necessary-conditions.md), [M2](M2-contact-graphs-17.md).
- [../../../surveys/2026-12-11-tammes-17-mathematical-pruning-strategy.md](../../../surveys/2026-12-11-tammes-17-mathematical-pruning-strategy.md) (Tracks A–E, 10-column evaluation matrix, Danzer `N = 17` positive control, and rejected strategies).
- [../../../surveys/2026-12-07-tammes-17-assets-and-strategy.md](../../../surveys/2026-12-07-tammes-17-assets-and-strategy.md) (refuted triangle-area bound counterexample).

## Sub-Phases (`M6a`–`M6d`) and Exact Theorem Candidates

All new pruning conditions must hold **jointly** on the single canonical minimal-edge optimal witness `p` and active contact map `M` from `exists_activeMap` (`GlobalOpt/SphericalFaces.lean:2731`) and `admissibleL17_of_minEdgeOptimal17` (`GlobalOpt/Completeness.lean`), and must be satisfied by Danzer's `N = 17` configuration `X_D` (positive control).

### Sub-Phase `M6a`: Active-Map Vertex Angle Sum and Local Prohibitions (P0 — Mandatory Core)

1. **A1 (`admissible_deg3_at_most_one_triangle`)**:
   - *Reused asset*: `unshiftable_deg3_neighbor_at_most_one_edge` (`GlobalOpt/Normalization.lean:516`).
   - *Target*: Wire directly into `AdmissibleL17Pruned` so that every degree-3 active vertex `v` has at most one contact edge among its 3 neighbors (equivalently, at most one incident 3-face).
2. **A2 (`activeMap_vertex_angle_sum_eq_two_pi`)**:
   - *Reused asset*: `RotPolarOrdered` (`GlobalOpt/SphericalFaces.lean:1417`), `initial_rotPolarOrdered` (`L1518`), `deleteEdge_rotPolarOrdered` (`L1744`), `inner_sphericalCross_frame_sin` (`L1443`), and `exists_activeMap_aux` (`L2697`), which already maintains `RotPolarOrdered` inductively.
   - *Target*: Expose `RotPolarOrdered (activeCorePts p) M` from `exists_activeMap` (preserving backward compatibility via a companion theorem or extended record) and prove that at every active vertex `v`, the sum of the `M.vertexDeg v` incident face corner angles equals `2 * Real.pi`.
3. **A3 (`spherical_rhombus_gram_eq`, `rhombus_corner_angle_le_two_alpha`, `no_adjacent_deg5_in_rhombus`)**:
   - *Reused asset*: `cos_sphericalInteriorAngle_eq` (`ContactGeom.lean:417`), `contact_corner_angle_ge_alphaD` (`ContactGeom.lean:457`), `uOpt17_bounds` (`Attainment.lean:212`), and A2.
   - *Targets*:
     - Exact 4×4 Gram determinant factorization for a unit-sphere rhombus of side cosine `u` and diagonals `x, y`: `(1 - x) * (1 - y) * ((1 + x) * (1 + y) - 4 * u ^ 2) = 0`, yielding `(1 + x) * (1 + y) = 4 * u ^ 2`.
     - Universal rhombus corner upper bound `θ ≤ 2 * arccos (u / (1 + u))` (from `x ≤ u`).
     - Degree-5 corner upper bound `θ ≤ 2 * Real.pi - 4 * arccos (u / (1 + u))` (strictly `< 96°`, `cos θ > -1 / 9` on `u ∈ (3/5, 629/1000]`).
     - Prohibition: no 4-face of `M` has two adjacent vertices of degree 5.
4. **A4 (`no_five_triangles_at_deg5`, `no_four_triangles_at_deg4`, `no_three_tri_one_rhom_at_deg4`, `no_one_tri_two_rhom_at_deg3`)**:
   - *Reused asset*: A2, A3 (`θ_rhom ≤ 2α(u)`), and `5 * arccos (3 / 8) < 2 * Real.pi`.
   - *Target*: Prove that no active vertex of `M` has incident face-size multiset `(5; 3,3,3,3,3)`, `(4; 3,3,3,3)`, `(4; 3,3,3,4)`, or `(3; 3,4,4)` (and, combining with A1, every degree-3 vertex has either `(3; 4,4,4)` or at least one incident face of size `≥ 5`).

### Sub-Phase `M6b`: Interval Split at `2π / 7` and Rattler Capacity (P1)

1. **B1 (`tammes17_interval_split_two_pi_div_seven`)**:
   - *Reused asset*: `face_perimeter_lt_two_pi` (`GlobalOpt/RattlerFaces.lean`).
   - *Target*: Prove the clean dichotomy:
     - **Upper regime (`2 * Real.pi / 7 ≤ tammes17`)**: every face of `M` has `faceLen M d ≤ 6` (unconditional `m ≤ 6` on `[2π/7, arccos(3/5))`).
     - **Narrow lower regime (`tammes17 < 2 * Real.pi / 7`)**: `Real.cos (2 * Real.pi / 7) < uOpt17 ∧ uOpt17 ≤ Danzer17.uD` (`0.3382°` band; M5 Fallback 1 `m ≤ 7` preserved here unless B2 succeeds).
2. **B3 (`convex_hexagon_at_most_one_rattler`)**:
   - *Reused asset*: `convex_quad_no_rattler` (`ContactGeom.lean:901`), `convex_pentagon_no_rattler` (`ContactGeom.lean:1090`), `rattler_mem_unique_six_or_seven_face` (`RattlerFaces.lean`).
   - *Target*: Prove that every strictly convex spherical 6-gon face of side `≥ tammes17` contains at most 1 rattler in its open interior (and derive the corresponding active-vertex lower bound in terms of `f_6, f_7`). If blocked within budget, preserve M5 Fallback 2 cleanly without delaying `M6a`/`M6c`.

### Sub-Phase `M6c`: Aggregate Inequalities and Bounded Pruning Measurement Pilot (P1)

1. **C1 (`activeMap_euler_degree_face_identities`, `rhombus_area_ge_two_tri_area`, `activeMap_tri_rhom_area_bound`)**:
   - *Target*: Prove the exact integer Euler/degree/face linear identities (`2F = 4 + 2n - n_3 + n_5`, `2f_6 + 3f_7 + f_5 - f_3 = n - 8 + n_3 - n_5`) and the spherical rhombus area lower bound `Area(◇) ≥ 2 * A_3(uOpt17)` (giving `f_3 + 2 * f_4 ≤ 32`).
2. **Bounded measurement pilot (`≤ 1` CPU-hour, small `n = 9..14` only)**:
   - Implement an independent filter (`scripts/independent_class_filter_m6.c`) checking ONLY the Lean-proved `M6a`–`M6c` conditions on `plantri` streams for small `n = 9..14` (both `m ≤ 6` and `m ≤ 7` regimes).
   - Verify Danzer `N = 17` (`X_D`) passes the filter with zero false rejections.
   - Record **measured** surviving counts and pruning ratios per stratum (never extrapolating `m ≤ 6` budgets onto `m ≤ 7`).

### Sub-Phase `M6d`: Decision Gate (B2 / D1 / M2 Interface) (P2 — Conditional)

Based strictly on the measured `M6c` pilot counts:
1. **Track B2 (Optional)**: If `m = 7` strata in the `0.3382°` band `[arccos uD, 2π/7)` dominate projected M2 cost, evaluate/formalize narrow-band 7-gon elimination via perimeter-deficit (`2π - 7d < 2.368°`) and hemisphere/cap-area packing (strictly forbidding the refuted arbitrary-triangle area bound and unproved `5.066 sr` estimate).
2. **Track D1 (Optional)**: If interval B&B in the upper `m ≤ 6` regime `[2π/7, arccos(3/5))` is the bottleneck, reuse existing `LeanGeodesy` `BVCert8` (`d_3 = 8, d_2 = 16`) unmodified to tighten `d_hi` from `53.13°` to `~51.7°`. Do **NOT** implement a `d = 13` SDP verifier (`BVCert13`) in M6.
3. **Track E (M2 Redesign Input)**: Deliver a concrete specification for revising `M2-contact-graphs-17.md` (separating filter soundness from enumerator completeness, forbidding unsound partial-graph pruning, and scoping M2 strictly to `tammes17 = Real.arccos Danzer17.uD`).

## Mathematical success conditions

ALL of the following kernel-verified in Lean 4 (`v4.35.0`) on `[propext, Classical.choice, Quot.sound]` (`0` `sorry`, `0` `native_decide`, `0` hygiene violations):
1. **SC1 (`M6a` core)**: `AdmissibleL17Pruned` extends `AdmissibleL17` on the **same single witness `p` and active map `M`**, incorporating A1 (`≤ 1` triangle at deg-3), A2 (`vertex_angle_sum = 2π`), A3 (`no_adjacent_deg5_in_rhombus`, `θ_rhom ≤ 2α`), and A4 (forbidding `(5; 3^5)`, `(4; 3^4)`, `(4; 3^3 4)`, `(3; 3,4,4)`).
2. **SC2 (`M6b` interval split)**: `tammes17_interval_split_two_pi_div_seven` proves `m ≤ 6` on `[2π/7, arccos(3/5))` and traps any `m = 7` witness inside `[arccos uD, 2π/7)`.
3. **SC3 (`M6c` aggregate bounds + positive control + pilot)**: C1 identities proved in Lean, Danzer `N = 17` verified as a positive control (passes all proved conditions), and bounded small-`n` (`n ≤ 14`) pruning counts measured cleanly with zero unproved filter rules.
4. **SC4 (Fallback discipline)**: Any unproved optional target (`B3` 6-gon rattler cap, `B2` narrow-band 7-gon elimination, `D1` `BVCert8`) cleanly preserves M5 Fallbacks 1–3 with zero unproved candidate deletion.

## Verification

- `lake build TammesContactGraphs` (`LEAN_NUM_THREADS=2`), `#print axioms` audit (extending `scripts/AxiomsM5.lean` or adding `scripts/AxiomsM6.lean`), and `scripts/check_lean_hygiene.py` (`0` violations).
- Positive-control test confirming Danzer's `N = 17` contact graph satisfies every new Lean-proved condition and passes `independent_class_filter_m6.c`.
- Independent GitHub Actions CI run on the implementation PR.

## Stop conditions & Resource Budgets

- **Lean formalization (`M6a`–`M6c`)**: Bounded build cycles (e.g., `≤ 40` cycles for `M6a`, `≤ 40` for `M6b/c`), `LEAN_NUM_THREADS=2`, no unbounded `maxHeartbeats` escalation.
- **Measurement pilot (`M6c`)**: Strictly `n ≤ 14`, `≤ 1` CPU-hour inside the locked shared cgroup / measured environment; **0** large-scale `n = 15..17` enumeration.
- **Stop and report** immediately if: (a) any candidate prohibition fails the Danzer `N = 17` positive control, (b) `B3` or `B2` hits a geometric blocker (invoke M5 Fallbacks 1–2 and continue with proved conditions), or (c) `M6a`–`M6c` are complete and ready for `M6d` gate review.

## Constraints

- **Status: DRAFT**: Do **NOT** start M6 Lean implementation or pilot execution until an independent Audit Agent reviews and approves this mission and transitions it to `Status: READY`.
- **Prohibited in M6**: Do not modify M2, M3, M4, or M5 mission texts or approved hashes; do not reuse the refuted triangle-area bound (`Area(Δ) ≥ A_3(t_D)`) or treat numerical `5.066 sr` as proved; do not implement a `d = 13` SDP verifier; do not run full `N = 17` enumeration; do not delete any search candidate via unproved conditions.
