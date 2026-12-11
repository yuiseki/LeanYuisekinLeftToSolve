# Tammes N = 17: Mathematical Search-Space Reduction Research and M6 Strategy

Date: 2026-12-11
Authoring role: Gemini 4 Neon (under explicit requester permission for research investigation and M6 `DRAFT` design only; no independent audit, self-approval, or `READY` transition).
Implementation target repository (read-only during this survey): [`yuiseki/TammesContactGraphs`](https://github.com/yuiseki/TammesContactGraphs) (`main` `d2d3248ecf43c500ca5091a9d93de4c69a7899b3`).
Ledger repository: [`yuiseki/LeanYuisekinLeftToSolve`](https://github.com/yuiseki/LeanYuisekinLeftToSolve) (base `origin/main` `fab8f8dac78c4355f17d3ad00e4fa8a04a2a79d2`).

---

## 1. Executive Summary and Top-Level Goal Separation

With Missions M3 (`7db06b2a`), M4 (`6246136f`, local optimality only), and M5 mathematical success criteria SC1–SC3 (`d2d3248e`, PR #13, CI run `48669293853`) complete in `TammesContactGraphs`, we now possess a single kernel-verified completeness theorem `tammes17_m5_integrated_completeness` (`GlobalOpt/Completeness.lean`) proving that there exists a globally optimal 17-point spherical code `X_opt` with active contact map `M` satisfying `AdmissibleL17`:
- active vertex count `9 <= n <= 17`, rattler count `k = 17 - n <= 8`,
- active degrees in `{3, 4, 5}`, vertex 3-connectedness, `eulerChar = 2`,
- strictly convex spherical polygon faces of perimeter `< 2pi` and size `3 <= m <= 7`,
- every rattler strictly inside a unique open 6- or 7-gon face (`0` in 3-, 4-, and 5-gons),
- certified separation window `Real.arccos Danzer17.uD <= tammes17 < Real.arccos (3 / 5)` (`51.0903285516...° <= T(17) < 53.1301023542...°`, i.e., `3 / 5 < uOpt17 <= Danzer17.uD` with `157/250 <= Danzer17.uD <= 629/1000`).

However, running unpruned M2 enumeration directly against `AdmissibleL17` is premature:
1. The M1 Stage 0 projection (`~4.0 × 10^10` graphs, `~155 CPU-hours` Stage A alone; `docs/M1_STAGE0_AUDIT.md`) assumed `m <= 6` and **cannot** be reused for M5's proved `m <= 7` admissible family.
2. M5 deliberately preserved Fallbacks 1–3 (retaining 7-gons, no rattler-capacity bound beyond `k <= 8` and `3/4/5`-gon `= 0`, and zero local-pattern deletions).
3. Several **low-cost, purely algebraic or one-step geometric theorems** are already almost completely proved by existing M5 infrastructure and can prune massive swaths of `AdmissibleL17` before any large-scale enumeration is launched.

### Strict Separation of the Top-Level Mathematical Goal

`TammesContactGraphs/GlobalOpt/Attainment.lean` already establishes the exact equivalence (`ultimate_goal_iff_tammes17_eq`):
```lean
theorem ultimate_goal_iff_tammes17_eq :
    (∀ X : Fin 17 → Danzer17.E3, (∀ i, ‖X i‖ = 1) →
        ∃ i j : Fin 17, i ≠ j ∧ Danzer17.uD ≤ ⟪X i, X j⟫) ↔
      tammes17 = Real.arccos Danzer17.uD
```
Accordingly, the **primary mathematical target** is strictly **optimal-value determination** (`tammes17 = Real.arccos Danzer17.uD`), which only requires proving that *no* configuration can exceed `arccos Danzer17.uD` (or equivalently, that at least one optimal witness `X_opt`—specifically the minimal-edge unshiftable witness `p` from `exists_minEdge_optimal17`—satisfies `uOpt17 = Danzer17.uD`).

This is strictly weaker and cheaper than:
- enumerating **all** feasible contact graphs at `d = d_D`,
- classifying **all** global optima (including non-minimal-edge or shiftable configurations), or
- proving **global uniqueness** of Danzer's configuration up to `O(3)` and permutation.

**Future M2 Revision Proposal (not applied now)**: `problems/tammes-17/missions/M2-contact-graphs-17.md` remains untouched (`Status: DRAFT`) in this task. When M2 is later revised after M6, its mathematical target should be scoped strictly to **optimal-value determination** (`tammes17 = Real.arccos Danzer17.uD`) over the M6-pruned admissible family, rather than full classification of all contact graphs or global uniqueness.

---

## 2. Reference Asset Audit and Mandatory Positive Control

### Read-Only Reference Repositories Checked

| Repository | Verified HEAD SHA | Key Relevant Assets |
|---|---|---|
| `TammesContactGraphs` | `d2d3248ecf43c500ca5091a9d93de4c69a7899b3` | `GlobalOpt/Attainment.lean` (`ultimate_goal_iff_tammes17_eq`, `uOpt17_bounds`, `delsarte11_no_code_17`), `GlobalOpt/Normalization.lean` (`unshiftable_deg3_neighbor_at_most_one_edge` L516, `unshiftable_deg_ge_three` L360, `unshiftable_consecutive_angle_lt_pi` L443, `common_contact_neighbor_inner_ge` L1145), `GlobalOpt/ContactGeom.lean` (`cos_sphericalInteriorAngle_eq` L417, `cos_contact_corner_angle_le` L427, `contact_corner_angle_ge_alphaD` L457, `convex_quad_no_rattler` L901, `convex_pentagon_no_rattler` L1090), `GlobalOpt/SphericalFaces.lean` (`RotPolarOrdered` L1417, `initial_rotPolarOrdered` L1518, `deleteEdge_rotPolarOrdered` L1744, `exists_activeMap_aux` L2697, `exists_activeMap` L2731), `GlobalOpt/ConvexHullTriangulation.lean` (`hullTriMap_vertex_angle_sum_eq_two_pi` L3208), `GlobalOpt/Completeness.lean` (`AdmissibleL17`, `tammes17_m5_integrated_completeness`), `scripts/independent_class_filter.c`. |
| `LeanGeodesy` | `65757cd` | `Spherical/BachocVallentin.lean`, `BachocVallentinCert.lean` (`BVCert5`), `BachocVallentinCert6.lean` (`BVCert6`), `BachocVallentinCert8.lean` (`BVCert8`, `d_3 = 8, d_2 = 16`), `Tammes18BV8.lean` (`sphericalCode_three_upper_317_500`, `tammes_18_strict_upper_317_500`), `Legendre16.lean`. |
| `LeanVerifiedOptimization` | `e83f351` | Rational polynomial `IExpr` interval arithmetic (`decide +kernel`); no `sqrt`/`sin`/`cos`/`arccos`/division; naive leaf refutation (`tammes3_reduced` 110 leaves, `square3_points` 468 leaves took ~13 s / 2.3 GB). |
| `LeanGeometricRigidity` | `cc5d228` | `firstOrder_isolation`, `spherical_slice_jammed` (already reused in M4). |

### Mandatory Positive Control: Danzer's `N = 17` Contact Graph (`X_D`)

Any proposed pruning condition **must** be satisfied by Danzer's optimal candidate `X_D` (at `u_D ≈ 0.6280944150705`, `d_D ≈ 51.090329°`), since `X_D` is itself an unshiftable minimal-edge contact graph at `u_D`. A bounded numerical check (`0.05 s` CPU, `/opt/homebrew/bin/python3`, separated from Lean proofs) on `X_D`'s exact `C_{2v}` orbit equations (`scripts/verify_danzer17_algebra.py`) confirms:
- **Vertices / edges / faces**: `n = 17` (`k = 0` rattlers), `E = 34`, `F = 19` (`8` triangles, `11` rhombi).
- **Degree counts**: `n_3 = 4`, `n_4 = 9`, `n_5 = 4`.
- **Vertex-face incidence types `(deg, sorted incident face sizes)`**:
  - `(3; 4, 4, 4)`: 4 vertices (all four degree-3 vertices touch **three rhombi**; zero touch a triangle).
  - `(4; 3, 3, 4, 4)`: 6 vertices.
  - `(4; 4, 4, 4, 4)`: 3 vertices.
  - `(5; 3, 3, 3, 3, 4)`: 2 vertices (the rhombus corner angle at these two deg-5 vertices is **`90.770°`**, and they sit **opposite** each other on the same rhombus `[5, 4, 5, 4]` with angles `[90.770°, 115.039°, 90.770°, 115.039°]`).
  - `(5; 3, 3, 4, 4, 4)`: 2 vertices (rhombus corner angles `73.760°` and `77.865°`).
- **Adjacent degree-5 edges**: 2 edges total, **both inside triangles**; **`0` adjacent degree-5 pairs on any rhombus** (`adj5_in_rhom = 0`), while `1` opposite degree-5 pair on a rhombus (`opp5_in_rhom = 1`).

**Critical guardrail from the positive control**:
- A degree-5 vertex *can* have a rhombus corner `> 90°` (`90.770°` in `X_D`), and two degree-5 vertices *can* be opposite on a rhombus or adjacent across a triangle edge.
- Every prohibition proposed in Track A below has been checked against `X_D` and passes with strictly zero conflict.

---

## 3. Detailed Research Findings by Track (Tracks A–E)

### Track A (Highest Priority): Local Combinatorial Prohibitions

#### A1. Exposure of `unshiftable_deg3_neighbor_at_most_one_edge` into `AdmissibleL17`
- **Existing asset**: `TammesContactGraphs/GlobalOpt/Normalization.lean:516` ALREADY proves `unshiftable_deg3_neighbor_at_most_one_edge`: if `0 < u < 1`, `contactDeg p u v = 3`, `¬ IsShiftable p u v`, and `x, y, z ∈ contactNeighbors p u v` are pairwise distinct, then `⟪p x, p y⟫ = u` and `⟪p x, p z⟫ = u` yield `False`.
- **Combinatorial consequence**: Every degree-3 vertex `v` in `M` has **at most one edge among its 3 neighbors** (no `K_4 - e` centered at `v`). Equivalently, **at most one incident face at a degree-3 vertex can be a triangle** (two triangles at `v` would share a neighbor `x` adjacent to both `y` and `z`).
- **Gap**: This theorem is proved in `Normalization.lean` and all hypotheses are already held by `AdmissibleL17`, yet it is neither packaged into `AdmissibleL17` nor checked in `scripts/independent_class_filter.c`.
- **Cost / impact**: Negligible Lean cost (~20–40 lines to wire into `Completeness.lean` and translate into combinatorial-map face/adjacency form). Immediately eliminates all degree-3 vertices incident to 2 or 3 triangles.

#### A2. Active-Map Vertex Angle Sum `= 2pi` (Key Gateway Theorem)
- **Primary source discovery (`SphericalFaces.lean`)**:
  - `exists_activeMap_aux` (`SphericalFaces.lean:2697`) **already maintains `RotPolarOrdered (activeCorePts p) G.M`** as an inductive invariant from `initial_rotPolarOrdered` (`L1518`, proved using `hullTriMap_vertex_angle_sum_eq_two_pi` from `ConvexHullTriangulation.lean:3208`) through every non-contact edge deletion (`deleteEdge_rotPolarOrdered`, `L1744`, called inside `deleteEdge_geometricFaceMap`, `L2310`).
  - `exists_activeMap_aux` and `exists_activeMap` (`L2731`) simply drop `RotPolarOrdered` from their existential return signature!
- **Proof path for `activeMap_vertex_angle_sum_eq_two_pi`**:
  1. Add `RotPolarOrdered (activeCorePts p) M` to the return conjunction of `exists_activeMap_aux` and `exists_activeMap` (trivial 5-line signature extension).
  2. For any vertex `v` in a map satisfying `RotPolarOrdered q M` and `StrictlyConvexSphPoly` on every face, the `k = M.vertexDeg v` outgoing darts `(M.rot ^ i) d₀` have strictly increasing polar angles `θ_0 < θ_1 < ... < θ_{k-1}` in `[0, 2pi)`. Each consecutive angular gap `Δ_i = θ_{i+1} - θ_i` (with wrap-around `2pi + θ_0 - θ_{k-1}`) lies in `(0, pi)` (by strict convexity of the face between darts `i` and `i+1`) and equals `sphericalInteriorAngle (q v) (q w_i) (q w_{i+1})`.
  3. The telescoping sum `∑_{i=0}^{k-1} Δ_i = 2pi` immediately proves:
     $$\sum_{d : M.\text{src}\, d = v} \text{sphericalInteriorAngle}(q\, v, q\, w(d), q\, w(M.\text{rot}\, d)) = 2\pi.$$
- **Cost**: Very low (~60–120 lines in Lean, reusing `inner_sphericalCross_frame_sin` at `SphericalFaces.lean:1443` and `contact_corner_angle_ge_alphaD` at `ContactGeom.lean:457`).
- **Strategic role**: Unlocks ALL of A3, A4, and Track C angle-sum inequalities.

#### A3. Spherical Rhombus Gram-Matrix Identity & No Adjacent Degree-5 Vertices on a Rhombus
- **Exact algebraic identity** (verified on a `5 × 4 × 4` exact rational grid in Python, uniquely determining the degree `(4, 2, 2)` polynomial):
  For any four unit vectors `a, b, c, e ∈ S²` forming a spherical rhombus of side cosine `u` (`a·b = b·c = c·e = e·a = u`) with diagonal inner products `x = a·c` and `y = b·e`:
  $$\det \operatorname{Gram}(a, b, c, e) = (1 - x)(1 - y)\bigl((1 + x)(1 + y) - 4u^2\bigr) = 0.$$
  Since `a ≠ c` and `b ≠ e` (`x, y < 1`), this forces the **exact rhombus diagonal identity**:
  $$(1 + x)(1 + y) = 4u^2.$$
  Using `cos_sphericalInteriorAngle_eq` (`ContactGeom.lean:417`), the interior angles satisfy:
  $$\cos \theta_a = \cos \theta_c = \frac{y - u^2}{1 - u^2}, \qquad \cos \theta_b = \cos \theta_e = \frac{x - u^2}{1 - u^2}.$$
- **Universal rhombus interior-angle upper bound** (algebraic corollary of `x ≤ u`):
  Because `a, c` are distinct points of a spherical code at threshold `u`, `x ≤ u`, so `1 + y = 4u^2 / (1 + x) ≥ 4u^2 / (1 + u)`, which simplifies **identically** to:
  $$\cos \theta_a \ge \frac{u^2 - 2u - 1}{(1 + u)^2} = 2\left(\frac{u}{1 + u}\right)^2 - 1 = \cos(2\alpha(u)), \qquad \theta_a \le 2\alpha(u),$$
  where $\alpha(u) = \arccos\!\bigl(\frac{u}{1 + u}\bigr)$ is the equilateral triangle angle (`contact_corner_angle_ge_alphaD`).
- **Degree-5 corner angle upper bound** (from A2 + `contact_corner_angle_ge_alphaD`):
  For `u ∈ (3/5, 629/1000]`, $\alpha(u) \in [67.2863^\circ, 67.9757^\circ]$ (strictly `> 67.28°`, hence comfortably `> 66°`). At any degree-5 vertex `v`, the sum of the 5 face corners is `2pi`, and each of the other 4 corners is `≥ α(u)`, so every corner `θ` at a degree-5 vertex satisfies:
  $$\theta \le 2\pi - 4\alpha(u) \le 90.8548^\circ < 96^\circ, \qquad \cos \theta > -\frac{1}{9} \quad (\text{in fact } \cos \theta > -0.015).$$
- **Prohibition theorem (`no_adjacent_deg5_in_rhombus`)**:
  If two **adjacent** vertices `a, b` of a 4-face (rhombus) both have degree 5, then both $\cos \theta_a \ge -1/9$ and $\cos \theta_b \ge -1/9$, so:
  $$x = u^2 + (1 - u^2)\cos\theta_b \ge u^2 - \frac{1 - u^2}{9}, \qquad y \ge u^2 - \frac{1 - u^2}{9}.$$
  Across the entire interval `u ∈ (3/5, 629/1000]`, exact rational arithmetic gives:
  $$(1 + x)(1 + y) - 4u^2 \ge \left(1 + \frac{10u^2 - 1}{9}\right)^2 - 4u^2 \ge +0.1823 > 0,$$
  contradicting `(1 + x)(1 + y) = 4u^2`! (The exact square-rhombus threshold $x = y$ occurs at $\theta_{\text{sq}} = \arccos(-(1-u)/(1+u)) \in [103.16^\circ, 104.48^\circ]$, giving a `> 12°` safety margin.)
- **Danzer `N = 17` positive control**: `adj5_in_rhom = 0` (`PASS`).

#### A4. Systematized Low-Cost, High-Impact Local Prohibitions (Degrees 3–5, Faces 3–7)

Combining A2 (`vertex_angle_sum = 2pi`), `contact_corner_angle_ge_alphaD` ($\theta \ge \alpha(u)$), the exact triangle angle $\theta_{\triangle} = \alpha(u)$, and the exact rhombus upper bound $\theta_{\diamond} \le 2\alpha(u)$ from A3, note that across the entire certified window `u ∈ (3/5, 629/1000]`:
$$5\alpha(u) \le 5 \cdot \arccos(3/8) \approx 339.878^\circ < 360^\circ = 2\pi.$$
Because every triangle contributes $\alpha(u)$ and every rhombus contributes at most $2\alpha(u)$, **any vertex whose incident faces are all triangles and rhombi with weighted sum `(1 · #triangles + 2 · #rhombi) ≤ 5` is strictly impossible!**

This single 10-line corollary eliminates **five** vertex-face incidence patterns at once (all passing the Danzer `N = 17` positive control):

| Pattern `(deg; incident faces)` | Angle-sum upper bound on `u ∈ (3/5, 629/1000]` | Proof mechanism | In Danzer `N = 17`? |
|---|---|---|---|
| `(5; 3, 3, 3, 3, 3)` | `5 α(u) < 339.88° < 360°` | A2 + `5α < 2π` | No (`0`) |
| `(4; 3, 3, 3, 3)` | `4 α(u) < 271.91° < 360°` | A2 + `4α < 2π` | No (`0`) |
| `(4; 3, 3, 3, 4)` | `3 α(u) + 2 α(u) = 5 α(u) < 339.88° < 360°` | A2 + A3 (`θ_rhom ≤ 2α`) + `5α < 2π` | No (`0`) |
| `(3; 3, 3, k)` (`k ∈ {3..7}`) | Forbidden combinatorially | A1 (`unshiftable_deg3_neighbor_at_most_one_edge`) | No (`0`) |
| `(3; 3, 4, 4)` | `α(u) + 2(2α(u)) = 5 α(u) < 339.88° < 360°` | A2 + A3 (`θ_rhom ≤ 2α`) + `5α < 2π` | No (`0`) |

In addition:
- **Adjacent-to-deg-5 rhombus angle lower bound** (corollary of A3): On any rhombus `(a, b, c, e)` where `deg(a) = 5`, `θ_a ≤ 2π - 4α(u) < 90.86°` forces the adjacent corner `θ_b ≥ 114.88°` (on `u ≤ 629/1000`). This immediately implies `deg(b) ≠ 5` (A3), and also constrains deg-4 vertices touching multiple triangles and a rhombus adjacent to a deg-5 vertex:
  - At a degree-4 vertex `b` with `(4; 3, 3, 4, 4)`, if BOTH rhombi are adjacent to degree-5 vertices at `b`, then `2α(u) + 2(114.88°) = 364.33° > 360°`! Wait — let's check if `(4; 3, 3, 4, 4)` with BOTH rhombi having an adjacent deg-5 vertex at `b` is strictly impossible: at `u = 629/1000`, `2 * 67.286° + 2 * 114.887° = 364.346° > 360°`! (And in Danzer `N = 17`, `Rhombus 18` has `[5, 4, 5, 4]` with angle `115.039°`, and each deg-4 vertex on it has its other rhombus with angle `110.346°` or `77.865°`, NOT two deg-5-adjacent rhombi + two triangles!) This is a clean optional A4 bonus theorem (verify against `X_D` before formalizing).
- **Non-prohibition check**: `(4; 3, 3, 3, k)` for `k ≥ 5` is *not* ruled out by `5α < 2π` because a convex 5-gon corner can approach `180°`. We strictly do not claim it.

---

### Track B: Heptagon (`m = 7`) and Rattler Constraints

#### B1. Interval Split at `d = 2pi / 7` (`≈ 51.428571°`, `cos(2pi/7) ≈ 0.6234898`)
- **Key observation**: M5's `face_perimeter_lt_two_pi` proves that every face of length `L` satisfies `L * tammes17 < 2pi`.
- Therefore, **splitting the certified interval `tammes17 ∈ [arccos uD, arccos (3/5))` (`[51.0903°, 53.1301°)`) at `2pi / 7 ≈ 51.4286°`** yields two completely clean regimes with **zero new geometry**:
  1. **Upper regime `tammes17 ∈ [2pi/7, arccos(3/5))` (`uOpt17 ∈ (3/5, cos(2pi/7)]`)**:
     `7 * tammes17 ≥ 2pi`, which contradicts `face_perimeter_lt_two_pi` for any 7-gon! Thus **`m ≤ 6` is unconditionally proved on this entire regime** (covering `~83.4%` of the angular width of `[d_D, arccos(3/5))`).
  2. **Narrow lower regime `tammes17 ∈ [arccos uD, 2pi/7)` (`uOpt17 ∈ (cos(2pi/7), uD]`, width only `0.3382°`)**:
     7-gons are still permitted by perimeter `< 2pi` alone, **but** the side length is trapped in a razor-thin `0.3382°` band `[51.0903°, 51.4286°]` (`u ∈ (0.6234898, 0.62854]`)!
- **Strategic value**:
  - Immediately separates the `m ≤ 6` search from the `m = 7` search.
  - Inside the `0.3382°` lower band, every geometric bound (angles, cap areas, 7-gon perimeter surplus `2pi - 7d < 2.368°`, and B&B intervals) becomes drastically tighter!
  - Even better: if Track D later proves `T(17) < 2pi/7` (note Hashimoto 2026's unformalized `d = 13` SDP bound is `51.54865° > 51.42857°`, so even `d = 13` SDP does *not* cross `2pi/7`!), the split remains essential because **no known 3-point SDP bound crosses `2pi/7`**.

#### B2. Re-Evaluating Heptagon (`m = 7`) Elimination Safely
- **Explicitly rejected prior attempt**: The earlier `surveys/2026-12-07-tammes-17-assets-and-strategy.md` refuted the naive assumption `Area(Δ) ≥ A_3(t_D)` for arbitrary side-`≥ t_D` triangles (`0.20039 < 0.38262` at `(t_D, t_D, 100°)`). That assumption must **never** be reused, and the numerical `5.066 sr` heptagon-area estimate must **never** be treated as a proved theorem.
- **Viable rigorous approaches to eliminate (or severely restrict) 7-gons in the narrow band `d ∈ [d_D, 2pi/7)`**:
  1. **Perimeter-deficit / near-equatorial rigidity**: In the narrow band `d ∈ [51.0903°, 51.4286°]`, any convex 7-gon has perimeter `7d ∈ [357.63°, 360°)`, leaving a total perimeter deficit `2pi - 7d < 2.368°`. A strictly convex spherical polygon whose perimeter is within `2.37°` of a great circle `2pi` is forced to lie in a tiny tubular neighborhood of a great circle (almost a full hemisphere, area `≈ 2pi ≈ 6.283 sr`, leaving `≈ 2pi` for all remaining `10` points!).
  2. **Exact hemispherical / cap-packing contradiction**: If a convex 7-gon has area `> 2pi - ε` (e.g., proved rigorously via polar duality or Crofton/Gauss-Bonnet on the dual spherical polygon of diameter `< 2.37°`), then the complement of the 7-gon + its 7 boundary caps leaves strictly less area than needed to pack the remaining `10` vertices (active + rattlers) at separation `d_D` (`10` caps of radius `d_D/2` require `10 × 0.6142 = 6.142 sr`, plus boundary-cap overlap!).
  3. **Fallback preservation**: Until such a polar-duality / hemisphere-area proof is formally completed in Lean, **M5 Fallback 1 (`m ≤ 7`) remains intact**—specifically restricted by B1 to the `0.3382°` narrow band `d ∈ [d_D, 2pi/7)`.

#### B3. Rattler Capacity Bounds
- **Already proved in M5**:
  - `convex_quad_no_rattler` (`ContactGeom.lean:901`): 4-gon holds `0` rattlers.
  - `convex_pentagon_no_rattler` (`ContactGeom.lean:1090`): 5-gon holds `0` rattlers.
  - `rattler_mem_unique_six_or_seven_face` (`RattlerFaces.lean`): every rattler lies in a unique open 6- or 7-gon face; total rattlers `k ≤ 8` (`n ≥ 9`).
- **Candidate strengthening**:
  1. **6-gon rattler capacity `≤ 1`**: A convex 6-gon of side `d ∈ [d_D, arccos(3/5))` has perimeter `6d < 318.8°`. Placing two rattlers `r_1, r_2` inside it at distance `≥ d` from each other and from all 6 vertices forces a minimum-perimeter or area contradiction (analogous to `convex_pentagon_no_rattler` or via Voronoi/cap-area lower bound inside the 6-gon).
  2. **Total rattler bound tightening (`k ≤ 3` or `k ≤ 2`)**: Once 6-gon capacity `≤ 1` (and 7-gon capacity `≤ 2` or 7-gon elimination via B2) is proved, Euler's formula immediately bounds `f_6 + f_7` as a function of `n` (see Track C), slashing `n ∈ [9, 17]` to a much smaller range (e.g., `n ≥ 14` or `n ≥ 15`).
  3. **Fallback preservation**: M5 Fallback 2 (`k ≤ 8`, `3/4/5`-gon `= 0`) remains the baseline until each capacity lemma is formally proved in Lean.

---

### Track C: Aggregate Combinatorial & Geometric Inequalities

On any active contact map `M` with `n` active vertices (`n = n_3 + n_4 + n_5`), `k = 17 - n` rattlers, `E` edges, and `F = ∑_{j=3}^7 f_j` faces (`2E = 3n_3 + 4n_4 + 5n_5 = ∑_{j=3}^7 j f_j`, `n - E + F = 2`), pure linear combinations of Euler's formula yield **zero-cost exact integer invariants** directly usable in any enumerator or filter:

1. **Euler–degree–face identity** (combining `6(n - E + F) = 12` with `2E = ∑ i n_i = ∑ j f_j`):
   $$2n_3 + n_4 - n_5 + 3f_3 + 2f_4 + f_5 - f_7 = 12 \quad \text{(or equivalently } 3f_3 + 2f_4 + f_5 - f_7 = 12 - 2n_3 - n_4 + n_5\text{)}$$
   and multiplying `4(n - E + F) = 8` by `1` gives the **quadrangulation balance identity**:
   $$n_3 - n_5 + f_3 - f_5 - 2f_6 - 3f_7 = 8 - n \quad\Longleftrightarrow\quad 2f_6 + 3f_7 + f_5 - f_3 = n - 8 + n_3 - n_5.$$
   Even cleaner, from `n - E + F = 2` and `2E = 3n_3 + 4n_4 + 5n_5`:
   $$2F = 4 + n_3 + 2n_4 + 3n_5 = 4 + 2n - n_3 + n_5.$$
2. **Rattler-hosting face lower bound** (already implied by M5):
   - If `k = 17 - n > 0`, then `f_6 + f_7 ≥ 1` (already proved!).
   - With Track B3 (`6-gon ≤ 1 rattler` and `7-gon ≤ c_7` rattlers), `f_6 + c_7 f_7 ≥ 17 - n`.
   - Combined with `∑_{j=3}^7 j f_j = 2E ≤ 5n`, this places a sharp lower bound on `n` and upper bound on `f_6, f_7`.
3. **Global spherical area identity** (via Girard's theorem + A2):
   $$\sum_{F} \operatorname{Area}(F) = 4\pi, \qquad \operatorname{Area}(F) = \Bigl(\sum_{v \in F} \theta_{F, v}\Bigr) - (|F| - 2)\pi.$$
   Wait: summing Girard's formula over all faces and using A2 (`∑_{F ∋ v} θ_{F, v} = 2π` at every vertex `v`) gives `∑ Area(F) = 2π n - (2E - 2F)π = 2π(n - E + F) = 4π` (Gauss–Bonnet consistency check!). More usefully, bounding individual face areas from below:
   - Every triangle has **exact** area `A_3(u) = 3α(u) - π ≥ 0.38262 sr` (`u ≤ 629/1000`).
   - Every rhombus has area `2(θ_a + θ_b) - 2π`, bounded below by the square-rhombus area? **Careful!** Check whether the minimum area of a spherical rhombus of side `d` is achieved at the degenerate limit `θ_a → α(u), θ_b → 2α(u)` (`Area → 2 A_3(u) = 6α(u) - 2π ≈ 0.76524 sr`), which is **strictly positive**! Indeed, any rhombus splits along its shorter diagonal (which has length `≥ d`!) into two isosceles triangles of sides `(d, d, c)` with `c ≥ d`, and in fact by `cos θ_a + cos θ_b` or direct differentiation of `θ_a + θ_b` along `(1+x)(1+y) = 4u^2`, the minimum of `θ_a + θ_b` on `x, y ≤ u` is attained at the boundary `x = u` or `y = u`, where `Area(rhombus) = 2 A_3(u)`! (This is a clean, exact 1D calculus lemma in Lean — unlike arbitrary triangles, a **spherical rhombus** of side `d` with both diagonals `≥ d` DOES satisfy `Area(rhombus) ≥ 2 A_3(d)`!).
   - Combining `Area(Δ) = A_3(u)`, `Area(◇) ≥ 2 A_3(u)`, and `Area(F) > 0` gives an immediate exact upper bound on `f_3 + 2 f_4`! (At `u_D`, `4π / A_3(u_D) = 32.843`, so `f_3 + 2f_4 ≤ 32`; in Danzer `N = 17`, `f_3 + 2f_4 = 8 + 22 = 30 ≤ 32` — **tight to within 2 triangles!**).

---

### Track D: Stronger Certified SDP Upper Bounds (`LeanGeodesy` `BVCert8` vs `d = 13`)

- **Current Lean-proved upper bound**: `T(17) < arccos(3/5) ≈ 53.1301°` via degree-11 Delsarte (`delsarte11_no_code_17`, `Attainment.lean:183`).
- **Existing `LeanGeodesy` verifier**: `BVCert8` (`BachocVallentinCert8.lean`, `d_3 = 8`, `d_2 = 16`, already used in `Tammes18BV8.lean` to prove `T(18) < 50.655°` with `decide` in the Lean kernel, zero `native_decide`).
- **Applicability of `BVCert8` to `N = 17`**:
  - `BVCert8` is **directly reusable with zero verifier changes** for `N = 17`: one only needs a rational degree-8 three-point SDP certificate showing `bound < 17` at some rational `s ∈ (3/5, u_D)`.
  - Expected bound from `d_3 = 8` three-point SDP for `N = 17`: roughly `~51.6°–51.8°` (between Delsarte's `53.13°` and Hashimoto's `d = 13` bound `51.54865°`).
- **Crucial cost-benefit analysis**:
  1. **Does `BVCert8` eliminate 7-gons (`m = 7`)?** **NO.** The 7-gon threshold is `2pi/7 ≈ 51.42857°`. Even Hashimoto 2026's `d = 13` SDP bound (`51.54865°`) is **strictly above `2pi/7`**, so **neither `BVCert8` nor a new `d = 13` SDP verifier can eliminate 7-gons**!
  2. **Does `BVCert8` unlock any new Track A prohibitions?** **NO.** All of Track A1, A2, A3 (`adj5_in_rhom`), and A4 (`5α < 2π`, giving the 5 forbidden vertex-face patterns) ALREADY hold on the entire existing interval `u ∈ (3/5, 629/1000]` with huge margins (`+0.182` for A3, `20°` for `5α < 2π`)!
  3. **Where *does* `BVCert8` help?** It shrinks the `m ≤ 6` upper regime `[2pi/7, d_hi)` from `[51.43°, 53.13°)` (`1.70°` wide) to `[51.43°, ~51.7°)` (`~0.3°` wide), which accelerates interval B&B in M2 if the upper regime becomes a computational bottleneck.
  4. **Verdict on a new `d = 13` SDP verifier**: **DEFER / REJECT for M6.** Building a `d = 13` (`2d = 26`) Lean kernel verifier would require enormous formalization and kernel-checking effort (hundreds of KB of rational SOS blocks, `Legendre26`, `BVCert13`) while still failing to cross `2pi/7 ≈ 51.4286°`. If an SDP tightening is ever needed after Tracks A–C, reuse existing `BVCert8` (`d_3 = 8`) first.

---

### Track E: Certified Enumeration & Pruning Architecture (M2 Interface Design)

To avoid the M1/M2 compute bottleneck and close the **filter soundness vs. enumerator completeness** gap, we compare six architectures:

1. **Raw `plantri` + post-filtering (current M1 baseline)**:
   - *Pros*: Reuses mature `plantri -p`.
   - *Cons*: Generates `~4 × 10^10` graphs at `n = 17, m ≤ 6` (and far more for `m ≤ 7`) before discarding almost all of them. Post-filter checks soundness of filtering, **not** completeness of `plantri`.
2. **Generator-time pruning inside `plantri` (custom `plantri` plugin / `FILTER` callback)**:
   - *Pros*: Prunes partial subgraphs during recursive expansion, avoiding materializing dead branches.
   - *Cons*: **Partial-graph pruning soundness hazard** — a pruning rule that is sound for *complete* graphs (e.g., `deg(v) ≥ 3` or "no `(3; 3,4,4)`") is **NOT** automatically sound on *partial* graphs during generation unless it is **monotone** under the generator's edge/vertex addition operations! Every generator-time rule must be formally audited for partial-graph monotonicity.
3. **Rotation-system constrained enumeration (direct face-by-face / dual-graph construction)**:
   - *Pros*: For `Tammes N = 17`, the dual graph `M*` has vertices of degrees `3..7`, faces of degrees `3..5`, and Track A's forbidden patterns (`(5; 3^5)`, `(4; 3^4)`, `(4; 3^3 4)`, `(3; 3,3,*)`, `(3; 3,4,4)`, adjacent deg-5 in a rhombus) become **local degree/adjacency constraints on faces of `M*`**! Building `M` (or `M*`) directly by canonical augmentation with Lean-verified monotone invariants lets us both prune early *and* certify completeness of a small, self-contained enumerator.
4. **CSP / SAT encoding of combinatorial maps (for small/medium `n` or narrow regimes)**:
   - *Pros*: Naturally encodes all Track A local prohibitions + Track C linear integer inequalities (`n_3, n_4, n_5, f_3..f_7`) simultaneously; DRAT/LRAT proof logging gives machine-checkable **unsatisfiability / completeness** certificates for empty strata!
   - *Cons*: Symmetry breaking (graph isomorphism) is non-trivial for `n = 17` without canonical ordering constraints.
5. **Local subconfiguration infeasibility reuse (memoized Gram/angle certificates)**:
   - *Pros*: Many surviving graphs share the same infeasible local 6–9 vertex patches (e.g., a 5-gon or 6-gon surrounded by specific triangles/rhombi). Proving a small catalog of infeasible patches once in Lean eliminates thousands of graphs in `O(1)` subgraph matching.
6. **Exact Gram / interval Branch-and-Bound (`LeanVerifiedOptimization`)**:
   - *Pros*: Already kernel-verified in Lean 4 for rational polynomials (`IExpr`).
   - *Cons*: `IExpr` lacks `sqrt`/`cos`/`arccos`/division, and naive leaf refutation scales poorly (`468` leaves took `~13 s / 2.3 GB`). Therefore, `LeanVerifiedOptimization` should be used **only after** Tracks A–C + local patch elimination have reduced surviving candidates to a small set, and formulated purely in **inner-product / Gram-matrix polynomial coordinates** (`u, x_ij` with `det(Gram) = 0`, zero trig functions!).

**Soundness vs. Completeness Separation Principle**:
- Every Track A/B/C theorem proved in Lean guarantees **filter soundness** (no optimal active contact map is ever discarded).
- **Enumerator completeness** (that every graph in the pruned `AdmissibleL17` class is actually visited) is a *separate* obligation that must be satisfied either by a formally verified enumerator/SAT-UNSAT certificate or by an explicitly audited canonical-generation proof in M2.

---

## 4. Candidate Evaluation Matrix (10 Columns)

*Note on reduction estimates*: No unmeasured reduction percentages are fabricated. Reductions are labeled `Unmeasured (requires pilot)` with qualitative scope until measured on a bounded M6c pilot.

| ID / Candidate | Track | Mathematical Statement (Scope) | Valid on `u ∈ (3/5, uD]`? | Danzer `N=17` Control | Existing Assets Reused | Est. Lean Cost | Search-Space Impact | Risk / Failure Mode | Priority / Phase |
|---|---|---|---|---|---|---|---|---|---|
| **A1** `admissible_deg3_at_most_one_tri` | A | Every deg-3 vertex in `M` has `≤ 1` edge among its 3 neighbors (`≤ 1` incident triangle). | Yes (already proved) | Pass (`0` tri at deg-3) | `Normalization.lean:516` (`unshiftable_deg3_neighbor_at_most_one_edge`) | Very Low (~30 LOC) | High (kills all `K_4 - e` at deg-3); unmeasured % | None (already proved) | **P0 / M6a** |
| **A2** `activeMap_vertex_angle_sum_eq_two_pi` | A | At every vertex `v` of `M`, sum of incident face corner angles equals `2pi`. | Yes | Pass | `SphericalFaces.lean` (`RotPolarOrdered` already in `exists_activeMap_aux`) | Low (~80–120 LOC) | Gateway (enables A3, A4, C) | Minor: matching `faceCyclePoly` corners to `M.rot` gaps | **P0 / M6a** |
| **A3** `no_adjacent_deg5_in_rhombus` | A | No 4-face (rhombus) has two adjacent deg-5 vertices; proves `(1+x)(1+y)=4u^2` and `θ_rhom ≤ 2α(u)`. | Yes (`+0.182` margin) | Pass (`adj5=0`, `opp5=1`) | A2, `ContactGeom.lean:417,457` | Low (~120–180 LOC) | Very High (kills adjacent deg-5 rhombi + gives `θ_rhom ≤ 2α`); unmeasured % | Low (pure algebra + 1D trig bound) | **P0 / M6a** |
| **A4a** `no_five_triangles_at_deg5` & `no_four_triangles_at_deg4` | A | Forbids `(5; 3^5)` and `(4; 3^4)` via `5α(u) < 2pi`. | Yes (`20°` margin) | Pass (`0`) | A2, `ContactGeom.lean:457` | Very Low (~40 LOC) | High (kills all-triangle stars); unmeasured % | None | **P0 / M6a** |
| **A4b** `no_three_tri_one_rhom_at_deg4` & `no_one_tri_two_rhom_at_deg3` | A | Forbids `(4; 3^3 4)` and `(3; 3, 4, 4)` via `θ_rhom ≤ 2α(u)` and `5α(u) < 2pi`. | Yes (`20°` margin) | Pass (`0`) | A2, A3 (`θ_rhom ≤ 2α`) | Very Low (~50 LOC) | Very High (forces deg-3 to `(4,4,4)` or `≥ 5`-gon!); unmeasured % | None | **P0 / M6a** |
| **B1** `interval_split_two_pi_div_seven` | B | Splits `tammes17` into `[2pi/7, arccos(3/5))` (`m ≤ 6` proved!) and `[arccos uD, 2pi/7)` (`0.338°` band). | Yes | Pass (`d_D < 2pi/7`) | `face_perimeter_lt_two_pi` (`RattlerFaces.lean`) | Very Low (~40 LOC) | Very High (eliminates 7-gons on 83.4% of interval); unmeasured % | None | **P1 / M6b** |
| **B3** `convex_hexagon_at_most_one_rattler` | B | Every strictly convex 6-gon face holds `≤ 1` rattler (tightening M5 Fallback 2). | Expected Yes (needs proof) | Pass (`f_6 = 0`) | `ContactGeom.lean:901,1090` (`convex_pentagon_no_rattler`) | Medium (~200–400 LOC) | High (bounds `k ≤ f_6 + c_7 f_7`); unmeasured % | Medium (geometric case split) | **P1 / M6b** |
| **C1** `euler_degree_face_identities` & `rhombus_area_ge_two_tri` | C | Exact Euler linear identities + `Area(◇) ≥ 2 A_3(u)` ⇒ `f_3 + 2 f_4 ≤ 32`. | Yes (needs 1D calc for `◇`) | Pass (`f_3+2f_4 = 30 ≤ 32`) | A2, A3, `eulerChar = 2` | Low–Medium (~100–200 LOC) | Medium–High (global pruning of `(n_i, f_j)` vectors); unmeasured % | Low (boundary min of `θ_a + θ_b`) | **P1 / M6c** |
| **B2** `no_heptagon_in_narrow_band` | B | Eliminates `m = 7` on `[d_D, 2pi/7)` via near-equatorial perimeter deficit (`< 2.37°`) + hemisphere/cap area. | Expected Yes (open proof) | Pass (`f_7 = 0`) | B1, `face_perimeter_lt_two_pi`, `CapAreaAll.lean` | High (~400–800 LOC) | Very High (restores global `m ≤ 6`); unmeasured % | High (rigorous polar-duality / overlap bound) | **P2 / M6d** |
| **D1** `tammes17_bv8_upper_bound` | D | Reuse `LeanGeodesy` `BVCert8` (`d_3 = 8`) to tighten `d_hi` from `53.13°` to `~51.7°`. | Yes (external SDP cert) | Pass (`d_D ≈ 51.09°`) | `LeanGeodesy/BachocVallentinCert8.lean` | Medium (cert gen + `decide` build) | Low–Medium (does NOT cross `2pi/7`; shrinks B&B box) | Medium (kernel build RAM/time) | **P2 / M6d** |
| **D2** New `d = 13` SDP verifier (`BVCert13`) | D | Formalize Hashimoto 2026 `d = 13` (`51.54865°`). | N/A | Pass | None (`Legendre26` missing) | Very High (>3000 LOC) | Low (still `> 2pi/7`!) | High (huge effort, no qualitative gain) | **REJECT / DEFER** |

---

## 5. Recommended Execution Order (Sub-Phases `M6a`–`M6d`)

1. **`M6a` (Immediate Local Prohibitions — Highest ROI, Lowest Cost)**:
   - Wire A1 (`unshiftable_deg3_neighbor_at_most_one_edge`) into `AdmissibleL17`.
   - Expose `RotPolarOrdered` from `exists_activeMap` and prove A2 (`activeMap_vertex_angle_sum_eq_two_pi`).
   - Prove A3 (rhombus Gram identity `(1+x)(1+y) = 4u^2`, `θ_rhom ≤ 2α(u)`, and `no_adjacent_deg5_in_rhombus`).
   - Prove A4 (`5α(u) < 2pi` ⇒ forbids `(5; 3^5)`, `(4; 3^4)`, `(4; 3^3 4)`, `(3; 3,4,4)`).
   - Package into `AdmissibleL17Pruned` (preserving backward compatibility with M5's `AdmissibleL17`).
2. **`M6b` (Interval Split & Rattler Capacity)**:
   - Prove B1 (interval split at `2pi/7`: `m ≤ 6` on `[2pi/7, arccos(3/5))`, narrow `0.338°` band on `[arccos uD, 2pi/7)`).
   - Prove B3 (`convex_hexagon_at_most_one_rattler` and resulting active-vertex lower bound; keep M5 Fallback 2 if blocked).
3. **`M6c` (Aggregate Inequalities & Small Measurement Pilot)**:
   - Prove C1 (Euler linear identities + `Area(◇) ≥ 2 A_3(u)` ⇒ `f_3 + 2 f_4 ≤ 32`).
   - Update a small independent filter (`independent_class_filter_m6.c`) and run a **bounded small pilot** (`n = 9..14`, `≤ 1 CPU-hour`) to measure **actual** pruning ratios before designing M2's full budget.
4. **`M6d` (Decision Gate — B2 / D1 / M2 Redesign)**:
   - Based on measured `M6c` pilot counts, decide whether to invest in B2 (narrow-band 7-gon elimination via perimeter-deficit hemisphere area) and/or D1 (`BVCert8` tightening), and draft the revised M2 mission targeting `tammes17 = Real.arccos Danzer17.uD` with Track E certified enumeration/pruning.

---

## 6. Explicitly Rejected or Deferred Strategies

1. **Reusing the refuted triangle-area assumption** (`Area(Δ) ≥ A_3(t_D)` for arbitrary side-`≥ t_D` triangles): **REJECTED** (counterexample `0.20039 < 0.38262` at `(t_D, t_D, 100°)` documented in `surveys/2026-12-07-tammes-17-assets-and-strategy.md`).
2. **Treating the numerical `5.066 sr` heptagon-area estimate as proved**: **REJECTED** (numerical evidence only, never a Lean theorem).
3. **Reusing M1's `m ≤ 6` projection (`~4.0 × 10^10` graphs, `~155 CPU-hours`) as an `m ≤ 7` budget**: **REJECTED** (invalid domain).
4. **Implementing a `d = 13` SDP kernel verifier (`BVCert13`) in M6**: **REJECTED / DEFERRED** (very high cost, still `51.54865° > 2pi/7`, provides no qualitative combinatorial pruning beyond existing `3/5 < uOpt17`).
5. **Targeting global uniqueness of Danzer's configuration inside the optimal-value proof**: **DEFERRED** (strictly stronger than `tammes17 = Real.arccos Danzer17.uD`; keep separate).
6. **Unsound partial-graph pruning**: **REJECTED** (any generator-time pruning in M2 must be proved monotone under the generator's expansion steps).

---

## 7. Reproducible Record of Bounded Algebraic & Numerical Checks

All computations in this survey were small, bounded checks run with `/usr/bin/time -l /opt/homebrew/bin/python3` (`0.13 s` + `0.05 s` = `0.18 s` total wall time, `0.02 s` user CPU, `< 18 MiB` RSS; strictly within the `300 s` CPU budget; **separate from Lean-proved theorems**):
1. **Exact `Fraction` 4×4 determinant verification** on a `5 × 4 × 4` rational grid confirmed `det(Gram_rhombus(u, x, y)) = (1 - x)(1 - y)((1 + x)(1 + y) - 4u^2)` and `cos(θ_rhom_max(u)) = cos(2α(u))` identically.
2. **Exact `Fraction` margin verification** confirmed `((1 + (10u^2 - 1)/9)^2 - 4u^2) ≥ +0.182322 > 0` across `u ∈ [3/5, 629/1000]`.
3. **Danzer `N = 17` positive control** at `u_D = 0.6280944150705` verified `n = 17, E = 34, F = 19`, degree counts `{3:4, 4:9, 5:4}`, face counts `{3:8, 4:11}`, vertex-face types `{(3,(4,4,4)):4, (4,(3,3,4,4)):6, (4,(4,4,4,4)):3, (5,(3,3,3,3,4)):2, (5,(3,3,4,4,4)):2}`, `adj5_in_rhom = 0`, `opp5_in_rhom = 1` (angle `90.770°`), and `f_3 + 2f_4 = 30 ≤ 32`.
