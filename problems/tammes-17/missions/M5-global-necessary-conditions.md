# Mission tammes-17-M5: global necessary conditions, integrated normalized attainment, and completeness fallbacks

Problem: [tammes-17](../README.md)
Written: 2026-12-07 by Google Antigravity (Gemini 4 Neon)
Revised: 2026-12-08 after second REVISE verdict by OpenAI ChatGPT (GPT-6.2)
Status: DRAFT. Revised 2026-12-08 after REVISE verdict by OpenAI ChatGPT (GPT-6.2); awaiting re-audit (see [AGENTS.md](../../../AGENTS.md#mission-review-and-ready)).

## Goal

Establish strictly proved necessary conditions on 17-point spherical codes BEFORE any large-scale `N = 17` graph enumeration or pruning runs. Specifically:
1. Prove **existence of a globally optimal configuration** attaining `T(17)` and **normalizability** into an unshiftable minimal-edge contact graph,
2. Explicitly distinguish **universal conditions (`∀ X`)** valid on every separated configuration (such as `T(17) ≤ d_hi` and `deg(v) ≤ 5` from `d ≥ t_D`) from **normalized structural conditions (`∃ X_opt`)** requiring convex faces of perimeter `< 2π` (such as `m ≤ 7`),
3. Prove a **single integrated completeness theorem** establishing that there exists **one common globally optimal 17-point configuration `X_opt`** simultaneously satisfying ALL adopted structural conditions of `L_17(n)` (not separate uncombined existential witnesses),
4. Maintain mandatory **complete search fallbacks** for all unproved families (heptagons, rattler capacities, and local forbidden patterns) and **prohibit deleting any candidate via unproved conditions**, and
5. Prioritize structural theorems valid under already-verified weaker upper bounds (`LeanGeodesy` `BVCert8`, etc.), without making higher-order (`d = 13`) SDP verifier implementation mandatory.

## Repository

`yuiseki/TammesContactGraphs` (for contact-graph and normalization proofs; read-only calls to `LeanGeodesy` `BVCert8`; bounded falsification screening via `LeanTammesProblem` read-only CLI). Do NOT extend unrelated libraries (`LeanStateEstimation`, etc.).

## Background to read first

- [../README.md](../README.md), [M1](M1-audit-15-16.md), [M2](M2-contact-graphs-17.md).
- [../../../surveys/2026-12-07-tammes-17-assets-and-strategy.md](../../../surveys/2026-12-07-tammes-17-assets-and-strategy.md) (Section 4: triangle-area counterexample `(t_D, t_D, 100°)`, 7-gon bounds, Hashimoto `d = 13` vs `BVCert8` audit).
- `LeanGeodesy/LeanGeodesy/Spherical/BachocVallentinCert8.lean` and `Tammes18BV8.lean`.

## Universal (`∀`) vs. Joint Normalized (`∃ X_opt`) Discipline & Epistemic Table

1. **Quantifier & domain discipline (mandatory in all Lean statements)**:
   - **Universal (`∀` on arbitrary `t`-separated codes `t ≥ t_D`)**: statements holding without normalization or face convexity, specifically `deg(v) ≤ 5` (since 6 kissing/separated neighbors at angular distance `≥ t_D` exceed `2π` around `v`) and global verified upper bound `T(17) ≤ d_hi` (e.g. `BVCert8`'s `d_hi^{(8)}`). **Do NOT** place the face-size bound `m ≤ 7` (which requires convex planar faces of perimeter `< 2π`) inside the universal `∀` class for arbitrary spherical configurations or arbitrary contact graphs.
   - **Global attainment & normalizability**: Prove (a) compactness of `(S^2)^{17}` implies existence of a globally optimal `17`-point configuration `X_*` attaining `T(17)`, and (b) finite-step edge minimization and unshiftable core reduction map any optimal `17`-point configuration `X_*` to a common canonical optimal witness `X_opt` preserving `T(17)` separation and having only fixed/rattler vertices as classified below.
   - **Joint Normalized Existential (`∃ X_opt`, one simultaneous witness)**: Prove that ONE single globally optimal configuration `X_opt` simultaneously satisfies every adopted structural property of `G_act(X_opt)` (`n ≤ 17` active vertices, `k = 17 - n` rattlers): connected, 2-connected, planar with Euler relation `n - E + F = 2`, 3-connected (when `n ≥ 4`), `deg(v) ∈ {3, 4, 5}`, and **convex contact faces whose spherical perimeter is strictly less than `2π`**, from which (and ONLY under that proved hypothesis) `3 ≤ m ≤ 7` follows. Note explicitly that `∃ X_opt` suffices to determine the optimal *value* `T(17)` (while enumerating *all* optima up to isometry requires tracking equivalence classes of non-minimal configurations if needed later).
2. **Prohibition on unproved candidate deletion**:
   - **Hard rule**: No condition classified `[REFUTED]`, `[UNPROVED HYPOTHESIS]`, or `[NUMERICAL EVIDENCE ONLY]` may EVER delete or prune any candidate configuration or graph from the search space. Only `[PROVED IN LEAN]` theorems enter `L_17`.

| Candidate statement | Domain / Quantifier | Epistemic status | Fallback if NOT proved in Lean |
|---|---|---|---|
| `Area(Δ) ≥ A_3(t_D)` for every side-`≥ t_D` triangle | `∀` | **`[REFUTED BY COUNTEREXAMPLE]`** (`0.20039 < 0.38262` at `(t_D, t_D, 100°)`) | **Permanently banned** |
| Global SDP upper bound `T(17) ≤ d_hi` and vertex degree `deg(v) ≤ 5` | `∀` (arbitrary codes, `t ≥ t_D`) | **`[TARGET TO PROVE IN LEAN]`** | Use existing verified `BVCert8` / weaker LeanGeodesy upper bounds `d_hi^{(8)}`; do NOT require `m ≤ 7` here |
| Global optimum existence + normalization into unshiftable `G_act` (`2/3`-conn, `n - E + F = 2`, `deg ∈ {3,4,5}`, convex faces with perimeter `< 2π` yielding `3 ≤ m ≤ 7`) | Joint `∃ X_opt` (one common witness) | **`[TARGET TO PROVE IN LEAN]`** (re-prove without unlicensed `EM8`) | Cannot exclude unproved graph classes beyond proved baseline |
| 7-gon face exclusion (`m ≤ 6`) for `n ∈ {15, 16, 17}` | Joint `∃ X_opt` | **`[UNPROVED HYPOTHESIS]`** / `[NUMERICAL EVIDENCE]` | **Fallback 1**: retain `3 ≤ m ≤ 7` (`L_17^{(m ≤ 7)}(n)`) for every `n` lacking Lean 7-gon exclusion (including `n ≤ 14`) |
| Rattler face limits (`5`-gon = 0, `6`-gon `≤ 1`, sharp `k_max`) | Joint `∃ X_opt` | **`[UNPROVED HYPOTHESIS]`** / `[NUMERICAL EVIDENCE]` | **Fallback 2**: permit `r_m` up to a proved cap-area / chord bound (or unrestricted `(n, k)` up to proved Euler + `k_max^{safe}` from sphere-area excess) |
| Local vertex-face / deg-5 rhombus / `4π`-excess pruning rules | Joint `∃ X_opt` | **`[NUMERICAL EVIDENCE ONLY]`** | **Fallback 3**: **zero** local-pattern deletion — retain ALL graphs in `L_17(n)` failing no Lean-proved rule |

## Tasks

1. **SDP upper-bound audit under existing verified bounds (No mandatory higher-order SDP)**:
   - **Task 1a (Primary — Existing verified `LeanGeodesy` bounds, NO new checker required)**: Audit what rigorous upper bound `T(17) ≤ d_hi` `BVCert8` (`d_3 = 8, d_2 = 16`) or other existing verified `LeanGeodesy` certificates already prove unmodified, and prioritize structural/normalization theorems that hold directly under those verified weaker upper bounds (`d_hi^{(8)}`).
   - **Task 1b (Strictly optional — never blocking)**: Implementing a higher-order (`d = 13`) SDP verifier for Hashimoto 2026 (`51.54865°`, `doi:10.5281/zenodo.24815980`) is **explicitly NOT required** to complete M5; pursue it in a separate future mission only if purely geometric bounds under Task 1a leave downstream enumeration infeasible.
2. **Global optimum existence, normalizability, and `∀` / joint `∃ X_opt` structural theorems in Lean 4**:
   - Prove the `∀` baseline (`T(17) ≤ d_hi`, `deg(v) ≤ 5` for arbitrary separated codes `t ≥ t_D`, explicitly without assuming `m ≤ 7`).
   - Prove global optimum existence (`∃ X_*` attaining `T(17)`) and unshiftable / minimal-edge normalization yielding **one common optimal configuration `X_opt`** whose active graph `G_act` simultaneously satisfies connectivity, `2/3`-connectivity (`n ≥ 4`), planarity (`n - E + F = 2`), `deg ∈ {3, 4, 5}`, convex faces with spherical perimeter `< 2π`, and hence (from convex perimeter `< 2π` only) face-size bounds `3 ≤ m ≤ 7`.
3. **Complete pruning rules vs. explicit Fallback Paths 1, 2, 3**:
   - Attempt Lean proofs for (i) 7-gon exclusion (`n ≥ 15`) and 7-gon rattler limits (`n ≤ 14`), (ii) rattler capacities (`5`-gon = 0, `6`-gon `≤ 1`, sharp `k_max`), and (iii) candidate local vertex-face prohibitions — proving every accepted rule jointly on the same canonical optimal witness `X_opt`.
   - Combine everything into a single **integrated completeness theorem** specifying `L_17(n)` where **any** unproved family automatically preserves **Fallback 1 (heptagons `m ≤ 7`)**, **Fallback 2 (rattler capacities)**, and **Fallback 3 (local patterns)** with zero candidate deletion via unproved conditions.
4. **Bounded numerical counterexample screening (`≤ 1` CPU-hour within shared budget)**:
   - Run bounded multi-start search via `LeanTammesProblem` inside the locked shared cgroup purely for falsification screening (never for pruning).

## Mathematical success condition

ALL of the following kernel-verified in Lean 4 on standard axioms `[propext, Classical.choice, Quot.sound]` (zero `sorry`, zero `native_decide`):
1. **Universal (`∀`) baseline** proving `T(17) ≤ d_hi` (using existing verified `LeanGeodesy` bounds without requiring a `d = 13` SDP checker) and `deg(v) ≤ 5` for all codes with separation `≥ t_D`, without applying `m ≤ 7` to arbitrary non-normalized graphs.
2. **Global optimum attainment & normalizability** proving an optimal 17-point configuration exists and normalizes into an unshiftable minimal-edge optimal configuration.
3. **Integrated completeness theorem (joint `∃ X_opt`)** proving there exists **ONE common globally optimal configuration `X_opt`** that simultaneously satisfies `T(17)` attainment AND ALL adopted structural conditions in `L_17(n)` (connectivity, `2/3`-connectivity, Euler relation, `deg ∈ {3,4,5}`, convex faces of perimeter `< 2π` hence `3 ≤ m ≤ 7`, plus whichever optional bounds are proved — and automatically invoking **Fallbacks 1–3** for every unproved heptagon, rattler-capacity, or local-pattern condition).

## Verification

- `lake build` (with Lean thread parallelism `≤ 2` under `taskset -c 0,1`) and `#print axioms` (`[propext, Classical.choice, Quot.sound]`, zero `sorry`, zero `native_decide`) inside the locked shared cgroup.
- Audit trace demonstrating zero unproved hypotheses enter `L_17(n)`'s pruning filters and showing all adopted conditions hold jointly for the single witness `X_opt`.

## Stop conditions

- Stage 0 compute budget is shared across **all** Tammes `N = 17` missions (`≤ 10` CPU-hours cumulative total via `run_in_shared_cgroup.sh`; at most `1` CPU-hour for numerical counterexample screening; `0` large-scale enumeration).
- Stop and report if a candidate strictly beats `t_D`, or once `L_17(n)` (with Fallbacks 1–3) is ready for budget review prior to any enumeration.

## Reporting

Commit SHAs, Lean module/theorem names, quantifier/domain split (`∀` vs joint `∃ X_opt`), verified `d_hi` (`BVCert8` / existing verified upper bounds), exact fallback activation table (Fallbacks 1–3), screening outcome, shared-cgroup telemetry, cumulative Stage 0 CPU time, and status line for [../status.md](../status.md).

## Constraints

- **Awaiting Re-Audit**: Remains `Status: DRAFT`. Do NOT begin M5 Lean proof implementation or any `N = 17` enumeration until OpenAI ChatGPT (GPT-6.2) approves this revised mission.
- Do NOT delete or prune any search candidate using an unproved condition.
- Resource isolation: run all workers and child processes serially (no overlapping heavy compute jobs) via `scripts/run_in_shared_cgroup.sh` under locked `app-tammes17research.slice` (`MemoryMax=8G`, `MemorySwapMax=0`, `CPUQuota=400%`), enforcing the shared 10 CPU-hour watchdog, recording `memory.peak`, `cpu.stat`, disk usage (NO `du`), and OOM status. Never use `|| true` to mask tool failures.
- No unrelated library extensions (`LeanStateEstimation`, etc.); no external numerical axioms; no external submissions without requester approval.
