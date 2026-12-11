# Survey: Lean 4 Assets, Mathematical Dependencies, and Strategy for Tammes Problem N = 17

Date: 2026-12-07, by Google Antigravity (Gemini 4 Neon), Proof Agent, at the direction of `yuiseki`.
Follows [`problems/tammes-17/README.md`](../problems/tammes-17/README.md) and [`docs/research-assets.md`](../docs/research-assets.md).

This survey audits three new sibling Lean 4 libraries (`LeanGeometricRigidity`, `LeanVerifiedOptimization`, `LeanStateEstimation`), re-assesses five existing Lean 4 assets (`LeanGeodesy`, `LeanSphericalCovering`, `LeanComputationalGeometry`, `LeanGeometricGraphTheory`, `LeanTammesProblem`), analyzes the N = 13..16 literature and 2026 proof packages, reports structural and algebraic findings on Danzer's N = 17 configuration, audits the `7 t_D < 2π` phase transition and Hashimoto's 2026 SDP certificates, and lays out the dependency DAG toward complete resolution of `T(17)`.

No trusted library files or approved missions were modified. Large-scale `N = 17` enumeration has NOT started.

## Epistemic Legend

All claims in this document are explicitly classified using four tags:

- **`[AUDIT FACT]`**: Directly observed in repository files, commit SHAs, live `lake env lean` runs, Zenodo metadata/archives, or verified scripts as of 2026-12-07.
- **`[PROVED]`**: Mathematically proved theorem (in a refereed paper or kernel-checked Lean module without `sorry`, `native_decide`, or custom axioms).
- **`[NUMERICAL EVIDENCE]`**: Result of floating-point, 120-digit `mpmath`/PSLQ, SciPy LP/SLSQP, or unrefereed computation; NOT yet formally certified in Lean or exact interval arithmetic.
- **`[UNPROVED HYPOTHESIS]`**: Conjecture, unproved inequality, or proposed proof route requiring formal proof before it may prune any global search.

---

## 1. Audit of the Three New Lean 4 Libraries (`v4.35.0`)

All three repositories target Lean `v4.35.0` with Mathlib `v4.35.0` (`56a005855ea17e0b0958f73ec801ae140b0a1679`), are licensed Apache-2.0, and structure frozen specifications in `Goal.lean` (which intentionally contains `sorry`s) and kernel-checked implementations in `Proved.*` verified by `scripts/Axioms.lean`.

