# Mission tammes-17-M6: mathematical search-space reduction for optimal-value determination

Problem: [tammes-17](../README.md)
Written: 2026-12-11 by Gemini 4 Neon (revised 2026-12-11 following Supervisory Review `REVISE` on `d758c48`; under explicit requester permission for research drafting only)
Status: DRAFT. Awaiting independent Audit Agent review before any Lean proof implementation or pilot execution.

## Goal

Strengthen the formally proved necessary conditions on `AdmissibleL17` (`TammesContactGraphs/GlobalOpt/Completeness.lean`, proved in M5 on `main` `d2d3248ecf43c500ca5091a9d93de4c69a7899b3`) **before** redesigning or launching M2's large-scale `N = 17` contact-graph enumeration, strictly targeting **optimal-value determination**:
```lean
tammes17 = Real.arccos Danzer17.uD
```
(equivalently, via `ultimate_goal_iff_tammes17_eq` in `GlobalOpt/Attainment.lean`, `∀ X : Fin 17 → Danzer17.E3, (∀ i, ‖X i‖ = 1) → ∃ i j, i ≠ j ∧ Danzer17.uD ≤ ⟪X i, X j⟫`).

Specifically, M6 aims to:
1. Prove **mandatory local combinatorial prohibitions** (Track A1–A4), the **exact interval split at `2π / 7`** (Track B1), and **corrected `ℤ` Euler–degree–face identities** (Track C1a) jointly on the **same single canonical minimal-edge optimal witness `p` and the same single active contact map `M`** from M5, packaged into `AdmissibleL17Pruned` with explicit integrated completeness theorems and `AGENTS.md` B.1 mechanical statement matching,
2. Optionally evaluate and (if feasible within budget) prove **hexagon rattler capacity** (Track B3) and the **rhombus-area bound** (Track C1b), cleanly preserving **M5 Fallbacks 1–3** for any optional target not formally proved in Lean 4,
3. Run a **rigorous bounded measurement pilot** (`M6c`: `n = 9..14`, `≤ 1` CPU-hour) comparing baseline M5 vs. proved M6 filters on identical input streams with full stratification, ablation, and completed-vs-truncated reporting,
4. Stop at an explicit **human approval gate (`M6d`)** after pilot review (never auto-started) to decide on optional narrow-band 7-gon research (Track B2), optional `LeanGeodesy` `BVCert8` upper-bound tightening (Track D1), and M2 redesign, while explicitly rejecting a new `d = 13` SDP verifier (`BVCert13`).

## Repository & Governance Boundary

