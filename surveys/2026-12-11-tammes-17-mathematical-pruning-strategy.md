# Tammes N = 17: Mathematical Search-Space Reduction Research and M6 Strategy

Date: 2026-12-11 (revised 2026-12-11 following Supervisory Review `REVISE` on `d758c48`)
Authoring role: Gemini 4 Neon (under explicit requester permission for research investigation and M6 `DRAFT` design only; no independent audit, self-approval, or `READY` transition).
Implementation target repository (read-only during this survey): [`yuiseki/TammesContactGraphs`](https://github.com/yuiseki/TammesContactGraphs) (`main` `d2d3248ecf43c500ca5091a9d93de4c69a7899b3`).
Ledger repository: [`yuiseki/LeanYuisekinLeftToSolve`](https://github.com/yuiseki/LeanYuisekinLeftToSolve) (base `origin/main` `fab8f8dac78c4355f17d3ad00e4fa8a04a2a79d2`, PR #10 branch `agy/tammes-17-m6-mathematical-pruning-plan`).

---

## 1. Executive Summary and Top-Level Goal Separation

With Missions M3 (`7db06b2a`), M4 (`6246136f`, local optimality only), and M5 mathematical success criteria SC1–SC3 (`d2d3248e`, PR #13, CI run `48669293853`) complete in `TammesContactGraphs`, we now possess a single kernel-verified completeness theorem `tammes17_m5_integrated_completeness` (`GlobalOpt/Completeness.lean`) proving that there exists a globally optimal 17-point spherical code `X_opt` (satisfying `IsMinEdgeOptimal17`) with an active contact map `M` satisfying `AdmissibleL17`:
- active vertex count `9 <= n <= 17`, rattler count `k = 17 - n <= 8`,
- active degrees in `{3, 4, 5}`, vertex 3-connectedness, `eulerChar = 2`,
- strictly convex spherical polygon faces of perimeter `< 2pi` and size `3 <= m <= 7`,
- every rattler strictly inside a unique open 6- or 7-gon face (`0` in 3-, 4-, and 5-gons),
- certified separation window `Real.arccos Danzer17.uD <= tammes17 < Real.arccos (3 / 5)` (`51.0903285516...° <= T(17) < 53.1301023542...°`, i.e., `3 / 5 < uOpt17 <= Danzer17.uD` with `157/250 <= Danzer17.uD <= 629/1000`).

However, running unpruned M2 enumeration directly against `AdmissibleL17` is premature:
1. The M1 Stage 0 projection (`~4.0 × 10^10` graphs, `~155 CPU-hours` Stage A alone; `docs/M1_STAGE0_AUDIT.md`) assumed `m <= 6` and **cannot** be reused for M5's proved `m <= 7` admissible family.
2. M5 deliberately preserved Fallbacks 1–3 (retaining 7-gons, no rattler-capacity bound beyond `k <= 8` and `3/4/5`-gon `= 0`, and zero local-pattern deletions).
3. Several **low-cost, purely algebraic or one-step geometric theorems** are already almost completely proved by existing M5 infrastructure and can strengthen `AdmissibleL17` into `AdmissibleL17Pruned` on the **same single witness `p` and active contact map `M`** before any large-scale enumeration is launched.

### Strict Separation of the Top-Level Mathematical Goal

`TammesContactGraphs/GlobalOpt/Attainment.lean` already establishes the exact equivalence (`ultimate_goal_iff_tammes17_eq`):
```lean
theorem ultimate_goal_iff_tammes17_eq :
    (∀ X : Fin 17 → Danzer17.E3, (∀ i, ‖X i‖ = 1) →
        ∃ i j : Fin 17, i ≠ j ∧ Danzer17.uD ≤ ⟪X i, X j⟫) ↔
      tammes17 = Real.arccos Danzer17.uD
```
Accordingly, the **primary mathematical target** is strictly **optimal-value determination** (`tammes17 = Real.arccos Danzer17.uD`), which only requires proving that *no* configuration can strictly exceed `arccos Danzer17.uD` (or equivalently, that at least one optimal witness `p`—specifically the minimal-edge unshiftable witness from `exists_minEdge_optimal17`—satisfies `uOpt17 = Danzer17.uD`).

This is strictly weaker and cheaper than:
- enumerating **all** feasible contact graphs at `d = d_D`,
- classifying **all** global optima (including non-minimal-edge or shiftable configurations), or
- proving **global uniqueness** of Danzer's configuration up to `O(3)` and permutation.

**Future M2 Revision Proposal (not applied now)**: `problems/tammes-17/missions/M2-contact-graphs-17.md` remains untouched (`Status: DRAFT`) in this task. When M2 is later revised after M6, its mathematical target should be scoped strictly to **optimal-value determination** (`tammes17 = Real.arccos Danzer17.uD`) over the M6-pruned admissible family, rather than full classification of all contact graphs or global uniqueness.

---

## 2. Reference Asset Audit and Danzer `N = 17` Regression Positive Control

### Read-Only Reference Repositories Checked

| Repository | Verified HEAD SHA | Key Relevant Assets |
|---|---|---|
| `TammesContactGraphs` | `d2d3248ecf43c500ca5091a9d93de4c69a7899b3` | `GlobalOpt/Attainment.lean` (`ultimate_goal_iff_tammes17_eq`, `uOpt17_bounds`, `delsarte11_no_code_17`), `GlobalOpt/Normalization.lean` (`unshiftable_deg3_neighbor_at_most_one_edge` L516, `unshiftable_deg_ge_three` L360, `unshiftable_consecutive_angle_lt_pi` L443, `common_contact_neighbor_inner_ge` L1145), `GlobalOpt/ContactGeom.lean` (`cos_sphericalInteriorAngle_eq` L417, `cos_contact_corner_angle_le` L427, `contact_corner_angle_ge_alphaD` L457, `convex_quad_no_rattler` L901, `convex_pentagon_no_rattler` L1090), `GlobalOpt/SphericalFaces.lean` (`RotPolarOrdered` L1417, `initial_rotPolarOrdered` L1518, `deleteEdge_rotPolarOrdered` L1744, `exists_activeMap_aux` L2697, `exists_activeMap` L2731), `GlobalOpt/ConvexHullTriangulation.lean` (`hullTriMap_vertex_angle_sum_eq_two_pi` L3208), `GlobalOpt/Completeness.lean` (`AdmissibleL17`, `admissibleL17_of_minEdgeOptimal17`, `tammes17_m5_integrated_completeness`), `scripts/independent_class_filter.c`. |
| `LeanGeodesy` | `65757cd` | `Spherical/BachocVallentin.lean`, `BachocVallentinCert.lean` (`BVCert5`), `BachocVallentinCert6.lean` (`BVCert6`), `BachocVallentinCert8.lean` (`BVCert8`, `d_3 = 8, d_2 = 16`), `Tammes18BV8.lean` (`sphericalCode_three_upper_317_500`, `tammes_18_strict_upper_317_500`), `Legendre16.lean`. |
| `LeanVerifiedOptimization` | `e83f351` | Rational polynomial `IExpr` interval arithmetic (`decide +kernel`); no `sqrt`/`sin`/`cos`/`arccos`/division; naive leaf refutation (`tammes3_reduced` 110 leaves, `square3_points` 468 leaves took ~13 s / 2.3 GB). |
| `LeanGeometricRigidity` | `cc5d228` | `firstOrder_isolation`, `spherical_slice_jammed` (already reused in M4). |

### Epistemic Status and Role of Danzer's `N = 17` Configuration (`X_D`) as a Regression Positive Control

**Strict epistemic boundary**:
- Exact algebraic realizability of `X_D` at `u_D` (`M3`) and quantitative **local** optimality around `X_D` (`M4`) are formally proved in Lean 4.
- **`IsOptimal17 X_D` and `IsMinEdgeOptimal17 X_D` are NOT proved.** We do **not** claim that `X_D` is a global optimum or a minimal-edge global optimum of `T(17)`.
- Accordingly, testing candidate pruning rules on `X_D` is strictly a **regression test** on local/combinatorial constraints and exact integer identities (including the corrected Euler identities in Track C), **never** a proof or substitute for pruning soundness.
- Moreover, any future **strict-improvement** filter targeting `d > d_D` (`u < u_D`) could legitimately exclude `X_D` on the equality boundary `d = d_D`. Therefore, every pruning theorem and filter must state its target distance quantification explicitly (`d ≥ d_D`, i.e., `u ≤ u_D`, vs. strict `d > d_D`). All M6 pruning conditions in Tracks A–C are proved for the full certified interval `u ∈ (3/5, Danzer17.uD]` (`d ≥ d_D`), so `X_D` must pass all of them.

A bounded numerical check (`0.05 s` CPU, `/opt/homebrew/bin/python3`, separated from Lean proofs) on `X_D`'s exact `C_{2v}` orbit equations (`scripts/verify_danzer17_algebra.py`) records:
- **Vertices / edges / faces**: `n = 17` (`k = 0` rattlers), `E = 34`, `F = 19` (`f_3 = 8` triangles, `f_4 = 11` rhombi, `f_5 = f_6 = f_7 = 0`).
- **Degree counts**: `n_3 = 4`, `n_4 = 9`, `n_5 = 4`.
- **Corrected `ℤ` Euler identity check**:
  - `2F = 38 = 4 + 2(17) - 4 + 4` (`PASS`),
  - `2f_6 + 3f_7 + f_5 - f_3 = -8 = 4 - 4 - 8 = n_3 - n_5 - 8` (`PASS`),
  - `3f_3 + 2f_4 + f_5 - f_7 = 46 = 12 + 2(9) + 4(4) = 12 + 2n_4 + 4n_5` (`PASS`).
- **Vertex-face incidence types `(deg; sorted incident face sizes)`**:
  - `(3; 4, 4, 4)`: 4 vertices (all four degree-3 vertices touch three rhombi; zero touch a triangle).
  - `(4; 3, 3, 4, 4)`: 6 vertices.
  - `(4; 4, 4, 4, 4)`: 3 vertices.
  - `(5; 3, 3, 3, 3, 4)`: 2 vertices (the rhombus corner angle at these two deg-5 vertices is `90.770°`, and they sit **opposite** each other on the same rhombus `[5, 4, 5, 4]` with angles `[90.770°, 115.039°, 90.770°, 115.039°]`).
  - `(5; 3, 3, 4, 4, 4)`: 2 vertices (rhombus corner angles `73.760°` and `77.865°`).
- **Adjacent degree-5 edges**: 2 edges total, both inside triangles; `0` adjacent degree-5 pairs on any rhombus (`adj5_in_rhom = 0`), while `1` opposite degree-5 pair on a rhombus (`opp5_in_rhom = 1`).
- **Area-bound check**: `f_3 + 2f_4 = 8 + 22 = 30 ≤ 32`.

**Critical guardrail from the regression check**:
- A degree-5 vertex *can* have a rhombus corner `> 90°` (`90.770°` in `X_D`), and two degree-5 vertices *can* be opposite on a rhombus or adjacent across a triangle edge.
- Every prohibition proposed in Tracks A–C below passes the `X_D` regression check with zero conflict.

---

## 3. Detailed Research Findings by Track (Tracks A–E)

### Track A (Highest Priority): Local Combinatorial Prohibitions

#### A1. Exposure of `unshiftable_deg3_neighbor_at_most_one_edge` into `AdmissibleL17Pruned`
- **Existing asset**: `TammesContactGraphs/GlobalOpt/Normalization.lean:516` ALREADY proves `unshiftable_deg3_neighbor_at_most_one_edge`: if `0 < u < 1`, `contactDeg p u v = 3`, `¬ IsShiftable p u v`, and `x, y, z ∈ contactNeighbors p u v` are pairwise distinct, then `⟪p x, p y⟫ = u` and `⟪p x, p z⟫ = u` yield `False`.
- **Distinction between neighbor-edge bound and incident-triangle bound**:
  1. **Neighbor-edge bound (graph-level)**: Every degree-3 active vertex `v` has **at most one contact edge among its 3 contact neighbors** (no `K_4 - e` centered at `v`).
  2. **Incident-triangle bound (map-level corollary)**: Every degree-3 active vertex `v` is incident to **at most one 3-face (triangle)** in `M`.
  - *Direction of implication*: (1) implies (2) directly (two distinct incident 3-faces at a degree-3 vertex `v` with distinct neighbors `{x, y, z}` must share a common neighbor, say `x`, forcing contact edges `x–y` and `x–z`, contradicting (1)). We do **not** claim an unnecessary reverse equivalence between (2) and (1), because in a general embedded planar map a separating 3-cycle among neighbors need not be a 3-face.
- **Cost / impact**: Negligible Lean cost (~20–40 lines to package (1) and derive (2) in `Completeness.lean` / `Pruning.lean`). Immediately eliminates all degree-3 vertices incident to 2 or 3 triangles.

#### A2. Active-Map Vertex Angle Sum `= 2pi` on ONE Common Witness & Map (Key Gateway Theorem)
- **Primary source discovery (`SphericalFaces.lean`)**:
  - `exists_activeMap_aux` (`SphericalFaces.lean:2697`) **already maintains `RotPolarOrdered (activeCorePts p) G.M`** as an inductive invariant from `initial_rotPolarOrdered` (`L1518`, proved using `hullTriMap_vertex_angle_sum_eq_two_pi` from `ConvexHullTriangulation.lean:3208`) through every non-contact edge deletion (`deleteEdge_rotPolarOrdered`, `L1744`, called inside `deleteEdge_geometricFaceMap`, `L2310`).
  - `exists_activeMap_aux` and `exists_activeMap` (`L2731`) simply drop `RotPolarOrdered` from their existential return signature.
- **Common-witness and backward-compatibility requirement**:
  - Existing public M5 theorems (`exists_activeMap`, `admissibleL17_of_minEdgeOptimal17`, `tammes17_m5_integrated_completeness`) must **not** be broken or altered in signature.
  - Instead, introduce a companion theorem (e.g., `exists_activeMap_with_rotPolarOrdered`) or an explicit common-witness predicate ensuring that **ONE single active contact map `M`** simultaneously carries `RotPolarOrdered (activeCorePts p) M` together with ALL M5 properties (3-connectedness, `eulerChar = 2`, strictly convex faces with perimeter `< 2pi` and `3 <= faceLen <= 7`, and unique rattler assignment to 6- or 7-gons) and ALL M6 properties (A1–A4, B1, C1). Never bundle M5 and M6 under separate existential quantifiers `∃ M₁, ... ∧ ∃ M₂, ...`.
- **Proof path for `activeMap_vertex_angle_sum_eq_two_pi`**:
  For any active vertex `v` in a map `M` satisfying `RotPolarOrdered q M` and `StrictlyConvexSphPoly` on every face, the `k = M.vertexDeg v` outgoing darts `(M.rot ^ i) d₀` (`0 <= i < k`) have strictly increasing polar angles `θ_0 < θ_1 < ... < θ_{k-1}` in `[0, 2pi)`. Each consecutive angular gap `Δ_i` lies in `(0, pi)` (by strict convexity of the face between darts `i` and `i+1`) and equals `sphericalInteriorAngle (q v) (q w_i) (q w_{i+1})`. The telescoping sum `∑_{i=0}^{k-1} Δ_i = 2pi` proves:
  $$\sum_{d : M.\text{src}\, d = v} \text{sphericalInteriorAngle}(q\, v, q\, w(d), q\, w(M.\text{rot}\, d)) = 2\pi.$$
- **Cost**: Low (~60–120 lines in Lean, reusing `inner_sphericalCross_frame_sin` at `SphericalFaces.lean:1443`).

#### A3. Spherical Rhombus Gram-Matrix Identity & Simplified Proof of No Adjacent Degree-5 Vertices on a Rhombus
- **Exact hypotheses**: Let `a, b, c, e ∈ UnitSphere` be 4 pairwise distinct unit vectors forming a strictly convex 4-face (rhombus) of side cosine `u ∈ (3/5, 629/1000]` (`⟪a, b⟫ = ⟪b, c⟫ = ⟪c, e⟫ = ⟪e, a⟫ = u`), with diagonal inner products `x = ⟪a, c⟫` and `y = ⟪b, e⟫` satisfying `x ≤ u < 1` and `y ≤ u < 1`, and interior angles `θ_a, θ_b ∈ (0, pi)`.
- **General polynomial identity (proved algebraically in Lean, NOT from a finite grid)**:
  Because `a, b, c, e ∈ ℝ³`, the 4×4 Gram matrix `G = (⟪v_i, v_j⟫)` has rank `≤ 3`, so `det G = 0`. Expanding `det G` symbolically in Lean (`ring`) yields the exact polynomial identity for all real `(u, x, y)`:
  $$\det \operatorname{Gram}(a, b, c, e) = (1 - x)(1 - y)\bigl((1 + x)(1 + y) - 4u^2\bigr) = 0.$$
  *(Note: a finite rational-grid check in Python was used solely as an informal sanity check during research; the Lean proof proves the general polynomial identity directly over `ℝ`.)*
  Since `a ≠ c` and `b ≠ e` on `S²`, `x < 1` and `y < 1`, so `1 - x > 0` and `1 - y > 0`, forcing the **exact rhombus diagonal identity**:
  $$(1 + x)(1 + y) = 4u^2.$$
  By `cos_sphericalInteriorAngle_eq` (`ContactGeom.lean:417`),
  $$\cos \theta_a = \cos \theta_c = \frac{y - u^2}{1 - u^2}, \qquad \cos \theta_b = \cos \theta_e = \frac{x - u^2}{1 - u^2}.$$
- **Universal rhombus interior-angle upper bound** (algebraic corollary of `x ≤ u`):
  Since `1 + x ≤ 1 + u` and `1 + x > 0` (as `(1 + x)(1 + y) = 4u^2 > 0` and `1 + y ≥ 0`), `1 + y = 4u^2 / (1 + x) ≥ 4u^2 / (1 + u)`, which simplifies identically to:
  $$\cos \theta_a = \frac{y - u^2}{1 - u^2} \ge \frac{u^2 - 2u - 1}{(1 + u)^2} = 2\left(\frac{u}{1 + u}\right)^2 - 1 = \cos(2\alpha(u)),$$
  where $\alpha(u) = \arccos\!\bigl(\frac{u}{1 + u}\bigr) \in (0, \pi/2)$ is the equilateral triangle corner angle (`contact_corner_angle_ge_alphaD`). Since `θ_a ∈ (0, pi)` and `2α(u) ∈ (0, pi)` (because `u > 3/5 > 0` ⇒ `u/(1+u) > 0` ⇒ `α(u) < pi/2`), monotonicity of `Real.cos` on `[0, pi]` yields:
  $$\theta_a \le 2\alpha(u).$$
- **Elementary double-angle bound `cos(2π - 4α(u)) ≥ -1/9` (zero Taylor series needed)**:
  Set `c = cos(α(u)) = u / (1 + u)`. For `u ∈ (3/5, 629/1000]`, we have `0 < c ≤ 629 / 1629 < 2 / 5` (exact integer check: `629 * 5 = 3145 < 3258 = 2 * 1629`). By the cosine double-angle formula applied twice:
  $$\cos(2\pi - 4\alpha(u)) = \cos(4\alpha(u)) = 2\cos^2(2\alpha(u)) - 1 = 2(2c^2 - 1)^2 - 1.$$
  Since `0 < c < 2/5`, we have `0 < c^2 < 4/25`, hence `-1 < 2c^2 - 1 < -17/25 < 0`, so `(2c^2 - 1)^2 > (17/25)^2 = 289/625`, yielding:
  $$\cos(2\pi - 4\alpha(u)) > 2\cdot\frac{289}{625} - 1 = -\frac{47}{625} > -\frac{1}{9}.$$
  At any degree-5 vertex `v`, A2 (`∑ θ_i = 2π`) and `contact_corner_angle_ge_alphaD` (`θ_i ≥ α(u)`) give `θ ≤ 2π - 4α(u)`. Because `4α(u) ∈ (π, 2π)` (as `c < 2/5 < √2/2 = cos(π/4)`, so `α(u) > π/4` and `α(u) < π/2`), `2π - 4α(u) ∈ (0, π)`, and `θ ∈ (0, π)`. By monotonicity of `Real.cos` on `[0, π]`:
  $$\cos \theta \ge \cos(2\pi - 4\alpha(u)) > -\frac{1}{9}.$$
- **Clean algebraic contradiction for `no_adjacent_deg5_in_rhombus` (no numerical minimum needed)**:
  Suppose two **adjacent** vertices `a, b` of a 4-face both have degree 5. Then `cos θ_a ≥ -1/9` and `cos θ_b ≥ -1/9`, which from `cos θ_b = (x - u^2)/(1 - u^2)` and `cos θ_a = (y - u^2)/(1 - u^2)` gives:
  $$x \ge \frac{10u^2 - 1}{9}, \qquad y \ge \frac{10u^2 - 1}{9}.$$
  Now use the exact algebraic factorization:
  $$1 + \frac{10u^2 - 1}{9} - 2u = \frac{10u^2 - 18u + 8}{9} = \frac{2(5u - 4)(u - 1)}{9}.$$
  For every `u ∈ (3/5, 629/1000]`, we have `5u - 4 < 0` (since `629/1000 < 4/5`) and `u - 1 < 0`, so `2(5u - 4)(u - 1)/9 > 0`. Therefore:
  $$1 + x > 2u > 0 \quad\text{and}\quad 1 + y > 2u > 0 \implies (1 + x)(1 + y) > 4u^2,$$
  directly contradicting `(1 + x)(1 + y) = 4u^2`! This eliminates any need to prove a `+0.1823` numerical minimum in Lean.
- **Danzer `N = 17` regression check**: `adj5_in_rhom = 0` (`PASS`).

#### A4. General Vertex Angle-Budget Lemma and Local-Pattern Corollaries (Degrees 3–5, Faces 3–7)

- **Prioritized general lemma (`no_tri_quad_only_vertex_of_weight_le_five`)**:
  Across `u ∈ (3/5, 629/1000]`, we have `c = u / (1 + u) > 3/8`, so `α(u) = arccos(u / (1 + u)) < arccos(3/8)` and:
  $$5\alpha(u) < 5\arccos(3/8) < 2\pi$$
  *(equivalently, `α(u) < 2π/5`, i.e., `cos(2π/5) = (√5 - 1)/4 ≈ 0.3090 < 3/8 = 0.375 < u/(1+u)`, which is proved algebraically by `√5 < 5/2 ⇔ 5 < 25/4` without any Taylor approximation!)*.
  Because every incident 3-face corner equals `α(u)` and every incident 4-face (rhombus) corner is `≤ 2α(u)` (from A3), **any active vertex `v` whose incident faces are all 3-faces and 4-faces with `(#incident 3-faces) + 2 * (#incident 4-faces) ≤ 5` has total corner angle `≤ 5α(u) < 2π`, contradicting A2 (`∑ θ = 2π`)!**
  - *Exact hypotheses*: `v` is an active vertex of `M` with `M.vertexDeg v ∈ {3, 4, 5}`, every incident face `F` at `v` has `faceLen ∈ {3, 4}` and is a strictly convex spherical polygon of side cosine `u ∈ (3/5, 629/1000]` with pairwise vertex separation `≤ u`, and `(#3-faces at v) + 2 * (#4-faces at v) ≤ 5`. (Counts are over the `M.vertexDeg v` distinct outgoing darts at `v`.)

- **Immediate corollaries** (all passing the Danzer `N = 17` regression check):

| Pattern `(deg; incident faces)` | Derivation | In Danzer `N = 17`? |
|---|---|---|
| `(5; 3, 3, 3, 3, 3)` | General lemma (`5 + 0 = 5 ≤ 5`) | No (`0`) |
| `(4; 3, 3, 3, 3)` | General lemma (`4 + 0 = 4 ≤ 5`) | No (`0`) |
| `(4; 3, 3, 3, 4)` | General lemma (`3 + 2 = 5 ≤ 5`) | No (`0`) |
| `(3; 3, 4, 4)` | General lemma (`1 + 4 = 5 ≤ 5`) | No (`0`) |
| `(3; 3, 3, k)` (`k ∈ {3..7}`) | A1 corollary (`≤ 1` incident 3-face at deg-3) | No (`0`) |

- **Non-prohibition check**: `(4; 3, 3, 3, k)` for `k ≥ 5` is *not* ruled out by `5α < 2π` because a convex 5-gon corner can approach `π`. We strictly do not claim it.
- **Optional A4 exploration (not mandatory in M6a)**: A degree-4 vertex with `(4; 3, 3, 4, 4)` where *both* rhombi have an adjacent degree-5 vertex at that corner may also be forbidden by the angle lower bound forced by A3; this is noted only as an optional bonus candidate and is not part of M6a's mandatory scope.

---

### Track B: Heptagon (`m = 7`) and Rattler Constraints

#### B1. Interval Split at `d = 2pi / 7` (`≈ 51.428571°`, `cos(2pi/7) ≈ 0.6234898`)
- **Key observation**: M5's `face_perimeter_lt_two_pi` proves that every face of length `L` satisfies `L * tammes17 < 2pi`.
- Splitting the certified interval `tammes17 ∈ [arccos uD, arccos (3/5))` (`[51.0903°, 53.1301°)`) at `2pi / 7 ≈ 51.4286°` yields two clean regimes with **zero new geometry**:
  1. **Upper regime `tammes17 ∈ [2pi/7, arccos(3/5))` (`uOpt17 ∈ (3/5, cos(2pi/7)]`)**:
     `7 * tammes17 ≥ 2pi`, contradicting `face_perimeter_lt_two_pi` for any 7-gon. Thus **`m ≤ 6` is unconditionally proved on this entire upper regime**.
  2. **Narrow lower regime `tammes17 ∈ [arccos uD, 2pi/7)` (`uOpt17 ∈ (cos(2pi/7), Danzer17.uD]`, angular width `0.3382°`)**:
     7-gons remain permitted by perimeter `< 2pi` alone, **but** the side length is trapped inside the `0.3382°` band `[51.0903°, 51.4286°]`.
- **Important quantitative caution**: Although the upper regime `[2pi/7, arccos(3/5))` accounts for `~83.4%` of the angular width of `[arccos uD, arccos(3/5))`, **angular-interval-width reduction must NOT be conflated with graph-count reduction or compute reduction**. In particular, the narrow lower regime `[arccos uD, 2pi/7)` still contains `d_D` and (unless B2 succeeds) all `m = 7` combinatorial maps; actual compute impact can only be measured in M6c / M2.
- **SDP direction clarification**: An SDP **upper bound** `T(17) < d_hi` can **never** eliminate 7-gons! Even if a future SDP upper bound fell below `2pi/7`, that would eliminate the *upper* distance regime `[2pi/7, arccos(3/5))` (where `m ≤ 6` already holds) and leave the *lower* regime `[d_D, 2pi/7)` where `7d < 2pi` permits 7-gons. Only a geometric contradiction in the lower regime (Track B2) or a lower bound `T(17) ≥ 2pi/7` (impossible if `T(17) = d_D < 2pi/7`) could eliminate 7-gons.

#### B2. Heptagon (`m = 7`) Elimination in `[d_D, 2pi/7)` — Conditional Research Hypothesis Only
- **Explicitly rejected prior attempt**: The earlier `surveys/2026-12-07-tammes-17-assets-and-strategy.md` refuted the naive assumption `Area(Δ) ≥ A_3(t_D)` for arbitrary side-`≥ t_D` triangles (`0.20039 < 0.38262` at `(t_D, t_D, 100°)`). That assumption must **never** be reused, and the numerical `5.066 sr` heptagon-area estimate must **never** be treated as a proved theorem.
- **Critical geometric caveats on any perimeter-deficit approach**:
  1. **Perimeter near `2pi` does NOT imply area near `2pi` for general strictly convex spherical polygons**: A thin spherical lune (digon) and its strictly convex polygonal approximations can have perimeter arbitrarily close to `2pi` while having arbitrarily small spherical area! Any valid area lower bound for a 7-gon in `[d_D, 2pi/7)` MUST explicitly use **equilateral side lengths** (all 7 edges equal to `d`), **pairwise vertex separation `≥ d`**, and any additional geometric hypotheses required to rule out thin/collapsed shapes.
  2. **Internal rattlers inside a 7-gon**: M5's `rattler_mem_unique_six_or_seven_face` explicitly allows rattlers to lie strictly inside an open 7-gon face. Therefore, one must **NOT** assume that all remaining `10` points (`17 - 7`) lie outside the 7-gon; any cap-packing or complement-area contradiction must account for points that may sit inside the 7-gon.
- **Status**: B2 is kept strictly as a **conditional research hypothesis** for the `M6d` human-approval gate, **NOT** a mandatory M6 success condition. M5 Fallback 1 (`m ≤ 7` in `[d_D, 2pi/7)`) remains intact unless B2 is formally proved in Lean.

#### B3. Hexagon (`m = 6`) Rattler-Capacity Hypothesis — Unproved Optional Target
- **Already proved in M5**:
  - `convex_quad_no_rattler` (`ContactGeom.lean:901`): 4-gon holds `0` rattlers.
  - `convex_pentagon_no_rattler` (`ContactGeom.lean:1090`): 5-gon holds `0` rattlers.
  - `rattler_mem_unique_six_or_seven_face` (`RattlerFaces.lean`): every rattler lies in a unique open 6- or 7-gon face; total rattlers `k ≤ 8` (`n ≥ 9`).
- **Exact candidate statement (`convex_hexagon_at_most_one_rattler`)**:
  - *Full hypotheses*: Let `v : Fin 6 → UnitSphere` be 6 pairwise distinct unit-sphere vertices forming a `StrictlyConvexSphPoly`, with all 6 boundary edge lengths equal to the same contact distance `d` (`⟪v i, v (i + 1)⟫ = u = cos d`), all pairwise distances among the 6 vertices `≥ d` (`⟪v i, v j⟫ ≤ u` for `i ≠ j`), and `d` in the proved Tammes 17 search interval (`Real.arccos Danzer17.uD ≤ d < Real.arccos (3 / 5)`, i.e., `3/5 < u ≤ Danzer17.uD`). Suppose `r₁, r₂ : UnitSphere` both lie strictly inside the open 6-gon (`faceOpenSet`), satisfy `⟪r₁, v i⟫ ≤ u` and `⟪r₂, v i⟫ ≤ u` for all `i : Fin 6`, and satisfy `⟪r₁, r₂⟫ ≤ u` (pairwise distance `≥ d`).
  - *Candidate conclusion*: `False` (equivalently, at most 1 rattler lies in any open 6-gon face of `M`).
- **Epistemic status and execution discipline**:
  - B3 is currently **unproved**. Before committing heavy Lean proof effort, a bounded numerical counterexample search (testing whether any equilateral strictly convex spherical 6-gon at `d = d_D` can hold two separated interior points) may be prioritized.
  - If B3 is false or remains unproved within budget, **M5 Fallback 2** (`k ≤ 8`, `3/4/5`-gon `= 0`) is cleanly preserved without blocking `M6a`–`M6c`.

---

### Track C: Aggregate Combinatorial & Geometric Inequalities

#### C1a. Exact Euler–Degree–Face Identities over `ℤ` (Corrected from `d758c48`)

On any active contact map `M` with `n` active vertices (`n = n_3 + n_4 + n_5`), `E` edges, and `F = f_3 + f_4 + f_5 + f_6 + f_7` faces satisfying:
```text
n = n3 + n4 + n5
2*E = 3*n3 + 4*n4 + 5*n5
2*E = 3*f3 + 4*f4 + 5*f5 + 6*f6 + 7*f7
F = f3 + f4 + f5 + f6 + f7
n - E + F = 2   (in ℤ)
```
all derived identities MUST be formulated over **`ℤ`** (never `Nat` truncated subtraction):
1. **Face-count identity**:
   $$2F = 4 + 2n - n_3 + n_5.$$
   *(Proof: `2F = 4 + 2E - 2n = 4 + (3n_3 + 4n_4 + 5n_5) - 2(n_3 + n_4 + n_5) = 4 + n_3 + 2n_4 + 3n_5 = 4 + 2n - n_3 + n_5`.)*
2. **Quadrangulation-balance identity**:
   $$2f_6 + 3f_7 + f_5 - f_3 = n_3 - n_5 - 8 \qquad (\text{equivalently } n_3 - n_5 + f_3 - f_5 - 2f_6 - 3f_7 = 8).$$
   *(Proof: `4F - 2E = 4(2 + E - n) - 2E = 8 + 2E - 4n = 8 + (3n_3 + 4n_4 + 5n_5) - 4(n_3 + n_4 + n_5) = 8 - n_3 + n_5`, while `4F - 2E = f_3 - f_5 - 2f_6 - 3f_7`.)*
3. **Hexagon-balance (6-regular) identity**:
   $$3f_3 + 2f_4 + f_5 - f_7 = 12 + 2n_4 + 4n_5.$$
   *(Proof: `6F - 2E = 6(2 + E - n) - 2E = 12 + 4E - 6n = 12 + 2(3n_3 + 4n_4 + 5n_5) - 6(n_3 + n_4 + n_5) = 12 + 2n_4 + 4n_5`, while `6F - 2E = 3f_3 + 2f_4 + f_5 - f_7`.)*

**Explicit correction record (`d758c48` bug)**:
- The initial PR #10 draft (`d758c48`) contained two erroneous Euler identities: `2f_6 + 3f_7 + f_5 - f_3 = n - 8 + n_3 - n_5` and `3f_3 + 2f_4 + f_5 - f_7 = 12 - 2n_3 - n_4 + n_5`.
- On Danzer's configuration (`n = 17, E = 34, F = 19, n_3 = 4, n_4 = 9, n_5 = 4, f_3 = 8, f_4 = 11, f_5 = f_6 = f_7 = 0`), those buggy formulas evaluated to `RHS = 9 ≠ -8 = LHS` and `RHS = -1 ≠ 46 = LHS`, **falsely excluding Danzer's configuration**.
- All three corrected `ℤ` identities above have been verified identically by exact integer algebra and checked against Danzer's configuration (`2F = 38`, `LHS = RHS = -8`, `LHS = RHS = 46`) as well as the Cube, Octahedron, Icosahedron, and Dodecahedron.

#### C1b. Rattler-Hosting Lower Bound & Global Spherical Area Bound (`f_3 + 2f_4 ≤ 32`)
- **Rattler-hosting lower bound** (already implied by M5): If `k = 17 - n > 0`, then `f_6 + f_7 ≥ 1`. (If optional B3 is later proved, `f_6 + c_7 f_7 ≥ 17 - n`.)
- **Global spherical area bound** (via Girard's theorem + A2 + A3):
  - Every 3-face has exact spherical area `A_3(u) = 3α(u) - π ≥ 0.38262 sr` on `u ≤ 629/1000`.
  - Every 4-face (rhombus) has area `2(θ_a + θ_b) - 2π`. Along `(1 + x)(1 + y) = 4u^2` with `x, y ≤ u`, the minimum of `θ_a + θ_b` is attained at the boundary `x = u` or `y = u`, where `Area(◇) = 2 A_3(u) = 6α(u) - 2π` (a clean 1D calculus lemma, distinct from the refuted arbitrary-triangle area claim).
  - Since every strictly convex face has positive area and `∑_F Area(F) = 4π`, `(f_3 + 2f_4) * A_3(u) ≤ 4π`, giving `f_3 + 2f_4 ≤ 32` across `u ∈ (3/5, 629/1000]` (Danzer `N = 17` achieves `f_3 + 2f_4 = 30 ≤ 32`).

---

### Track D: Stronger Certified SDP Upper Bounds (`LeanGeodesy` `BVCert8` vs `d = 13`)

- **Current Lean-proved upper bound**: `T(17) < arccos(3/5) ≈ 53.1301°` via degree-11 Delsarte (`delsarte11_no_code_17`, `Attainment.lean:183`).
- **Existing `LeanGeodesy` verifier**: `BVCert8` (`BachocVallentinCert8.lean`, `d_3 = 8, d_2 = 16`, already used in `Tammes18BV8.lean` with `decide`, zero `native_decide`).
- **Cost-benefit analysis**:
  1. **No SDP upper bound eliminates 7-gons**: As clarified in B1, an upper bound `T(17) < d_hi` only shrinks or eliminates the *upper* distance regime `[2pi/7, d_hi)` (where `m ≤ 6` is already proved by B1); it can **never** eliminate 7-gons in the lower regime `[d_D, 2pi/7)`. Moreover, even Hashimoto 2026's unformalized `d = 13` SDP bound (`51.54865°`) lies above `2pi/7 ≈ 51.42857°`.
  2. **Does `BVCert8` unlock any Track A prohibitions?** **No.** All of A1–A4 already hold across the entire existing interval `u ∈ (3/5, 629/1000]`.
  3. **Where `BVCert8` could help (only at `M6d` gate)**: Shrinking `[2pi/7, d_hi)` from `[51.43°, 53.13°)` to `[51.43°, ~51.7°)` if interval B&B in the upper `m ≤ 6` regime becomes a bottleneck.
  4. **Verdict on a new `d = 13` SDP verifier (`BVCert13`)**: **REJECT / DEFER for M6** (high formalization/kernel cost, no qualitative combinatorial pruning).

---

### Track E: Certified Enumeration & Pruning Architecture (M2 Interface Design)

Comparing candidate architectures for M2:
1. **Raw `plantri` + post-filtering**: Reuses mature `plantri -p`, but generates huge numbers of graphs before discarding them; post-filter checks soundness of filtering, **not** completeness of `plantri`.
2. **Generator-time pruning inside `plantri`**: Faster, **but** carries a **partial-graph pruning soundness hazard** — a condition valid for *complete* graphs is NOT automatically valid on *partial* graphs during generation unless proved **monotone** under the generator's expansion steps.
3. **Rotation-system / dual-graph canonical augmentation**: Track A's forbidden vertex-face patterns become local face/degree constraints on `M*`, enabling early pruning with monotone invariants and a small auditable enumerator.
4. **CSP / SAT encoding with DRAT/LRAT certificates**: Encodes Track A prohibitions + Track C `ℤ` linear identities simultaneously and yields machine-checkable UNSAT completeness proofs for empty strata (requires careful symmetry breaking).
5. **Local subconfiguration infeasibility memoization**: Proving a small catalog of infeasible 6–9 vertex patches once in Lean eliminates families of graphs in `O(1)` subgraph matching.
6. **Exact Gram / interval B&B (`LeanVerifiedOptimization`)**: Use only on surviving candidates after Tracks A–C, formulated purely in inner-product / Gram-matrix polynomial coordinates (`u, x_ij`, zero trig functions).

**Soundness vs. Completeness Separation Principle**:
- Lean theorems in M6 establish **filter soundness** (no minimal-edge optimal active contact map is discarded).
- **Enumerator completeness** (that every graph in `AdmissibleL17Pruned` is generated) is a separate obligation for M2.

---

## 4. Candidate Evaluation Matrix (10 Columns)

*Note on reduction estimates*: No unmeasured reduction percentages are fabricated. All search-space reductions are labeled `Unmeasured (requires M6c pilot)` until measured.

| ID / Candidate | Track | Mathematical Statement (Scope) | Valid on `u ∈ (3/5, uD]`? | Danzer `N=17` Regression | Existing Assets Reused | Est. Lean Cost | Search-Space Impact | Risk / Failure Mode | Priority / Phase |
|---|---|---|---|---|---|---|---|---|---|
| **A1** `admissible_deg3_neighbor_at_most_one_edge` & `admissible_deg3_at_most_one_triangle` | A | Every deg-3 vertex in `M` has `≤ 1` edge among its 3 neighbors, hence `≤ 1` incident 3-face (no reverse equivalence claimed). | Yes (already proved) | Pass (`0` tri at deg-3) | `Normalization.lean:516` (`unshiftable_deg3_neighbor_at_most_one_edge`) | Very Low (~30 LOC) | High (kills `K_4 - e` at deg-3); unmeasured (requires M6c pilot) | None | **P0 / M6a (Mandatory)** |
| **A2** `activeMap_vertex_angle_sum_eq_two_pi` | A | On ONE common map `M` with `RotPolarOrdered` + all M5 properties, sum of incident face corner angles at every vertex `v` equals `2pi`. | Yes | Pass | `SphericalFaces.lean` (`RotPolarOrdered` already in `exists_activeMap_aux`) | Low (~80–120 LOC) | Gateway (enables A3, A4, C) | Minor: matching `faceCyclePoly` corners to `M.rot` gaps | **P0 / M6a (Mandatory)** |
| **A3** `spherical_rhombus_gram_eq`, `rhombus_corner_angle_le_two_alpha`, `no_adjacent_deg5_in_rhombus` | A | `(1+x)(1+y)=4u^2`, `θ_rhom ≤ 2α(u)`, double-angle `cos(4α) > -47/625 > -1/9`, and `2(5u-4)(u-1)/9 > 0` ⇒ no 4-face has two adjacent deg-5 vertices. | Yes (exact algebra) | Pass (`adj5=0`, `opp5=1`) | A2, `ContactGeom.lean:417,457` | Low (~100–150 LOC) | Very High; unmeasured (requires M6c pilot) | Low (pure algebra + double-angle) | **P0 / M6a (Mandatory)** |
| **A4** `no_tri_quad_only_vertex_of_weight_le_five` (+ corollaries) | A | Any vertex surrounded solely by 3- and 4-faces with `(#3-faces) + 2*(#4-faces) ≤ 5` is impossible (corollaries: forbids `(5;3^5)`, `(4;3^4)`, `(4;3^3 4)`, `(3;3,4,4)`). | Yes (`cos(2pi/5) < 3/8`) | Pass (`0`) | A2, A3 (`θ_rhom ≤ 2α`) | Very Low (~60 LOC) | Very High; unmeasured (requires M6c pilot) | None | **P0 / M6a (Mandatory)** |
| **B1** `tammes17_interval_split_two_pi_div_seven` | B | Splits `tammes17` into `[2pi/7, arccos(3/5))` (`m ≤ 6` proved) and `[arccos uD, 2pi/7)` (`0.338°` band). | Yes | Pass (`d_D < 2pi/7`) | `face_perimeter_lt_two_pi` (`RattlerFaces.lean`) | Very Low (~40 LOC) | High (separates `m ≤ 6` and narrow `m = 7` band; do not conflate 83.4% angle width with graph/compute reduction) | None | **P0 / M6b (Mandatory)** |
| **C1a** `activeMap_euler_degree_face_identities` | C | Corrected `ℤ` identities: `2F = 4+2n-n3+n5`, `2f6+3f7+f5-f3 = n3-n5-8`, `3f3+2f4+f5-f7 = 12+2n4+4n5`. | Yes (exact `ℤ`) | Pass (`38`, `-8`, `46`) | `eulerChar = 2`, degree/face sums | Very Low (~40 LOC) | Medium (global `(n_i, f_j)` pruning); unmeasured (requires M6c pilot) | None | **P0 / M6c (Mandatory)** |
| **C1b** `rhombus_area_ge_two_tri_area` & `activeMap_tri_rhom_area_bound` | C | `Area(◇) ≥ 2 A_3(uOpt17)` ⇒ `f_3 + 2f_4 ≤ 32`. | Yes (needs 1D calc) | Pass (`30 ≤ 32`) | A2, A3, Girard's formula | Low–Medium (~100–180 LOC) | Medium; unmeasured (requires M6c pilot) | Low (boundary min of `θ_a + θ_b`) | **P1 / M6c (Optional)** |
| **B3** `convex_hexagon_at_most_one_rattler` | B | Equilateral strictly convex 6-gon (side `d ∈ [d_D, arccos(3/5))`, pairwise sep `≥ d`) holds `≤ 1` rattler (two interior points `≥ d` from boundary and each other ⇒ `False`). | **Unproved** (screen counterexamples first) | Pass (`f_6 = 0`) | `ContactGeom.lean:901,1090` | Medium (~200–400 LOC) | High if true; unmeasured (requires M6c pilot) | Medium–High (may be false or hard; keep Fallback 2) | **P1 / M6b (Optional)** |
| **B2** `no_heptagon_in_narrow_band` | B | Conditional research hypothesis: eliminate `m = 7` on `[d_D, 2pi/7)` using equilateral side length + separation + internal-rattler accounting (NOT general perimeter-near-`2pi` area). | **Unproved / open** | Pass (`f_7 = 0`) | B1, `face_perimeter_lt_two_pi`, `CapAreaAll.lean` | High (~400–800 LOC) | Very High if true; unmeasured | High (lune counterexample for general polygons; internal rattlers) | **P2 / M6d (Human Gate, Optional)** |
| **D1** `tammes17_bv8_upper_bound` | D | Reuse `LeanGeodesy` `BVCert8` (`d_3 = 8`) to tighten `d_hi` from `53.13°` to `~51.7°` (does NOT eliminate 7-gons). | Yes (external SDP cert) | Pass (`d_D ≈ 51.09°`) | `LeanGeodesy/BachocVallentinCert8.lean` | Medium (cert gen + `decide` build) | Low–Medium (shrinks upper `m ≤ 6` B&B box only) | Medium (kernel build RAM/time) | **P2 / M6d (Human Gate, Optional)** |
| **D2** New `d = 13` SDP verifier (`BVCert13`) | D | Formalize Hashimoto 2026 `d = 13` (`51.54865°`). | N/A | Pass | None (`Legendre26` missing) | Very High (>3000 LOC) | Low (cannot eliminate 7-gons) | High (huge effort, no qualitative gain) | **REJECT / DEFER** |

---

## 5. Recommended Execution Order (Sub-Phases `M6a`–`M6d`)

1. **`M6a` (Mandatory Local Prohibitions + Integrated Completeness Core)**:
   - Expose `RotPolarOrdered` on ONE common map `M` alongside all M5 conditions without breaking existing public M5 theorems.
   - Prove A1 (neighbor-edge bound ⇒ `≤ 1` incident 3-face at deg-3), A2 (`activeMap_vertex_angle_sum_eq_two_pi`), A3 (exact Gram factorization + double-angle `cos(4α) > -47/625 > -1/9` + `2(5u-4)(u-1)/9 > 0` ⇒ `no_adjacent_deg5_in_rhombus`), and A4 (general `(#3-faces) + 2*(#4-faces) ≤ 5` lemma + 4 pattern corollaries).
   - Package into `AdmissibleL17Pruned` with the three integrated completeness theorems (`admissibleL17Pruned_of_minEdgeOptimal17`, `admissibleL17Pruned_implies_admissibleL17`, `tammes17_m6_integrated_completeness`) and `AGENTS.md` B.1 mechanical statement matching.
2. **`M6b` (Mandatory `2pi/7` Split + Optional 6-Gon Rattler Capacity)**:
   - Prove B1 (`tammes17_interval_split_two_pi_div_seven`, mandatory).
   - Screen and (if feasible within budget) prove optional B3 (`convex_hexagon_at_most_one_rattler`); cleanly preserve M5 Fallback 2 if false or blocked.
3. **`M6c` (Mandatory `ℤ` Euler Identities + Optional Rhombus Area + Bounded Measurement Pilot)**:
   - Prove C1a (corrected `ℤ` Euler identities, mandatory) and optionally C1b (`f_3 + 2f_4 ≤ 32`).
   - Run the bounded `n = 9..14`, `≤ 1` CPU-hour measurement pilot comparing baseline M5 vs. proved M6 filters on identical input streams with full stratification, ablation, and completed-vs-truncated reporting.
4. **`M6d` (Explicit Human Approval Gate — Not Auto-Started)**:
   - Present the `M6c` pilot report to the requester for an explicit go/no-go decision on optional B2, optional D1 (`BVCert8`), and the revised M2 mission specification.

---

## 6. Explicitly Rejected or Deferred Strategies

1. **Buggy Euler identities from `d758c48`**: **REJECTED / CORRECTED** (both `2f_6+3f_7+f_5-f_3 = n-8+n_3-n_5` and `3f_3+2f_4+f_5-f_7 = 12-2n_3-n_4+n_5` failed on Danzer's configuration).
2. **Reusing the refuted arbitrary-triangle area assumption** (`Area(Δ) ≥ A_3(t_D)` for arbitrary side-`≥ t_D` triangles): **REJECTED** (`surveys/2026-12-07-tammes-17-assets-and-strategy.md`).
3. **Assuming general perimeter-near-`2pi` polygons have area near `2pi` (or ignoring internal rattlers in 7-gons)**: **REJECTED** (spherical lunes/digons refute the general area claim; M5 explicitly allows rattlers inside 7-gons).
4. **Treating the numerical `5.066 sr` heptagon-area estimate as proved**: **REJECTED**.
5. **Reusing M1's `m ≤ 6` projection (`~4.0 × 10^10` graphs, `~155 CPU-hours`) as an `m ≤ 7` budget, or extrapolating `N = 17` compute from the `n ≤ 14` pilot**: **REJECTED**.
6. **Implementing a `d = 13` SDP kernel verifier (`BVCert13`) in M6**: **REJECTED / DEFERRED** (very high cost; no SDP upper bound can eliminate 7-gons).
7. **Targeting global uniqueness of Danzer's configuration inside the optimal-value proof**: **DEFERRED**.
8. **Unsound partial-graph pruning**: **REJECTED**.

---

## 7. Reproducible Record of Bounded Algebraic & Regression Checks

All computations in this survey were small, bounded checks run with `/opt/homebrew/bin/python3` (`< 0.3 s` total wall time, `< 0.1 s` user CPU, `< 20 MiB` RSS; strictly separated from Lean-proved theorems):
1. **Corrected `ℤ` Euler identity check**: Exact integer check verified `2F = 4 + 2n - n_3 + n_5`, `2f_6 + 3f_7 + f_5 - f_3 = n_3 - n_5 - 8`, and `3f_3 + 2f_4 + f_5 - f_7 = 12 + 2n_4 + 4n_5` on Danzer `N = 17` (`38`, `-8`, `46`), Cube, Octahedron, Icosahedron, and Dodecahedron, and confirmed the `d758c48` buggy formulas gave `9 ≠ -8` and `-1 ≠ 46` on Danzer.
2. **A3 exact algebraic check**: Verified `1 + (10u^2 - 1)/9 - 2u = 2(5u - 4)(u - 1)/9 > 0` on `[3/5, 629/1000]`, `629/1629 < 2/5`, and `2(2(2/5)^2 - 1)^2 - 1 = -47/625 > -1/9` via exact `Fraction` arithmetic (and confirmed the 4×4 rhombus Gram determinant factorization on a sanity grid; Lean will prove the general polynomial identity directly via `ring`).
3. **Danzer `N = 17` regression check** at `u_D = 0.6280944150705`: Verified `n = 17, E = 34, F = 19`, degree counts `{3:4, 4:9, 5:4}`, face counts `{3:8, 4:11}`, vertex-face types `{(3,(4,4,4)):4, (4,(3,3,4,4)):6, (4,(4,4,4,4)):3, (5,(3,3,3,3,4)):2, (5,(3,3,4,4,4)):2}`, `adj5_in_rhom = 0`, `opp5_in_rhom = 1` (angle `90.770°`), and `f_3 + 2f_4 = 30 ≤ 32`.
