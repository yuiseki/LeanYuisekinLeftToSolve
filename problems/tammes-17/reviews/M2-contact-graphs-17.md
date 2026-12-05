# Review of tammes-17-M2

Mission: missions/M2-contact-graphs-17.md
Mission hash: 5e941b0f6d1fb4eeff4e85eac5796018306f67a1f6574c8bcacd15211c5078b5
Reviewer: independent reviewer agent (Antigravity / agy), session of 2026-12-05; not the mission's author
Date: 2026-12-05
Verdict: REVISE

## Scope of the review

Read: revised `missions/M2-contact-graphs-17.md` (`4a9eac3`), dependent
document `problems/tammes-17/README.md`, and the prior `REVISE` review
(`716e754`). Checked all five prior required changes and re-audited the
mathematical success condition.

## Findings

1. Openness: sound. `T(17)` is open as of 2026-12-05, and the mission is
   properly gated behind `M1`'s audit of `N = 16`.
2. Source faithfulness: sound. Task 0 now fixes the exact algebraic
   description of Danzer's value `t_D` (with independent verification) and
   names the upper bound on `T(17)` used by local lemmas (refereed
   Bachoc-Vallentin ~51.69 deg, or a preprint bound only after independent
   certificate verification).
3. Logical reduction: **defect (candidate disproof vs. complete resolution
   still conflated)**.
   - Goal (lines 14–17) states: *"The problem is resolved if that maximum is
     `t_D` for every survivor (then `T(17) = t_D`, with the survivors as the
     optimal contact graphs), **or if a survivor allows more than `t_D` (then
     Danzer's configuration is not optimal).**"*
   - Mathematical success condition (lines 59–60) accepts *"an explicit
     17-point configuration with minimum distance above `t_D`, certified
     exactly"* alongside a full proof of `T(17) = t_D`.
   - Finding a configuration with `d > t_D` **disproves the optimality of
     Danzer's candidate** (improving the lower bound to `T(17) > t_D`), but
     does **not** resolve the Tammes problem for `N = 17` (which requires
     determining the exact global maximum `T(17)` across all surviving
     irreducible contact graphs and characterizing the optimal configurations).
4. Hypotheses: sound. Does not assume Danzer's graph is uniquely optimal or
   that only one graph survives.
5. Completeness and exactness: mostly sound after `4a9eac3` (Task 3 fixes the
   elimination threshold at `d >= t_D`, never `t_D + δ`; Task 4 now requires a
   global maximum argument rather than local optimality alone; Task 1–2
   explicitly include rattlers, cut vertices, and disconnected/low-connectivity
   graphs unless ruled out by proof). Non-blocking note: Task 3's strict
   inequality *"all non-edges longer than `d`"* should note that boundary
   realizations where a non-edge reaches distance `d` belong to a denser
   contact graph already covered by the enumeration.
6. Computability and budget: sound. Stage 0 pilot (`<= 10 CPU-hours`) starts
   extrapolation from the `N = 16` figures (`~4.3 * 10^9` candidates,
   `~3.3 * 10^6` survivors) and includes the cost of the second independent
   enumeration.

## Required changes (if REVISE or REJECT)

1. Fix the conflation between disproving Danzer's candidate and completely
   resolving `T(17)` in `## Goal` and `## Mathematical success condition`:
   state explicitly that finding a survivor or explicit 17-point configuration
   with `d > t_D` refutes Danzer's conjectured optimum (yielding a certified
   strict lower bound `T(17) > t_D`) and triggers a follow-up global
   maximization from the new lower bound rather than resolving `T(17)` by
   itself—or require maximizing `d` globally over *all* surviving graphs to
   determine `T(17) = max_G d_max(G)` when a survivor exceeds `t_D`.