| Library | Commit (branch) | Proved targets | Verified Axioms (`Proved.*`) | Key Verified Assets | Key Limitations / Gaps for Tammes N = 17 | Relevance to T(17) |
|---|---|---:|---|---|---|---|
| `LeanGeometricRigidity` | `cc5d228` (`main`) `[AUDIT FACT]` | 19 / 19 `[AUDIT FACT]` | `[propext, Classical.choice, Quot.sound]` only; 0 `sorry` / 0 `native_decide` in library `[AUDIT FACT]` | `Placement`, `rigidityMatrix`, `IsInfinitesimallyRigid`, `IsEquilibriumStress`, `IsSphericalCode`, `IsContact`, `IsSphericalStrutMotion`, `IsSphericalSliceJammed`, **`firstOrder_isolation`**, **`spherical_slice_jammed`**, `rigidity_rank_nullity`, `stress_iff_virtualWork`, `tetra_slice_jammed` `[PROVED]` | (1) Qualitative `∃ ε > 0` only (no explicit neighborhood radius `r` or jamming constant `κ`); (2) Linear slice `p + S` only (missing `SO(3)` orbit-slice theorem modulo rotations); (3) No nonnegative equilibrium-stress / Farkas duality certificate lemma for spherical struts; (4) First-order only (no second-order rigidity, prestress stability, or rattler handling). `[AUDIT FACT]` | **High** (core foundation for local optimality) |
| `LeanVerifiedOptimization` | `e83f351` (`main`) `[AUDIT FACT]` | 14 / 14 `[AUDIT FACT]` | `[propext, Classical.choice, Quot.sound]` only; 0 `sorry` / 0 `native_decide` in library `[AUDIT FACT]` | `Constraint`, `System`, `Cert` (`.leaf`/`.split`), `check`, **`check_sound`**, `checkPoint_sound`, **`lowerBound_of_check`**, **`exists_min_bracket`**, `tammes3_reduced` (110 leaves), `square3_points` (468 leaves) `[PROVED]` | (1) `IExpr` supports rational polynomials only (no `sqrt`, `sin`, `cos`, `arccos`, division); (2) Naive interval leaf refutation only (no LP/Farkas leaves, FBBT, or trig contractors); (3) Exact `ℚ` `decide +kernel` already takes ~13 s / 2.3 GB on 578 leaves (`maxRecDepth 100000`), unsuitable for millions of trees directly. `[AUDIT FACT]` | **Medium** (design pattern for sound B&B checker) |
| `LeanStateEstimation` | `bd28e58` (`main`) `[AUDIT FACT]` | 21 / 21 `[AUDIT FACT]` | `[propext, Classical.choice, Quot.sound]` only (1 axiom-free); 0 `sorry` / 0 `native_decide` in library `[AUDIT FACT]` | `Determines`, `Recoverable`, `ObsEquiv`, `predict`, `stepJoint`, `filterStep`, `estimate` (`condExpL2`), `squaredRisk`, `estimate_optimal`, `estimate_unique` `[PROVED]` | Purely measure-theoretic Markov kernels and Hilbert-space `L²` conditional expectation. Explicitly excludes manifolds, `SO(3)`, Jacobians, Newton–Kantorovich, Gauss–Newton, Kalman filtering, and nonlinear optimization. `[AUDIT FACT]` | **None** (do NOT extend for N = 17) |

### Detailed Verification Notes on the 3 New Libraries

1. **`LeanGeometricRigidity` (`cc5d228`, 7 Lean files, 887 lines total) `[AUDIT FACT]`**:
   - Re-verified live via `lake env lean scripts/Axioms.lean`: all 19 `GeometricRigidity.Proved.*` theorems depend strictly on `[propext, Classical.choice, Quot.sound]`. (`Goal.lean` retains the 19 specification `sorry`s.)
   - `firstOrder_isolation` proves (for any continuous degree-1 homogeneous `L` and degree-2 homogeneous `Q` on a closed finite-dimensional submodule slice `S`) that trivial first-order kernel (`∀ u ∈ S, L u ≤ 0 → u = 0`) yields `∃ ε > 0` isolating `0`.
   - `spherical_slice_jammed` specializes this to `IsSphericalCode q t` via `innerAt (p + u) i j = innerAt p i j + innerRate p u i j + innerAt u i j`.
   - **What is needed next**: (i) an explicit `SO(3)` slice lemma showing every `q` in a ball around `p` can be rotated into `p + S` with explicit distortion control, (ii) replacing compactness-contradiction `∃ ε > 0` by a constructive bound `ε(κ, c₂)`, and (iii) deriving `κ > 0` from a verified positive equilibrium stress vector `w > 0` (`R^T w = 0`) plus full non-trivial rank `2N - 3` (verified via exact rational/interval linear algebra, NOT floating-point SVD).
2. **`LeanVerifiedOptimization` (`e83f351`, 8 Lean files, 655 lines total) `[AUDIT FACT]`**:
   - Depends on `LeanComputationalGeometry.Interval.Arith` (`c7fbe49`) for `Ival`/`IExpr.ieval_mem`.
   - Re-verified live via `lake env lean scripts/Axioms.lean` plus checks on auxiliary lemmas (`tammes3_check`, `square3_check`): strictly `[propext, Classical.choice, Quot.sound]`.
   - Useful for *certified local algebraic subproblems* (e.g., excluding small polynomial boxes) and as a clean soundness template, whereas million-graph tree replay requires fixed-point / outward-rounded / trigonometric contractor infrastructure (`Tammes15.Contractors` or extended `EnvelopeCertificate`).
