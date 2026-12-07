# Mission tammes-17-M5: global necessary conditions, full completeness fallbacks, and SDP audit

Problem: [tammes-17](../README.md)
Written: 2026-12-07 by Google Antigravity (Gemini 4 Neon)
Revised: 2026-12-07 after REVISE verdict by OpenAI ChatGPT (GPT-6.2)
Status: DRAFT. Revised 2026-12-07 after REVISE verdict by OpenAI ChatGPT (GPT-6.2); awaiting re-audit (see [AGENTS.md](../../../AGENTS.md#mission-review-and-ready)).

## Goal

Establish strictly proved necessary conditions on 17-point spherical codes (`d ∈ [t_D, d_hi]`) BEFORE any large-scale `N = 17` graph enumeration or pruning runs. Explicitly separate **universal conditions holding for EVERY optimal configuration (`∀ X_opt`)** from **existential structural theorems holding for AT LEAST ONE optimal configuration (`∃ X_opt`)**, define mandatory **complete search fallbacks for EVERY unproved pruning family** (heptagons, rattler limits, AND local forbidden patterns), restrict SDP strengthening strictly to demonstrated need beyond `BVCert8`, and prohibit deleting any search candidate via unproved conditions.

## Repository

`yuiseki/TammesContactGraphs` (for contact-graph proofs; read-only calls to `LeanGeodesy` `BVCert8`; bounded screening via `LeanTammesProblem` read-only CLI). Do NOT extend unrelated libraries (`LeanStateEstimation`, etc.).

## Background to read first

- [../README.md](../README.md), [M1](M1-audit-15-16.md), [M2](M2-contact-graphs-17.md).
- [../../../surveys/2026-12-07-tammes-17-assets-and-strategy.md](../../../surveys/2026-12-07-tammes-17-assets-and-strategy.md) (Section 4: triangle-area counterexample `(t_D, t_D, 100°)`, 7-gon bounds, Hashimoto `d = 13` vs `BVCert8` audit).
- `LeanGeodesy/LeanGeodesy/Spherical/BachocVallentinCert8.lean` and `Tammes18BV8.lean`.

## Universal (`∀ X_opt`) vs. Existential (`∃ X_opt`) Discipline & Epistemic Table

1. **Quantifier distinction (mandatory in all Lean statements)**:
   - **Universal (`∀ X_opt`)**: statements true for *every* optimal `17`-point configuration (indeed every `d`-separated configuration `d ≥ t_D`), e.g., `deg(v) ≤ 5`, no contact face of size `≥ 8` (from `8 t_D > 2π`), and global SDP upper bound `T(17) ≤ d_hi`.
   - **Existential (`∃ X_opt`)**: structural normal-form theorems true for *at least one* optimal `17`-point configuration obtained via minimal-edge / unshiftable normalization (removing rattlers and shifting vertices without decreasing separation): `G_act` (`n ≤ 17` vertices, `k = 17 - n` rattlers) is connected, 2-connected, planar with `n - E + F = 2`, 3-connected (for `n ≥ 4`), `deg ∈ {3, 4, 5}`, and convex faces `3 ≤ m ≤ 7`. Explicitly note that `∃ X_opt` suffices to determine the optimal *value* `T(17)` (whereas full classification of *all* optimal configurations up to isometry must also handle non-minimal-edge optima if M4 is passed).
2. **Prohibition on unproved candidate deletion**:
   - **Hard rule**: No condition classified `[REFUTED]`, `[UNPROVED HYPOTHESIS]`, or `[NUMERICAL EVIDENCE ONLY]` may EVER delete or prune any candidate configuration or graph from the search space. Only `[PROVED IN LEAN]` theorems enter `L_17`.

| Candidate statement | Quantifier | Epistemic status | Fallback if NOT proved in Lean |
|---|---|---|---|
| `Area(Δ) ≥ A_3(t_D)` for every side-`≥ t_D` triangle | `∀` | **`[REFUTED BY COUNTEREXAMPLE]`** (`0.20039 < 0.38262` at `(t_D, t_D, 100°)`) | **Permanently banned** |
| Global SDP upper bound `T(17) ≤ d_hi`, `deg ≤ 5`, max face `≤ 7` | `∀` | **`[TARGET TO PROVE IN LEAN]`** | Use existing `BVCert8` bound `d_hi^{(8)}`; trivial `deg ≤ 5` from `6 α(t_D) > 2π`, `m ≤ 7` from `8 t_D > 2π` |
| Unshiftable core: connected, 2-conn, 3-conn, `n-E+F=2`, convex faces | `∃ X_opt` | **`[TARGET TO PROVE IN LEAN]`** (re-prove without unlicensed `EM8`) | Cannot restrict graph enumeration beyond proved class |
| 7-gon face exclusion (`m ≤ 6`) for `n ∈ {15, 16, 17}` (Route 1/2 + `> 4.74 sr` min area) | `∃ X_opt` | **`[UNPROVED HYPOTHESIS]`** / `[NUMERICAL EVIDENCE]` | **Fallback 1**: retain `3 ≤ m ≤ 7` (`L_17^{(m ≤ 7)}(n)`) for every `n` lacking Lean 7-gon exclusion (including `n ≤ 14`) |
| Rattler face limits (`5`-gon = 0, `6`-gon `≤ 1`, sharp `k_max`) | `∃ X_opt` | **`[UNPROVED HYPOTHESIS]`** / `[NUMERICAL EVIDENCE]` | **Fallback 2**: permit `r_m` up to a proved cap-area / chord bound (or unrestricted `(n, k)` up to proved Euler + `k_max^{safe}` from sphere-area excess) |
| Local vertex-face / deg-5 rhombus / `4π`-excess pruning rules | `∃ X_opt` | **`[NUMERICAL EVIDENCE ONLY]`** | **Fallback 3**: **zero** local-pattern deletion — retain ALL graphs in `L_17(n)` failing no Lean-proved rule |

## Tasks

1. **SDP upper-bound audit (`d_hi`): Minimal escalation policy**:
   - **Task 1a (Default — Existing `LeanGeodesy` `BVCert8`, `d_3 = 8, d_2 = 16`, NO checker changes)**: Test what rigorous `T(17) ≤ d_hi^{(8)}` `BVCert8` certifies unmodified (~`51.69°`), and evaluate whether M5's structural and rattler bounds can close purely geometrically using `d_hi^{(8)}`.
   - **Task 1b (Strictly conditional strengthening — Hashimoto `d = 13`)**: Only implement a new `d = 13` SDD-SOS Lean checker (verifying Hashimoto 2026's `51.54865°`, `doi:10.5281/zenodo.24815980`) **if and only if** Task 1a + geometric refinements fail to suffice (e.g., if `5 d_hi / 2 < π - t_D` cannot be replaced cleanly under `d_hi^{(8)}`). Do NOT build a `d = 13` checker speculatively.
2. **Universal & existential baseline structural theorems in Lean 4**:
   - Prove the `∀ X_opt` baseline (`T(17) ≤ d_hi`, `deg ≤ 5`, `8 t_D > 2π`) and the `∃ X_opt` unshiftable minimal-edge contact-graph theorem (`n - E + F = 2`, 2/3-connectivity, `3 ≤ m ≤ 7`) independently using `LeanGeodesy`/`LeanSphericalCovering` (zero unlicensed `EM8` code).
3. **Complete pruning rules vs. explicit Fallback Paths 1, 2, 3**:
   - Attempt Lean proofs for (i) 7-gon exclusion (`n ≥ 15`) and 7-gon rattler bounds (`n ≤ 14`), (ii) rattler capacity (`5`-gon = 0, `6`-gon `≤ 1`, sharp `k_max`), and (iii) candidate local vertex-face prohibitions.
   - Produce a dual-mode formal specification `L_17(n)` where **any** unproved family (`7`-gon exclusion, rattler bounds, or local forbidden patterns) automatically triggers its complete fallback (**Fallback 1 / 2 / 3**) with zero heuristic deletion.
4. **Bounded numerical counterexample screening (`≤ 1` CPU-hour within shared budget)**:
   - Run bounded multi-start search via `LeanTammesProblem` inside the locked shared cgroup purely for falsification screening (never for pruning).

## Mathematical success condition

- A Lean-verified (standard axioms `[propext, Classical.choice, Quot.sound]` only) upper bound `T(17) ≤ d_hi` (justifying any strengthening beyond `BVCert8` as strictly necessary).
- A complete Lean-verified contact-graph specification `L_17(n)` covering all `n ≤ 17`, explicitly labeling every theorem as `∀ X_opt` or `∃ X_opt` and enforcing **Fallback 1 (heptagons)**, **Fallback 2 (rattler capacities)**, and **Fallback 3 (local patterns)** for every unproved family so zero valid configurations can be silently dropped.

## Verification

- `lake build -j 2` and `#print axioms` (`[propext, Classical.choice, Quot.sound]`, zero `sorry`, zero `native_decide`) inside the locked shared cgroup.
- Audit trace demonstrating zero unproved hypotheses enter `L_17(n)`'s pruning filters.

## Stop conditions

- Stage 0 compute budget is shared across **all** Tammes `N = 17` missions (`≤ 10` CPU-hours cumulative total via `run_in_shared_cgroup.sh`; at most `1` CPU-hour for numerical counterexample screening; `0` large-scale enumeration).
- Stop and report if a candidate strictly beats `t_D`, or once `L_17(n)` (with exact Fallbacks 1–3) is ready for budget review prior to any enumeration.

## Reporting

Commit SHAs, Lean module/theorem names, quantifier classification (`∀` vs `∃`), verified `d_hi` and necessity justification if `d = 13` was pursued, exact fallback activation table (Fallbacks 1–3), screening outcome, shared-cgroup telemetry, cumulative Stage 0 CPU time, and status line for [../status.md](../status.md).

## Constraints

- **Awaiting Re-Audit**: Remains `Status: DRAFT`. Do NOT begin M5 Lean proof implementation or any `N = 17` enumeration until OpenAI ChatGPT (GPT-6.2) approves this revised mission.
- Do NOT delete or prune any search candidate using an unproved condition.
- Resource isolation: run all workers and child processes via `scripts/run_in_shared_cgroup.sh` under locked `app-tammes17research.slice` (`MemoryMax=8G`, `MemorySwapMax=0`, `CPUQuota=400%`), enforcing the shared 10 CPU-hour automatic stop watchdog, recording `memory.peak`, `cpu.stat`, disk usage (NO `du`), and OOM status. Never use `|| true` to mask tool failures.
- No unrelated library extensions (`LeanStateEstimation`, etc.); no external numerical axioms; no external submissions without requester approval.
