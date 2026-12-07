# Mission tammes-17-M5: global necessary conditions, 7-gon exclusion, and SDP upper-bound audit

Problem: [tammes-17](../README.md)
Written: 2026-12-07 by Google Antigravity (Gemini 4 Neon)
Status: DRAFT. Awaiting independent review by the Audit Agent (see [AGENTS.md](../../../AGENTS.md#mission-review-and-ready)).

## Goal

Establish strictly proved necessary conditions on optimal 17-point contact graphs (specifically resolving the `7 t_D < 2π` heptagon-face phase transition, rattler capacities, local vertex-face prohibitions, and certified SDP upper bounds `d_hi`) BEFORE any large-scale `N = 17` graph enumeration or solver pruning begins. No unproved numerical heuristic may be used to prune the global search space.

## Repository

`yuiseki/TammesContactGraphs` (for contact-graph structural proofs and audits; SDP certificate tests against existing `LeanGeodesy` read-only verifiers; counterexample search via `LeanTammesProblem` read-only CLI).

## Background to read first

- [../README.md](../README.md), [M1](M1-audit-15-16.md), [M2](M2-contact-graphs-17.md).
- [../../../surveys/2026-12-07-tammes-17-assets-and-strategy.md](../../../surveys/2026-12-07-tammes-17-assets-and-strategy.md) (especially Section 4: counterexample refuting the naive triangle-area lower bound `Area(Δ) ≥ A_3(t_D)`, valid disjoint-cap / Fejes Tóth complement routes, and Hashimoto `d = 13` audit).
- `LeanGeodesy/LeanGeodesy/Spherical/BachocVallentinCert8.lean` and `Tammes18BV8.lean`.

## Tasks

1. **SDP upper-bound audit (`d_hi`) without trusting external oracles**:
   - Check what rigorous `T(17)` upper bound `LeanGeodesy`'s existing `BVCert8` (`d_3 = 8, d_2 = 16`) can certify in Lean (comparing against `BVCert8`'s `51.69°` baseline vs Hashimoto 2026's `51.54865°` at `d = 13`).
   - Specifically verify why Hashimoto's `d = 13` SDD-SOS certificate cannot run unmodified in `BVCert8`, and specify the exact Lean checker extension (either extending `BVCert` to degree `13` / Arnoldi SDD-SOS or using a weaker `d_hi` where mathematically sufficient).
2. **Rigorous structural theorem for `N = 17` (`d ∈ [t_D, d_hi]`)**:
   - Prove (independently, without copying unlicensed `Tammes15/Vendor/EM8`): minimal-edge contact graph properties (`deg ∈ {3, 4, 5}`, corners `∈ [α(d), π)`), connectedness, 2-connectedness, Euler relation `n - E + F = 2`, 3-connectivity, and convex faces of length `3 ≤ m ≤ 7` (from `8 t_D > 2π`).
3. **7-gon exclusion proof (explicitly validating every area inequality)**:
   - **Invariant check**: explicitly reject the false claim that every Delaunay/triangulation triangle of side `≥ t_D` has area `≥ A_3(t_D)` (counterexample: `(t_D, t_D, 100°)` has area `0.20039 sr < 0.38262 sr`).
   - **Upper bound on empty 7-gon area**: formalize the pure disjoint spherical-cap bound (yielding `Area(F_7) ≤ 4.057 sr` for `n = 17`, `≤ 4.738 sr` for `n = 16`) and test whether the Fejes Tóth / Molnár Voronoi cap-density bound on `S^2 \ F_7` (needed for `n = 15`: `Area(F_7) ≤ 4.531 sr`) can be formalized cleanly from Girard + cap geometry.
   - **Lower bound on empty 7-gon area**: prove a rigorous lower bound on the spherical area of every convex equilateral 7-gon of side `d ≥ t_D` with all diagonals `≥ d` (numerical SLSQP suggests min `≈ 5.066 sr`, needing formal interval/geometric proof).
   - **Low-`n` 7-gon classification (`n ≤ 14`)**: determine whether 7-gons at `n ≤ 14` (`k ≥ 3` rattlers) can be excluded by 7-gon area + rattler cap packing, or must remain as an explicit finite subclass during enumeration.
4. **Rattler capacity & local forbidden patterns**:
   - Prove formally whether convex 5-gons hold 0 rattlers (checking whether `d_hi ≤ 51.56°` makes `5 d_hi / 2 < π - t_D`, or proving a diameter bound under `BVCert8`'s `d_hi`), and whether convex 6-gons hold at most 1 rattler (empirical `6.42°` margin). Derive a proved upper bound `k_max` on the number of rattlers at `N = 17`.
   - Derive and prove in Lean every candidate vertex-face pruning rule before any enumerator uses it (e.g., forbidden deg-3/4/5 face tuples, deg-5 rhombus non-adjacency, `4π` excess-area lower bounds).
5. **Bounded numerical counterexample screening (`≤ 2` CPU-hours)**:
   - Run multi-start / basin-hopping optimization in `LeanTammesProblem` for `N = 17` to search for any 17-point configuration beating `t_D` (note: used only as falsification screening; negative search never proves optimality).

## Mathematical success condition

- A Lean-verified (standard axioms only) theorem bounding `T(17) ≤ d_hi` (plus documented exact spec if `d = 13` SDP verification is separated),
- Formally proved necessary conditions pinning down the complete graph class `L_17` (face-size bounds per `n`, `k_max`, degree bounds, and every proved local pruning lemma), with zero unproved hypotheses admitted into the pruning specification.

## Verification

- Every theorem formalized in Lean compiles under `lake build` with `#print axioms` showing only `[propext, Classical.choice, Quot.sound]`, zero `sorry`, and zero `native_decide`.
- Any candidate geometric inequality tested numerically (e.g., 7-gon min area, 2-rattler 6-gon bound) is kept strictly labeled as unproved numerical evidence until a Lean or exact interval proof closes it.

## Stop conditions

- Total compute budget for this mission is at most 10 CPU-hours (at most 2 CPU-hours for counterexample screening; 0 large-scale `N = 17` graph enumeration).
- Stop and report if no gap-free SDP bound or clean proof excluding 7-gons at `n = 15, 16, 17` can be found, or if `LeanTammesProblem` finds a configuration strictly exceeding `t_D`.

## Reporting

Commit SHAs, Lean module/theorem names, proved `k_max` and `L_17` specification, SDP audit findings, screening outcome, and status line for [../status.md](../status.md).

## Constraints

- Do NOT run full `N = 17` graph enumeration in this mission.
- Do NOT adopt any unproved hypothesis as an enumerator pruning rule.
- `systemd-run --user --scope -q -p MemoryMax=8G -p MemorySwapMax=0 -p CPUQuota=400% -- <cmd>` for heavy runs.