3. **`LeanStateEstimation` (`bd28e58`, 7 Lean files, 558 lines total) `[AUDIT FACT]`**:
   - Explicitly outside geometry/optimization; excluded from further Tammes N = 17 extension per research scope.

---

## 2. Re-Assessment of Existing 5 Lean Assets (`v4.35.0`)

All four local libraries pin Mathlib `v4.35.0` (`56a00585...`) and pass axiom audits with zero `sorry` / `native_decide` in library proofs `[AUDIT FACT]`:

1. **`LeanGeodesy` (`65757cd`) `[AUDIT FACT]`**:
   - Provides `UnitSphere`, `geoDist`, `IsSphericalCode`, `exists_optimal_packing`, Girard's theorem (`surfaceAreaMeasure_vertexSphericalTriangle_girard`), Delsarte LP (`tammes_12_optimal`), and Bachoc–Vallentin 3-point SDP verifiers (`BVCert5`, `BVCert6`, `BVCert8`, `Legendre12`, `Legendre16`, `Tammes18BV8*`) `[PROVED]`.
   - **Hashimoto 2026 SDP Audit `[AUDIT FACT]`**: Downloaded and inspected K. Hashimoto, *Algebraic Positivity, Arnoldi–Fekete Conditioning, and Denominator-Bounded Rational Semidefinite Certificates for Spherical Codes and Kissing Numbers*, Zenodo `doi:10.5281/zenodo.24815980` (2026-12-04, CC-BY-4.0). Table 4 certifies `T(17) ≤ 51.54865°` (`s = 12437/20000`, `BQ = 16.96963 < 17`) at **degree `d = 13` (`2d = 26`)** using a standalone exact-`Fraction` Python checker (`verify_all_certificates.py`). Because `LeanGeodesy`'s `BVCert8` verifier currently supports `d_3 = 8` (`d_2 = 16`) only, **Hashimoto's `d = 13` certificate cannot be verified directly by existing `BVCert8` without extending the Lean SDP checker** (either higher-degree Gegenbauer/Arnoldi SDD-SOS checker or a general-degree Householder checker). Meanwhile, testing what upper bound `BVCert8` (`d_3 = 8`) achieves on `T(17)` directly is feasible right now.
   - Missing in `LeanGeodesy`: contact-graph theorems (`contactGraph` is a 1-line def only), general spherical triangle laws of cosines/sines in vertex-angle form, and spherical `k`-gon theory.
2. **`LeanSphericalCovering` (`ce99266`, Lean `module` system) `[AUDIT FACT]`**:
   - Provides 3D convex-hull sphere triangulation (`ConvexHullTriangulation`), vertex angle sums (`sum_vertexInteriorAngle_eq_two_pi`), algebraic Euler face count `F = 2N - 4`, Fejes Tóth lower bound for covering, and `decide`-verified fixed-point interval arithmetic `EnvelopeCertificateSound` (`sinSmallI`, `cosSmallI`, `arctanNonnegI`, scale `10^9`) `[PROVED]`.
   - Lacks `sqrt` / `arccos` interval bounds (though `LeapsInBounds.lean` has `arccos_gt_deg_of_taylor`).
3. **`LeanComputationalGeometry` (`f3eb24d`) `[AUDIT FACT]`**:
   - Provides `Interval/Arith.lean`, `Interval/BranchBound.lean`, `Sphere/`, `Space3D/`. Not directly specialized for spherical contact graphs.
4. **`LeanGeometricGraphTheory` (`71ecdc6`) `[AUDIT FACT]`**:
   - Focused on `cr̄(K_28)` (planar order types / allowable sequences); minimal direct transfer to `S^2` packings.
5. **`LeanTammesProblem` (GitHub `main`, `v4.35.0`) `[AUDIT FACT]`**:
   - Holds `tammes18_upper` (`BVCert8`) and Python optimization/rationalization/verification tooling (`SLSQP`, `SLP polish`, `LSE`, `Riesz`, `src/tammes/`) usable for bounded counterexample screening at `N = 17`.