- **Governance repository (`yuiseki/LeanYuisekinLeftToSolve`)**: Strictly Markdown + Git research governance. Holds this mission specification and the frozen trusted statement specification [../statements/M6.md](../statements/M6.md) (extracted Lean block SHA-256: `1125a5c49f339cae14ec1315fc12f620ce396d5904df196a5490cff711e8a1be`). Contains **zero** `.lean` files, `lean-toolchain`, `lakefile`, Mathlib dependencies, or Lean-build CI.
- **Implementation repository (`yuiseki/TammesContactGraphs`)** (no changes made until M6 is approved `Status: READY`): [`yuiseki/TammesContactGraphs`](https://github.com/yuiseki/TammesContactGraphs) (baseline `main` `d2d3248ecf43c500ca5091a9d93de4c69a7899b3`, Lean `v4.35.0`). After `READY` approval, extracts `TammesContactGraphs/GlobalOpt/M6TrustedStatements.lean` verbatim from the approved commit of [../statements/M6.md](../statements/M6.md), adds new proof modules under `TammesContactGraphs/GlobalOpt/` (e.g., `Pruning.lean`, `IntervalSplit.lean`, `RattlerCapacity.lean`, `M6Completeness.lean`), adds `scripts/CheckM6StatementMatch.lean` and `scripts/AxiomsM6.lean`, and registers all new modules in `scripts/verify_lean_ci.sh` `BUILD_TARGETS`. Zero modifications to frozen M3/M4 files and zero breaking changes to existing public M5 theorem signatures.
- **Read-only dependencies**: `LeanGeodesy` (`65757cd`, optional `BVCert8` only after `M6d` human approval). Do NOT modify read-only reference repositories.

## Background to read first

- [../README.md](../README.md), [../status.md](../status.md), [../statements/M6.md](../statements/M6.md), [M5](M5-global-necessary-conditions.md), [M2](M2-contact-graphs-17.md).
- [../../../surveys/2026-12-11-tammes-17-mathematical-pruning-strategy.md](../../../surveys/2026-12-11-tammes-17-mathematical-pruning-strategy.md) (revised Tracks A–E, corrected `ℤ` Euler identities, simplified A3 proof, refined A1–A4 / B1–B3 / Danzer regression framing, and rejected strategies).
- [../../../surveys/2026-12-07-tammes-17-assets-and-strategy.md](../../../surveys/2026-12-07-tammes-17-assets-and-strategy.md) (refuted arbitrary-triangle area counterexample).

## Epistemic Status of Danzer's `N = 17` Regression Positive Control (`X_D`)

- **What is proved vs. unproved**: Exact algebraic realizability of `X_D` at `u_D` (M3) and quantitative local optimality around `X_D` (M4) are proved in Lean 4. **`IsOptimal17 X_D` and `IsMinEdgeOptimal17 X_D` are NOT proved.** M6 makes no claim that `X_D` is a global optimum or minimal-edge global optimum of `T(17)`.
- **Role in M6**: Checking `X_D` (`n = 17, E = 34, F = 19, n_3 = 4, n_4 = 9, n_5 = 4, f_3 = 8, f_4 = 11, f_5 = f_6 = f_7 = 0`) is strictly a **regression test** on local/combinatorial constraints and exact `ℤ` Euler identities—**never** a proof or substitute for pruning soundness.
- **Target quantification boundary**: All M6 pruning conditions are proved for the full certified interval `d ∈ [Real.arccos Danzer17.uD, Real.arccos (3 / 5))` (`u ∈ (3 / 5, Danzer17.uD]`), which includes the equality boundary `d = d_D`, so `X_D` must satisfy every M6 condition. Any future **strict-improvement** filter targeting `d > d_D` (`u < u_D`) could legitimately exclude `X_D` on the equality boundary; target quantification (`d ≥ d_D` vs. `d > d_D`) must always be stated explicitly.

## Sub-Phases (`M6a`–`M6d`) and Exact Theorem Candidates

All mandatory and proved optional conditions inside `AdmissibleL17Pruned` must hold **simultaneously on ONE common configuration `p : Fin 17 → UnitSphere` and ONE common active contact map `M`** (never via separate existential quantifiers `∃ M₁, ... ∧ ∃ M₂, ...`).

### Sub-Phase `M6a`: Active-Map Vertex Angle Sum & Local Prohibitions (Mandatory Core)

1. **A1 (`admissible_deg3_neighbor_at_most_one_edge` and `admissible_deg3_at_most_one_triangle`)**:
   - *Reused asset*: `unshiftable_deg3_neighbor_at_most_one_edge` (`GlobalOpt/Normalization.lean:516`).
   - *Exact distinction*:
     - (i) **Neighbor-edge bound**: Every active vertex `v` of degree 3 has at most 1 contact edge among its 3 contact neighbors.
     - (ii) **Incident-triangle bound**: Every active vertex `v` of degree 3 is incident to at most 1 triangle (3-face) in `M`.
   - Derive (ii) from (i) (two distinct incident 3-faces at a degree-3 vertex share a common neighbor adjacent to both remaining neighbors, producing 2 edges among the 3 neighbors). Do **not** claim an unnecessary reverse equivalence.

2. **A2 (`exists_activeMap_with_rotPolarOrdered` and `activeMap_vertex_angle_sum_eq_two_pi`)**:
   - *Reused asset*: `RotPolarOrdered` (`SphericalFaces.lean:1417`), `initial_rotPolarOrdered` (`L1518`), `deleteEdge_rotPolarOrdered` (`L1744`), `inner_sphericalCross_frame_sin` (`L1443`), and `exists_activeMap_aux` (`L2697`), which already maintains `RotPolarOrdered` inductively.
   - *Non-breaking common-witness requirement*: Do NOT alter existing public M5 theorem signatures (`exists_activeMap`, `admissibleL17_of_minEdgeOptimal17`, `tammes17_m5_integrated_completeness`). Provide a companion theorem (or common-witness predicate) guaranteeing that **ONE single active map `M`** simultaneously satisfies `RotPolarOrdered (activeCorePts p) M` and ALL M5 conditions (3-connectivity, `eulerChar = 2`, strictly convex faces with perimeter `< 2π` and `3 ≤ faceLen ≤ 7`, and unique rattler assignment to 6- or 7-gons).
   - *Target*: Prove that at every active vertex `v` of `M`, the sum of the `M.vertexDeg v` incident face corner angles (each in `(0, π)` by strict convexity) equals `2 * Real.pi`.

3. **A3 (`spherical_rhombus_gram_eq`, `rhombus_corner_angle_le_two_alpha`, `cos_two_pi_sub_four_alpha_gt_neg_one_ninth`, `no_adjacent_deg5_in_rhombus`)**:
   - *Exact hypotheses*: Four pairwise distinct vertices `a, b, c, e : UnitSphere` forming a strictly convex 4-face (rhombus) of side cosine `u ∈ (3 / 5, 629 / 1000]` (`⟪a, b⟫ = ⟪b, c⟫ = ⟪c, e⟫ = ⟪e, a⟫ = u`), with diagonals `x = ⟪a, c⟫ ≤ u < 1` and `y = ⟪b, e⟫ ≤ u < 1`, and interior angles `θ_a, θ_b ∈ (0, π)`.
   - *Targets (all proved as general algebraic/analytic theorems over `ℝ`, never from a finite rational grid)*:
     - General 4×4 Gram determinant identity: `(1 - x) * (1 - y) * ((1 + x) * (1 + y) - 4 * u ^ 2) = 0`, yielding `(1 + x) * (1 + y) = 4 * u ^ 2` (since `x, y < 1`).
     - Universal rhombus corner upper bound: `θ_a ≤ 2 * Real.arccos (u / (1 + u))` (from `x ≤ u` and `θ_a, 2α(u) ∈ (0, π)`).
     - Pure double-angle bound (zero Taylor series): with `c = u / (1 + u) ∈ (0, 2 / 5)` (since `u ≤ 629 / 1000 < 2 / 3`), `cos (2 * Real.pi - 4 * α(u)) = cos (4 * α(u)) = 2 * (2 * c ^ 2 - 1) ^ 2 - 1 > -47 / 625 > -1 / 9`. Together with A2 and `contact_corner_angle_ge_alphaD`, every corner `θ ∈ (0, π)` at a degree-5 vertex satisfies `cos θ ≥ -1 / 9`.
     - Pure algebraic contradiction for adjacent degree-5 vertices on a 4-face: `cos θ_a, cos θ_b ≥ -1 / 9` imply `x, y ≥ (10 * u ^ 2 - 1) / 9`; the exact identity
       `1 + (10 * u ^ 2 - 1) / 9 - 2 * u = 2 * (5 * u - 4) * (u - 1) / 9 > 0`
       (valid for all `3 / 5 < u ≤ 629 / 1000 < 4 / 5`) forces `1 + x > 2 * u > 0` and `1 + y > 2 * u > 0`, giving `(1 + x) * (1 + y) > 4 * u ^ 2`, contradicting `(1 + x) * (1 + y) = 4 * u ^ 2`. (No numerical `+0.1823` minimum proof is needed.)

4. **A4 (`no_tri_quad_only_vertex_of_weight_le_five` and local-pattern corollaries)**:
   - *Prioritized general lemma*: For any active vertex `v` of `M` whose `M.vertexDeg v` incident faces are all strictly convex 3-faces and 4-faces of side cosine `u ∈ (3 / 5, 629 / 1000]` with pairwise vertex inner products `≤ u`, if `(#incident 3-faces at v) + 2 * (#incident 4-faces at v) ≤ 5`, then `False` (since `cos (2 * Real.pi / 5) = (√5 - 1) / 4 < 3 / 8 < u / (1 + u)` gives `5 * α(u) < 2 * Real.pi`, contradicting A2).
   - *Corollaries*: No active vertex of `M` has incident face-size multiset `(5; 3,3,3,3,3)`, `(4; 3,3,3,3)`, `(4; 3,3,3,4)`, or `(3; 3,4,4)` (and, combined with A1, every degree-3 vertex has either `(3; 4,4,4)` or at least one incident face of size `≥ 5`).

### Sub-Phase `M6b`: Mandatory Interval Split at `2π / 7` & Optional Hexagon Rattler Capacity

1. **B1 (`tammes17_interval_split_two_pi_div_seven` — Mandatory)**:
   - *Reused asset*: `face_perimeter_lt_two_pi` (`GlobalOpt/RattlerFaces.lean`).
   - *Target*: Prove the exact dichotomy on the same common witness `p` and map `M`:
     - **Upper regime (`2 * Real.pi / 7 ≤ tammes17`)**: every face of `M` has `faceLen M d ≤ 6` (unconditional `m ≤ 6` on `[2π / 7, arccos(3 / 5))`).
     - **Narrow lower regime (`tammes17 < 2 * Real.pi / 7`)**: `Real.cos (2 * Real.pi / 7) < uOpt17 ∧ uOpt17 ≤ Danzer17.uD` (`0.3382°` band; M5 Fallback 1 `m ≤ 7` preserved here).
   - *Epistemic note*: Do **not** conflate the `~83.4%` angular-interval-width split with graph-count or compute reduction. Note also that no SDP upper bound can ever eliminate 7-gons (even an upper bound `< 2π / 7` would only eliminate the *upper* distance regime, leaving `[d_D, 2π / 7)` where `7d < 2π` permits 7-gons).

2. **B3 (`convex_hexagon_at_most_one_rattler` — Optional, Unproved)**:
   - *Full exact hypotheses*: Let `v : Fin 6 → UnitSphere` be 6 pairwise distinct unit-sphere vertices forming a `StrictlyConvexSphPoly`, with all 6 boundary edge lengths equal to the same contact distance `d` (`⟪v i, v (i + 1)⟫ = u = Real.cos d`), all pairwise distances among the 6 vertices `≥ d` (`⟪v i, v j⟫ ≤ u` for `i ≠ j`), and `d` in the proved Tammes 17 search interval (`Real.arccos Danzer17.uD ≤ d < Real.arccos (3 / 5)`). Suppose `r₁, r₂ : UnitSphere` both lie strictly inside the open 6-gon (`faceOpenSet`), satisfy `⟪r₁, v i⟫ ≤ u` and `⟪r₂, v i⟫ ≤ u` for all `i : Fin 6`, and satisfy `⟪r₁, r₂⟫ ≤ u` (pairwise distance `≥ d`).
   - *Candidate conclusion*: `False`.
   - *Execution discipline*: B3 is currently **unproved**. A bounded numerical counterexample search may be prioritized before committing heavy Lean proof effort. If B3 is false or unproved within budget, cleanly preserve **M5 Fallback 2** without blocking `M6a`–`M6c`.

### Sub-Phase `M6c`: Corrected `ℤ` Euler Identities, Optional Area Bound, and Bounded Measurement Pilot

1. **C1a (`activeMap_euler_degree_face_identities` — Mandatory Consistency Check / Invariant Audit, stated over `ℤ`)**:
   - *Role*: Explicitly a **consistency check / invariant audit**—**NOT** an independent combinatorial pruning filter over already-Euler-2 maps (every valid Euler-2 combinatorial map with vertex degrees in `[3, 5]` and face lengths in `[3, 7]` already satisfies these identities automatically; in `M6c`, C1a serves as a sanity/audit assertion on filter inputs and outputs and is expected to yield `0` additional eliminations on valid Euler-2 `plantri` streams).
   - *Base relations (in `ℤ`, never `Nat` truncated subtraction)*:
     - `n = n3 + n4 + n5`
     - `2 * E = 3 * n3 + 4 * n4 + 5 * n5`
     - `2 * E = 3 * f3 + 4 * f4 + 5 * f5 + 6 * f6 + 7 * f7`
     - `F = f3 + f4 + f5 + f6 + f7`
     - `n - E + F = 2`
   - *Derived exact `ℤ` identities*:
     - `2 * F = 4 + 2 * n - n3 + n5`
     - `2 * f6 + 3 * f7 + f5 - f3 = n3 - n5 - 8`
     - `3 * f3 + 2 * f4 + f5 - f7 = 12 + 2 * n4 + 4 * n5`
   - *Bug-correction record*: The earlier draft (`d758c48`) contained erroneous formulas (`2*f6 + 3*f7 + f5 - f3 = n - 8 + n3 - n5` and `3*f3 + 2*f4 + f5 - f7 = 12 - 2*n3 - n4 + n5`) that evaluated to `9 ≠ -8` and `-1 ≠ 46` on Danzer's configuration, falsely excluding it. All three corrected `ℤ` identities pass Danzer's configuration (`38`, `-8`, `46`) identically.

2. **C1b (`rhombus_area_ge_two_tri_area` & `activeMap_tri_rhom_area_bound` — Optional)**:
   - *Target*: Prove `Area(◇) ≥ 2 * A_3(uOpt17)` along `(1 + x) * (1 + y) = 4 * u ^ 2` for `x, y ≤ u`, yielding `f_3 + 2 * f_4 ≤ 32` (Danzer `N = 17` regression check: `30 ≤ 32`). If deferred or blocked within budget, omit from the mandatory core without blocking `M6c`.

3. **Bounded Measurement Pilot (`n = 9..14`, `≤ 1` CPU-hour — Mandatory)**:
   - *Selectable common baseline (`m = 6` / `m = 7`) & input parity*: Note that existing `scripts/independent_class_filter.c` hardcodes `flen > 6` (supporting `m ≤ 6` only). M6c must therefore provide a **selectable common baseline filter** supporting `--max-face 6` and `--max-face 7` (matching M5's `m ≤ 6` upper-regime and `m ≤ 7` full-fallback classes), and run both the selectable baseline filter and the new M6 filter (`independent_class_filter_m6.c`) on the **exact same `plantri` input stream** for every `(n, max_face)` stratum.
   - *Stratification vs. geometric rattler placeability*: Report results stratified by `(n, face_size_bound ∈ {m ≤ 6, m ≤ 7}, rattler_count k = 17 - n)` for `n ∈ {9, 10, 11, 12, 13, 14}`. Explicitly distinguish **combinatorial rattler-count stratification** (`k = 17 - n` active-core stratum, where Lean-proved M5/M6 combinatorial conditions only check `k = 0 ∨ f_6 + f_7 ≥ 1`—or `f_6 + f_7 ≥ k` only if optional B3 is proved and `m ≤ 6`) from **geometric placeability** of `k` mutually separated rattlers inside spherical `6`-/`7`-gons, which is **not** decided by combinatorial graph filtering.
   - *Ablation*: Report **individual** pass counts for each newly proved pruning condition (`A1`, `A3`, `A4`, plus optional `C1b`/`B3` if proved), separate **invariant-audit** confirmation for `C1a` (expected `0` additional eliminations on valid Euler-2 streams), AND **combined** pass counts.
   - *Completeness of strata & timing separation*: Explicitly label every stratum as either `COMPLETED` or `BUDGET_TRUNCATED`, and report **pass counts** separately from **generation CPU time** and **filter CPU time**.
   - *Strict analytical prohibitions*:
     - Do **NOT** treat post-filter reduction as generator-time pruning reduction.
     - Do **NOT** extrapolate `N = 17` compute budgets from the `n ≤ 14` pilot.
     - Explicitly separate **filter soundness** (proved in Lean) from **enumerator completeness** (unproved for `plantri`; addressed in M2).
   - *Proved-condition-to-filter mapping table*: The pilot report must include an explicit 1-to-1 mapping table linking each filter predicate in `independent_class_filter_m6.c` to its exact Lean theorem name in `TammesContactGraphs`, with **zero** unproved filter rules.
   - *Regression check*: Confirm Danzer's `N = 17` contact graph passes `independent_class_filter_m6.c` and every Lean-proved condition.

### Sub-Phase `M6d`: Explicit Human Approval Gate (Not Auto-Started)

After `M6a`–`M6c` complete and the bounded pilot report is delivered, **stop and present findings to the human requester**. `M6d` must **NOT** be auto-started without explicit human approval. Options at the gate:
1. **Track B2 (Conditional Research Hypothesis — Optional, NOT mandatory)**: Evaluate whether narrow-band 7-gon elimination on `[d_D, 2π / 7)` is worth pursuing. Any B2 proof attempt must explicitly address: (a) general strictly convex spherical polygons with perimeter near `2π` need NOT have area near `2π` (spherical lunes/digons), so equilateral side lengths, vertex separation `≥ d`, and additional geometric hypotheses are strictly required; (b) a 7-gon face can contain internal rattlers, so remaining `10` points must NOT be assumed to lie outside the 7-gon; (c) the refuted arbitrary-triangle area bound and numerical `5.066 sr` estimate remain strictly forbidden.
2. **Track D1 (Optional)**: Only if upper-regime `[2π / 7, arccos(3 / 5))` interval B&B is identified as a bottleneck, reuse existing `LeanGeodesy` `BVCert8` (`d_3 = 8, d_2 = 16`) unmodified. Do **NOT** implement a `d = 13` SDP verifier (`BVCert13`).
3. **Track E (M2 Redesign Input)**: Deliver a concrete specification for revising `M2-contact-graphs-17.md` targeting `tammes17 = Real.arccos Danzer17.uD`.

## Mathematical Success Conditions

ALL mandatory criteria (**SC1–SC4**) must be kernel-verified in Lean 4 (`v4.35.0`) on `[propext, Classical.choice, Quot.sound]` (`0` `sorry`, `0` `native_decide`, `0` hygiene violations):

1. **SC1 (Integrated Completeness on ONE Common Witness & Map)**:
   Define `AdmissibleL17Pruned : (Fin 17 → UnitSphere) → Prop` asserting that **ONE single active contact map `M`** simultaneously satisfies all M5 conditions of `AdmissibleL17` PLUS all mandatory M6 conditions (**A1** neighbor-edge bound & `≤ 1` incident 3-face at deg-3, **A2** `RotPolarOrdered` & vertex angle sum `= 2π`, **A3** rhombus Gram identity, `θ_rhom ≤ 2α`, & `no_adjacent_deg5_in_rhombus`, **A4** `no_tri_quad_only_vertex_of_weight_le_five` & its 4 pattern corollaries, **B1** `2π / 7` interval split, and **C1a** corrected `ℤ` Euler identities), and prove ALL THREE headline theorems:
   - `admissibleL17Pruned_of_minEdgeOptimal17 : ∀ p : Fin 17 → UnitSphere, IsMinEdgeOptimal17 p → AdmissibleL17Pruned p`
   - `admissibleL17Pruned_implies_admissibleL17 : ∀ p : Fin 17 → UnitSphere, AdmissibleL17Pruned p → AdmissibleL17 p`
   - `tammes17_m6_integrated_completeness : ∃ p : Fin 17 → UnitSphere, IsMinEdgeOptimal17 p ∧ AdmissibleL17Pruned p`
2. **SC2 (Mechanical Statement Matching under `AGENTS.md` B.1)**:
   Satisfy the B.1 mechanical statement-matching protocol specified below (locked trusted statements, recorded SHA-256 hash, CI type-equality check via `Iff.rfl` / exact definitional match, and passing negative-control mutation test).
3. **SC3 (Danzer Regression Test & Bounded `M6c` Measurement Pilot)**:
   Danzer `N = 17` (`X_D`) passes all Lean-proved M6 conditions (regression test only, not a proof of soundness) and `independent_class_filter_m6.c`; bounded `n = 9..14` (`≤ 1` CPU-hour) pilot completed with identical-stream baseline vs. M6 comparison, stratification, ablation, completed-vs-truncated status, and 1-to-1 theorem-to-filter mapping table.
4. **SC4 (Mandatory vs. Optional Separation & Fallback Discipline)**:
   Optional targets (**B3** 6-gon rattler capacity, **C1b** rhombus-area bound, **B2** narrow-band 7-gon hypothesis, **D1** `BVCert8`) are cleanly separated from the mandatory core; any unproved optional target cleanly preserves M5 Fallbacks 1–3 with zero unproved candidate deletion.

## Mechanical Statement Matching Design (`AGENTS.md` Section B.1)

*Frozen in Markdown inside [../statements/M6.md](../statements/M6.md) (automatically included in this mission's `scripts/check_ready.py` hash). Implementation files in `TammesContactGraphs` will be created only after M6 is approved (`Status: READY`).*

1. **Pre-Execution Lock & Extraction from Governance Repo**: The complete, zero-placeholder Lean 4 statement specification—including `M5CommonMapWitness`, all mandatory A1–A4 / B1 / C1a helper predicates, `AdmissibleL17Pruned`, all 12 mandatory track theorem types, and all 3 integrated completeness theorem types—is frozen in [../statements/M6.md](../statements/M6.md) with deterministic extraction SHA-256 `1125a5c49f339cae14ec1315fc12f620ce396d5904df196a5490cff711e8a1be`. Upon `Status: READY` approval, execution in `TammesContactGraphs` extracts `TammesContactGraphs/GlobalOpt/M6TrustedStatements.lean` verbatim from the approved `LeanYuisekinLeftToSolve` commit SHA using the extraction rule in [../statements/M6.md](../statements/M6.md).
2. **Mechanical CI Check (`TammesContactGraphs`)**: A dedicated check file (`scripts/CheckM6StatementMatch.lean`, executed inside `TammesContactGraphs` GitHub Actions CI) imports both `TammesContactGraphs.GlobalOpt.M6TrustedStatements` and the implementation module(s) and verifies exact definitional type equality via `Iff.rfl` for all 15 locked `Trusted_*` statements (plus direct term-type checking `example : Trusted_... := ...`), while CI checks that the SHA-256 of `TammesContactGraphs/GlobalOpt/M6TrustedStatements.lean` equals `1125a5c49f339cae14ec1315fc12f620ce396d5904df196a5490cff711e8a1be` verbatim.
3. **Predicate Definition Preservation**: Because `M5CommonMapWitness`, every A1–A4 / B1 / C1a helper predicate, and `AdmissibleL17Pruned` are defined inside the hash-locked `M6TrustedStatements.lean`, any weakening or mutation of an underlying predicate breaks the SHA-256 check.
4. **Mandatory Negative Control**: `TammesContactGraphs` CI / `unittest` includes an automated negative-control test that copies `scripts/CheckM6StatementMatch.lean` into a temporary file with a mutated hypothesis, predicate, or constant (e.g., weakening `AdmissibleL17Pruned` or altering a constant in `EulerDegreeFaceIdentitiesInt`) and asserts that `lake env lean` **fails** with a non-zero exit code.
5. **Anti-Tampering Rule**: Post-hoc copying of statements from `TammesContactGraphs` back into `LeanYuisekinLeftToSolve` is strictly prohibited; any change to [../statements/M6.md](../statements/M6.md) changes this mission's `check_ready.py` hash and constitutes a material change under `AGENTS.md` section C requiring independent re-audit.

## Verification

All Lean and CI verification runs execute in `yuiseki/TammesContactGraphs` via its existing CI entrypoint `.github/workflows/lean-verification.yml` and `bash scripts/verify_lean_ci.sh <subcommand>` (`LEAN_NUM_THREADS=2`):

- **Explicit `BUILD_TARGETS` in `scripts/verify_lean_ci.sh`**: Register all new M6 modules (`TammesContactGraphs.GlobalOpt.M6TrustedStatements`, `Pruning`, `IntervalSplit`, `M6Completeness`, and any proved optional modules) in `BUILD_TARGETS` alongside the existing 11 M3/M4/M5 targets, and run `bash scripts/verify_lean_ci.sh env-info`, `hygiene` (`scripts/check_lean_hygiene.py`, `0` violations), and `build` (clean `lake build "${BUILD_TARGETS[@]}"`).
- **Kernel Axiom Audit (`cmd_axioms` in `scripts/verify_lean_ci.sh`)**: Extend `verify_axiom_audit_scripts` and `cmd_axioms` to run `scripts/AxiomsM6.lean` alongside existing `scripts/Axioms.lean` (`>= 23` checks) and `scripts/AxiomsM5.lean` (`>= 125` checks), guarding every mandatory M6 theorem and integrated completeness theorem with `#guard_msgs` + `#print axioms` strictly within `[propext, Classical.choice, Quot.sound]`.
- **`AGENTS.md` B.1 Mechanical Statement Match**: Run `scripts/CheckM6StatementMatch.lean`, SHA-256 verification of `TammesContactGraphs/GlobalOpt/M6TrustedStatements.lean` against `1125a5c49f339cae14ec1315fc12f620ce396d5904df196a5490cff711e8a1be`, and the automated negative-control mutation test in GitHub Actions CI.
- **Danzer Regression & Pilot Verification**: Confirm Danzer `N = 17` (`X_D`) passes all Lean-proved conditions and `independent_class_filter_m6.c`, and run the bounded `M6c` `n = 9..14` pilot comparing the selectable `m = 6` / `m = 7` common baseline filter against `independent_class_filter_m6.c`.

## Stop Conditions & Compute Resource Budgets

All M6 Stage 0 compute budgets are framed in **cumulative CPU-hours** consistent with the shared **10.0 CPU-hour** Stage 0 cap (`36,000 s` total; latest recorded Linux snapshot `1.4146 CPU-hours`; separate macOS/CI telemetry logged distinctly):

- **Mandatory Execution-Start Prerequisite (Stage 0 CPU Ledger Check)**: Before starting ANY M6 Lean build or pilot execution after `Status: READY` approval, inspect the authoritative Stage 0 shared CPU ledger (`outputs/raw/stage0_cpu_ledger.json` on the Linux host) and **confirm `≥ 5.0` CPU-hours remaining** out of the `10.0` CPU-hour shared cap. If `< 5.0` CPU-hours remain (or the authoritative ledger cannot be verified), **do NOT start M6 execution**—stop and report to the human requester.
- **Lean formalization (`M6a`–`M6c`)**: Hard cumulative cap **`≤ 4.0` CPU-hours** across `M6a`–`M6c` (with `LEAN_NUM_THREADS=2` and no unbounded `maxHeartbeats` escalation). Avoid overly rigid per-checkpoint build-cycle caps so autonomous trial-and-error in Lean is not prematurely aborted; log soft progress checkpoints at `M6a`, `M6b`, and `M6c` completion.
- **Measurement pilot (`M6c`)**: Hard cap **`≤ 1.0` CPU-hour**, strictly `n = 9..14` only; **zero** `n = 15..17` enumeration.
- **Combined M6 Stage 0 cap**: **`≤ 5.0` CPU-hours** total (`4.0` Lean + `1.0` pilot), remaining strictly within the shared `10.0` CPU-hour Stage 0 cap.
- **Stop and report immediately** if:
  1. Any candidate pruning condition fails the Danzer `N = 17` regression check (unless explicitly scoped to strict `d > d_D`, which M6 does not use),
  2. Optional `B3` or `C1b` hits a mathematical counterexample or exceeds its budgeted exploration window (invoke M5 Fallback 2 / omit optional condition and proceed with the mandatory core),
  3. Cumulative M6 CPU approaches the `4.0` CPU-hour Lean cap or `1.0` CPU-hour pilot cap, or
  4. `M6a`–`M6c` are complete and ready for the **`M6d` human approval gate** (do **not** auto-start `M6d`).

## Constraints

- **Status: DRAFT**: Do **NOT** start M6 Lean implementation, trusted-statement creation in `TammesContactGraphs`, or pilot execution until an independent Audit Agent reviews and approves this mission and transitions it to `Status: READY`.
- **Prohibited in M6**: Do not modify M2, M3, M4, or M5 mission texts or approved hashes; do not reuse the `d758c48` buggy Euler identities, the refuted arbitrary-triangle area bound (`Area(Δ) ≥ A_3(t_D)`), or the unproved `5.066 sr` numerical estimate; do not assume general perimeter-near-`2π` polygons have area near `2π` or that 7-gons contain no rattlers; do not implement a `d = 13` SDP verifier; do not run `n = 15..17` enumeration; do not delete any search candidate via unproved conditions; do not copy implementation statements post-hoc into the B.1 trusted statement file.
