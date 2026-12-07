# Mission tammes-17-M5: global necessary conditions, 7-gon fallback, and SDP upper-bound audit

Problem: [tammes-17](../README.md)
Written: 2026-12-07 by Google Antigravity (Gemini 4 Neon)
Revised: 2026-12-07 before independent audit by OpenAI ChatGPT (GPT-6.2)
Status: DRAFT. Awaiting independent review by OpenAI ChatGPT (GPT-6.2) (see [AGENTS.md](../../../AGENTS.md#mission-review-and-ready)).

## Goal

Establish strictly proved necessary conditions on optimal 17-point spherical contact graphs (`d ∈ [t_D, d_hi]`) BEFORE any large-scale `N = 17` graph enumeration or pruning runs. Explicitly separate unproved hypotheses/numerical evidence from kernel-proved propositions, maintain a complete heptagon-inclusive (`m ≤ 7`) search path whenever 7-gon exclusion is not formally proved, and delineate existing `BVCert8` SDP checker coverage vs. new `d = 13` verifier work required for Hashimoto 2026.

## Repository

`yuiseki/TammesContactGraphs` (for contact-graph proofs; read-only verification calls against `LeanGeodesy` `BVCert8`; bounded screening via `LeanTammesProblem` read-only CLI). Do NOT extend unrelated libraries (`LeanStateEstimation`, etc.).

## Background to read first

- [../README.md](../README.md), [M1](M1-audit-15-16.md), [M2](M2-contact-graphs-17.md).
- [../../../surveys/2026-12-07-tammes-17-assets-and-strategy.md](../../../surveys/2026-12-07-tammes-17-assets-and-strategy.md) (Section 4: counterexample refuting `Area(Δ) ≥ A_3(t_D)`, 7-gon bounds, Hashimoto `d = 13` audit).
- `LeanGeodesy/LeanGeodesy/Spherical/BachocVallentinCert8.lean` and `Tammes18BV8.lean`.

## Epistemic Status of Candidate Conditions (Mandatory Discipline)

**Hard rule**: No claim labeled `[REFUTED]`, `[UNPROVED HYPOTHESIS]`, or `[NUMERICAL EVIDENCE ONLY]` may EVER be used to prune any graph enumeration or solver search space. Only `[PROVED IN LEAN]` theorems may enter the formal specification `L_17`.

| Candidate statement | Current epistemic status | Role in M5 |
|---|---|---|
| Every triangulation/Delaunay triangle of side `≥ t_D` has `Area(Δ) ≥ A_3(t_D)` | **`[REFUTED BY COUNTEREXAMPLE]`** (`(t_D, t_D, 100°)` has area `0.20039 < 0.38262`) | **Banned** — never assert or rely upon |
| Structural baseline: minimal-edge contact graph is connected, 2-connected, Euler `n-E+F=2`, 3-connected, `deg ∈ {3,4,5}`, corners `∈ [α(d), π)`, convex faces `3 ≤ m ≤ 7` (from `8 t_D > 2π`) | **`[TARGET TO PROVE IN LEAN]`** | Core proved foundation (no unlicensed `EM8` code) |
| 7-gon complement upper bound (Route 1 disjoint caps: `≤ 4.057 sr` at `n=17`, `≤ 4.738 sr` at `n=16`; Route 2 complement Voronoi density: `≤ 4.531 sr` at `n=15`) | **`[UNPROVED HYPOTHESIS]`** | Must be proved in Lean + paired with proved 7-gon lower bound (`> 4.74 sr`) before eliminating `m=7` |
| Minimum area of convex equilateral 7-gon (`side ≥ t_D`, diagonals `≥ t_D`) is `≈ 5.066 sr` | **`[NUMERICAL EVIDENCE ONLY]`** (SLSQP) | Needs exact Lean / interval proof before use |
| 5-gon holds 0 rattlers (requires `5 d_hi / 2 < π - t_D`, true at `51.55°` (`128.87° < 128.91°`) but FALSE at `51.69°` (`129.23° > 128.91°`)) | **`[UNPROVED HYPOTHESIS]`** | Must check under verified `d_hi` or prove sharper chord bound |
| 6-gon holds `≤ 1` rattler (empirical `6.42°` margin); `k_max`; local deg-5 / rhombus / `4π`-excess pruning | **`[NUMERICAL EVIDENCE ONLY]`** | Not admitted for pruning unless kernel-proved in Lean |

## Tasks

1. **SDP upper-bound audit (`d_hi`): Existing `BVCert8` vs. New `d = 13` Implementation**:
   - **Task 1a (Existing verifier scope — `LeanGeodesy` `BVCert8`, `d_3 = 8, d_2 = 16`, NO checker modification)**:
     Compute and check in Lean what rigorous upper bound `d_hi^{(8)}` for `T(17)` can be certified directly by `BVCert8` as-is (checking Bachoc–Vallentin 2008's `~51.69°` baseline). Verify whether a valid polynomial certificate exists at `d_3 = 8` strong enough for downstream tasks.
   - **Task 1b (New verifier scope — Hashimoto 2026 `d = 13, 2d = 26`, `T(17) ≤ 51.54865°`)**:
     Explicitly treat Hashimoto's `doi:10.5281/zenodo.24815980` (`s = 12437/20000`) as requiring **new Lean verifier implementation** (a degree-13 / 26 Arnoldi–Fekete SDD-SOS or general-degree rational SDP checker, outside `BVCert8`'s current `d_3 = 8` capability).
   - **Decision gate**: Proceed without building a `d = 13` Lean checker if geometric bounds under `d_hi^{(8)}` suffice for Task 4; propose a `d = 13` Lean verifier only if `d_hi ≤ 51.56°` is strictly required for clean 5-gon / local angle bounds.
2. **Core structural theorem (`m ≤ 7` inclusive baseline)**:
   - Independently formalize in Lean 4 (using `LeanGeodesy` / `LeanSphericalCovering` Girard & angle sums, zero code from unlicensed `EM8`) that any optimal / unshiftable minimal-edge 17-point contact graph (`d ∈ [t_D, d_hi]`) has non-rattler part `G_act` (`n ≤ 17` vertices, `k = 17 - n` rattlers) that is connected, 2-connected, planar with `n - E + F = 2`, 3-connected (when `n ≥ 4`), `deg ∈ {3, 4, 5}`, and all faces convex polygons with `3 ≤ m ≤ 7` (from `8 t_D > 2π`).
3. **7-gon analysis with mandatory fallback completeness**:
   - Formally check Route 1 (pure disjoint spherical caps on `S^2 \ F_7`) / Route 2 (complement Voronoi density) and attempt a Lean / interval proof of a convex 7-gon lower bound exceeding those complement upper bounds for `n ∈ {15, 16, 17}`.
   - **Mandatory Complete Fallback Rule**:
     - For any vertex count `n` where a Lean proof excluding 7-gons succeeds, `L_17(n)` may restrict faces to `3 ≤ m ≤ 6` (**Path A**).
     - For `n ≤ 14` **AND for any `n ∈ {15, 16, 17}` where 7-gon exclusion is not proved in Lean**, the formal global search specification **MUST retain heptagon faces (`3 ≤ m ≤ 7`)** (**Path B**), proving clean geometric/rattler bounds for 7-gon faces rather than dropping `m = 7`. Completeness of the downstream global search is never compromised.
4. **Rattler limits (`k_max`) & locally proved pruning lemmas**:
   - Prove formally which face sizes `m ∈ {5, 6, 7}` can hold `≥ 1` or `≥ 2` rattlers under the certified `d_hi`, deriving a proved `k_max` and reduced `(n, k)` schedule.
   - Formalize only those vertex-face / degree-5 / `4π`-excess inequalities that succeed in Lean; leave all unproved heuristics out of `L_17`.
5. **Bounded numerical counterexample screening (`≤ 1` CPU-hour within shared budget)**:
   - Run bounded multi-start search via `LeanTammesProblem` (inside the shared cgroup) to screen for any `N = 17` packing exceeding `t_D`. Negative screening does not prove optimality and does not prune `L_17`.

## Mathematical success condition

- A Lean-verified (standard axioms `[propext, Classical.choice, Quot.sound]` only) upper bound `T(17) ≤ d_hi` (clearly specifying whether certified via existing `BVCert8` or a newly built `d = 13` checker).
- A complete Lean-verified contact-graph class specification `L_17(n)` covering every `n ≤ 17`, explicitly preserving `m ≤ 7` (Path B) wherever `m = 7` is not kernel-excluded, with a clean dependency table separating proved theorems from unproved hypotheses.

## Verification

- `lake build` and `#print axioms` (`[propext, Classical.choice, Quot.sound]`, zero `sorry`, zero `native_decide`) inside the shared cgroup.
- Explicit audit trace showing every condition admitted to `L_17(n)` has a checked Lean theorem; zero unproved hypotheses used for pruning.

## Stop conditions

- Stage 0 compute budget is shared across **all** Tammes `N = 17` missions (`≤ 10` CPU-hours cumulative total, including prior `~0.252` CPU-hours; at most `1` CPU-hour for numerical counterexample screening; `0` large-scale graph enumeration).
- Stop and report immediately if `LeanTammesProblem` finds a configuration strictly beating `t_D` (falsifying Danzer), or to report the exact Path A vs. Path B `m ≤ 7` split before requesting any enumeration budget.

## Reporting

Commit SHAs, Lean module/theorem names, verified `d_hi` and whether `d = 13` extension was required, per-`n` Path A (`m ≤ 6`) vs Path B (`m ≤ 7`) classification, proved `k_max`, screening outcome, shared-cgroup telemetry, cumulative Stage 0 CPU time, and status line for [../status.md](../status.md).

## Constraints

- **Awaiting Audit**: Do NOT implement Lean proofs for M5 until OpenAI ChatGPT (GPT-6.2) approves this mission.
- Do NOT execute large-scale `N = 17` graph enumeration in this mission.
- Do NOT use unproved necessary conditions to prune any search space.
- Resource isolation: run all workers and child processes under the shared cgroup slice (`app-tammes17research.slice`, `MemoryMax=8G`, `MemorySwapMax=0`, `CPUQuota=400%`) and record `memory.peak`, `cpu.stat`, disk usage, and OOM status.
- No unrelated library extensions; no external numerical axioms; no external submissions without requester approval.