---

## 3. Reusability & Gaps of `N = 13..16` Proofs

### `N = 13, 14` (Musin–Tarasov) & `N = 15` (`mt0-svg/tammes-15`) `[AUDIT FACT]`

- `mt0-svg/tammes-15` (Apache-2.0, `doi:10.5281/zenodo.23450670`, Lean `v4.34.1`) resolves `T(15) = arccos(u_15) ≈ 53.65785°` (root of `13u^5 - u^4 + 6u^3 + 2u^2 - 3u - 1`) with two non-isomorphic optima `C1`, `C3` `[PROVED in Lean 4 conditionally on computational hypotheses EnumComplete (D2), ProgTreesDom/Impl (D3)]`.
- **Critical structural inspection of `Tammes15/TwoConn/Contact.lean`, `TwoConn/Main.lean`, and `FaceChain/Sizes.lean` `[AUDIT FACT]`**:
  - `twoconn_contact_proof` and `face_period_ge_three` establish connectedness, 2-connectivity, Euler relation `n - E + F = 2`, spherical rotation system, face lengths `≥ 3`, and vertex-simple face walks **WITHOUT requiring `7 d_lo > 2π`** — they hold for any `d ∈ (0, π/2)`.
  - Similarly `FaceChain.threeconn` holds for arbitrary convex faces with all corners in `(0, π)` and minimum degree `≥ 3`.
  - The `7 d_lo > 2π` hypothesis enters ONLY to cap maximum face length at `≤ 6` (because perimeter `m d < 2π` gives `m ≤ ⌊2π/d⌋`). At `N = 17`, `2π / t_D ≈ 7.0468`, permitting `m ≤ 7` unless 7-gons are eliminated separately!
- **License boundary `[AUDIT FACT]`**: `mt0-svg/tammes-15` vendors `Tammes15/Vendor/EM8/` from `lukasliehr/Energy-Minimization-8-Points` (`50d14bc`), which carries no license file. `EM8` MUST NOT be copied. However, its only mathematical roles in `Tammes15` (Girard's spherical triangle excess theorem and Fejes Tóth bound) are already proved independently in `LeanGeodesy` and `LeanSphericalCovering`.

### `N = 16` Proof Candidate (K. Kępiński, `doi:10.5281/zenodo.23312437`) `[AUDIT FACT]`

- Explicitly labelled an unreviewed **"proof candidate"** (`STATUS: this is a candidate. It has not been reviewed by any person outside the authors and nobody has accepted it`), Apache-2.0.
- Proves conditional Lean theorems `Tammes16.reduction` / `Tammes16.unique16` assuming computational hypotheses `D1..D4` (`d_16 = arccos u ≈ 52.244396°`, root of `23u^6 + 6u^5 + 5u^4 + 4u^3 - 3u^2 - 2u - 1`, Sloane `D4d`).
- **Observed scale & audit gaps `[AUDIT FACT]`**:
  - `plantri -p 16`: `387,591,510,244` planar triangulations/graphs; `deg ≤ 5`: `5,228,464,186`; class (`-p -f6`, `n = 16`): `4,256,414,982` (`4.26 × 10^9`); first-level `tfilter` survivors across `n = 14..16`: `3,528,656` (`3,282,365` at `n = 16`).
  - Second level + independent checker took `193.4 + 421.0` unit-hours; MPFR replay covered a 5% sample (`181,326` graphs, `185,685` trees, `141.7` core-hours) plus all `86` tail graphs (worst tail graph `t16-1000-259-2621` required `79,773 s` ≈ 22.2 h).
  - Certificate trees are not archived (only digests); `n = 13` (19 survivors) relies on a manual closure outside the main automated join; `g1filt` is unaudited beyond controls.
  - **Extrapolation `[UNPROVED HYPOTHESIS]`**: Plane graph counts in `-p -f6` grow by ~9.2–9.3× per vertex (`606,838` → `5,447,863` → `49,661,857` → `457,548,213` → `4,256,414,982`). Unpruned `-p -f6` at `n = 17` would produce `~4.0 × 10^{10}` graphs and likely require several thousand to `10,000+` core-hours without stronger generator-level pruning.

---

## 4. Danzer `N = 17` Configuration & `N = 17` Necessary Conditions

### Danzer `N = 17` Analysis `[NUMERICAL EVIDENCE]` (target of Mission M3 & M4)

Using the 12-digit coordinates in Leaps in Bounds `certificates/tammes/tammes-17-lower-51p09032855.yml`, symmetry alignment and 120-digit Newton refinement + PSLQ yield:

- **Symmetry**: Point group `C_{2v}` (order 4). Fixing pole `v_{10} = (0, 0, 1)` and two orthogonal mirror planes (`x = 0` fixing 5 points, `y = 0` fixing 5 points) partitions the 17 vertices into **7 vertex orbits** (sizes `1, 2, 2, 2, 2, 4, 4`) and the 34 contact edges into **9 edge orbits** (eight orbits of size 4, one of size 2), forming 15 polynomial equations in 15 real unknowns solved to residual `1.94 × 10^{-121}`.
- **Contact graph**: `|V| = 17`, `|E| = 34`, `|F| = 19` (`8` triangles + `11` rhombi; no faces of size `≥ 5`), degree sequence `3^4, 4^9, 5^4`, `0` rattlers, 3-connected. Next smallest non-contact angle is `≈ 55.678°` (`dot ≈ 0.563839`, margin `≈ 4.588°` / `Δdot ≈ 0.06426` over `102` non-contact pairs).
- **Candidate minimal polynomial for `u_D = cos t_D`**:
  $$P_{17}(u) = 4u^{10} - 92u^9 + 24u^8 + 128u^7 - 58u^6 - 78u^5 + 35u^4 + 32u^3 - 4u^2 - 6u - 1$$
  Irreducible over `ℚ` (checked via SymPy), unique root in `(1/2, 7/10)`:
  `u_D ≈ 0.628094415070021646426592663641993119991093065611`,
  `t_D = arccos(u_D) ≈ 51.090328551627778546575523876288755126961401095382°`.
  (Note: Not yet proved in Lean; exact symbolic elimination of the 15 equations to `P_{17}(u) = 0` and Lean formalization is the core task of Mission M3.)
- **First-order rigidity & stress indicators**: Numerical tangent rigidity matrix `R ∈ ℝ^{34 × 34}` has `rank(R) = 31 = 2·17 - 3` (`σ_{31} ≈ 0.181534`), 3D self-stress space containing a strictly positive stress (`w_min ≈ 0.009424 > 0` with `∑ w_e = 1`), and jamming constants `κ_∞ ≈ 0.007129`, `κ_2 ≈ 0.015802` (~2.4× the `N = 15` value `0.006498`). Note: numerical SVD/LP only motivates M4 and is **NOT** a proof; M4 requires exact rational/interval certificates verified in Lean.

### Global Necessary Conditions & Triangle-Area Refutation

At `t_D ≈ 51.090329°`, `7 t_D ≈ 357.6323° < 360°`, whereas `8 t_D ≈ 408.72° > 360°`. Thus:
- Faces of size `≥ 8` are impossible `[NUMERICAL THRESHOLD — elementary to formalize once `8 t_D > 2π` is checked]`.
- Convex spherical 7-gons (`m = 7`) CAN exist geometrically!

**Validity check of candidate 7-gon elimination (`[PROVED BY COUNTEREXAMPLE]` + `[UNPROVED HYPOTHESIS]`):**

1. **Invalid shortcut REFUTED `[PROVED BY COUNTEREXAMPLE]`**: One CANNOT bound the complement of a 7-gon below by claiming *"every Delaunay/triangulation triangle of side ≥ t_D has area ≥ A_3(t_D) = 0.382621 sr"*. Counterexample: an isosceles triangle with sides `(t_D, t_D, 100°)` has area `0.200389 sr < A_3(t_D)` (and circumradius `69.83°`); `(t_D, t_D, 102°)` has area `0.059570 sr`.
2. **Valid candidate upper bounds on an empty 7-gon face `F_7` (`[UNPROVED HYPOTHESIS — needs formal Lean proof]`)**:
   - **Route 1 (Pure disjoint spherical caps — zero triangulation assumptions needed)**: Each cap of radius `d/2` has area `2π h_cap` (`h_cap = 1 - cos(d/2) ≈ 0.097754`), and every non-adjacent vertex is at distance `> h(d) = arccos(cos d / cos(d/2)) ≈ 45.88° > d/2 ≈ 25.55°`, so caps of outside vertices stay strictly outside `F_7`, while the 7 vertex caps overlap `F_7` by total interior angle `(∑ α_i)·h_cap = (5π + Area(F_7))·h_cap`. Thus `Area(F_7)·cos(d/2) ≤ 4π - (2 n_out + 9)π h_cap`, giving `Area(F_7) ≤ 4.057 sr` (`n = 17`) and `≤ 4.738 sr` (`n = 16`).
   - **Route 2 (Fejes Tóth / Molnár spherical cap-density bound on complement)**: Each point cap has density `≤ d_3(d) = 3 α(d) h_cap / A_3(d) ≈ 0.900388` inside its Voronoi cell (restricted to `S² \ F_7` once edge boundary clearance `h(d) > d/2` holds). This would yield `Area(F_7) ≤ 3.001 sr` (`n = 17`), `3.766 sr` (`n = 16`), and `4.531 sr` (`n = 15`). Formalizing the complement Voronoi density inequality cleanly in Lean requires care and is scoped in Mission M5.
3. **7-gon area lower bound `[NUMERICAL EVIDENCE]`**: SLSQP optimization over convex spherical 7-gons of side `t_D` with diagonals `≥ t_D` found minimum area `≈ 5.06586 sr` (approached by degenerate `(3d, 2d, 2d)` triangles). If rigorously proved `Area(F_7) > 4.74 sr` (or `> 4.54 sr`), then 7-gons are completely impossible for `n ∈ {16, 17}` (and `n = 15` under Route 2). For `n ≤ 14` (`k ≥ 3` rattlers), 7-gons remain open.
4. **Rattler bounds**:
   - **5-gons hold 0 rattlers `[UNPROVED HYPOTHESIS — requires tight d_hi or sharper chord argument]`**: Perimeter of a convex 5-gon is `5 d ≤ 5 d_hi`, so any two vertices lie within distance `5 d_hi / 2`. Note that Fejes Tóth (`53.202°`) gives `133.01° > 128.91° = π - t_D`, and Bachoc–Vallentin 2008 (`51.69°`) gives `129.23° > 128.91°`, whereas Hashimoto's `51.54865°` gives `128.87° < 128.91°`! Thus certifying an SDP upper bound `d_hi ≤ 51.56°` directly gives `5 d_hi / 2 < π - t_D` (eliminating 5-gon rattlers via the `5 α(d) < 2π` angle sum), while `d_hi = 51.69°` would require bounding the max diameter of a 5-gon more tightly than `perimeter / 2`.
   - **6-gons hold at most 1 rattler `[NUMERICAL EVIDENCE]`**: Placing 2 points inside a convex 6-gon of side `t_D` yields max separation `44.67° < t_D` (margin `6.42°`).
5. **Local degree/face constraints `[NUMERICAL EVIDENCE]`** (when `d_hi ≈ 51.55°`, `α(d_hi) ≈ 67.45°`): deg-5 vertices cannot touch two rhombi on the wrong side / cannot share a rhombus edge with another deg-5 vertex (max non-tri corner `≤ 90.77°` forces opposite rhombus angle `≥ 115.04°`), `4π` excess area slack above `30 A_3(t_D)` is only `1.0878 sr`. None of these may be used in graph pruning until formally proved (Mission M5).

---

## 5. Mathematical Dependency DAG to Complete Resolution

```text
[P0] Foundations & Upper Bounds
  ├─ P0a (M3): Exact degree-10 P_17(u), C_2v 17-point coordinates, Tammes 17 attainment + 34/102 edge split
  ├─ P0b (M5): Lean-certified SDP upper bound T(17) ≤ d_hi (BVCert8 test + Hashimoto d=13 audit/extension)
  └─ P0c (M5): Bounded numerical counterexample screening via LeanTammesProblem
          │
          ▼
[P1] Rigorous Optimal Contact-Graph Structure (M5, BEFORE enumeration)
  ├─ P1a: Unshiftable minimal-edge contact graph → corners ∈ [α(d), π), deg ∈ {3,4,5}
  ├─ P1b: Connected, 2-connected, Euler n-E+F=2, 3-connected, convex faces 3..7 (Tammes15/TwoConn sans EM8)
  ├─ P1c: 7-gon area lower bound + disjoint-cap / Voronoi complement upper bound → eliminate 7-gons for n≥15 (handle n≤14)
  ├─ P1d: Rattler capacity (5-gon=0, 6-gon≤1, 7-gon if n≤14) + explicit k_max
  └─ P1e: Formally proved local degree/face/excess-area prohibitions
          │
          ▼
[P2] Complete Pruned Enumeration (M1 pilot → M2 revised)
  ├─ Replicate N=13, 14, 15, 16 controls cleanly (M1)
  └─ Two independent enumerators proving coverage of L_17 with only P1-proved pruning
          │
          ▼
[P3] Rigorous Infeasibility Certificates
  ├─ Level 1: FBBT + outward-rounded Farkas LP + rhombus/area cuts
  └─ Level 2: Interval spherical contractors + replayable search trees (or extended LeanVerifiedOptimization)
          │
          ▼
[P4] Quantitative Local Optimality (M4, extending LeanGeometricRigidity)
  ├─ P4a: Spherical SO(3) orbit-slice theorem with explicit norm distortion bound
  ├─ P4b: Quantitative κ > 0 & explicit radius r > 0 from rational positive stress + spectral lower bound (NO float SVD/LP)
  └─ P4c: Exact Lean certification of Danzer N=17 local optimality in B(X_D, r)
          │
          ▼
[P5] Global-Local Connection (Complete Resolution)
  ├─ If all survivors outside B(X_D, r) are killed on [t_D, d_hi] ⇒ T(17) = arccos(u_D) + classification
  └─ If any survivor realizes d_new > t_D ⇒ Danzer refuted cleanly; raise threshold d_lo := d_new & iterate P1–P5
```

---

## 6. Major Obstacles Ahead

1. **Enumeration explosion at `n = 17` (`~4.0 × 10^{10}` unpruned `-p -f6` graphs)**: Completely infeasible on a 4-core constrained host without mathematically proved, generator-internal pruning rules (`P1e`) or massive distributed/reproducible compute approved in a later stage.
2. **Audit status of `N = 16` (`M1`)**: Until `M1` determines whether Kępiński's `N = 16` proof candidate is sound, `N = 17` relies on unrefereed precedent (if `N = 16` fails, `N = 16` becomes open).
3. **`n ≤ 14` (`k ≥ 3` rattlers) with 7-gon faces**: `7 t_D < 2π` breaks the blanket `m ≤ 6` guarantee of `N = 15, 16`; even after `n ≥ 15` is cleared by area bounds, `n ≤ 14` must explicitly classify or exclude 7-gon faces and multi-rattler interactions.
4. **Degree gap between `LeanGeodesy` (`d_3 = 8`) and Hashimoto (`d = 13`)**: If `d_hi ≤ 51.56°` is needed for clean `5 d_hi / 2 < π - t_D` rattler proofs (note `BVCert8` must be checked first), either extending `LeanGeodesy` or using a slightly stronger geometric 5-gon bound under `BVCert8`'s `d_3 = 8` bound will be needed.
5. **External axioms prohibited**: Per project policy, all final claims must stand without unverified external oracle axioms; any computational hypothesis must have an independently verified certificate checker (and ideally a Lean-verified replay model).
