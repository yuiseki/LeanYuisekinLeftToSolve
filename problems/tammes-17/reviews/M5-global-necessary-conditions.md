# Review of tammes-17-M5

Mission: missions/M5-global-necessary-conditions.md
Mission hash: 4ca4f970c3321e6b377846a2551d854a04b006ff5586e9e6caa7308debe44258
Reviewer: OpenAI ChatGPT (GPT-6.2), independent audit of 2026-12-08 (recorded at requester's direction; not the mission's author)
Date: 2026-12-08
Verdict: REVISE

## Scope of the review

Audited revised `missions/M5-global-necessary-conditions.md` (`LeanYuisekinLeftToSolve` commit `a76527287835a4ce5225a41bf3cb2b05fcf8b467` and `TammesContactGraphs` commit `7db06b2a8f3648ca4dc3bfd6da4e197da35a3993`), following the prior 2026-12-07 `REVISE` review on hash `678e32717497aae82172463be0add79474b8b7752dae7a0a21a785be637a3098`.

## Findings

1. Quantifier & face-size defect: The revised draft still places the face-size bound `m ≤ 7` (which relies on convex face perimeter `< 2π`) inside the universal (`∀`) class alongside `deg ≤ 5` and `T(17) ≤ d_hi`. An arbitrary spherical placement or arbitrary contact graph can have non-convex / unnormalized faces or longer boundaries, so `m ≤ 7` belongs strictly to normalized optimal configurations whose contact faces are proved convex with perimeter `< 2π`.
2. Attainment & normalizability gap: The mission must explicitly state and require proof of (a) existence of a globally optimal 17-point configuration attaining `T(17)` and (b) normalizability of any optimal configuration into a minimal-edge / unshiftable optimal configuration.
3. Missing integrated completeness condition: Proving individual `∃ X_opt` structural lemmas separately does not imply a single common witness; M5 must require an integrated completeness theorem showing there exists one single globally optimal 17-point configuration simultaneously satisfying ALL adopted structural conditions (with fallbacks applied uniformly).
4. Fallbacks & candidate-pruning ban: Complete search fallbacks for unproved rattler limits and local forbidden patterns must be preserved alongside the unconditional ban on pruning candidates via unproved conditions.
5. SDP escalation scope: Even where `BVCert8` alone does not yield the strongest known upper bound, structural theorems should first be formulated to hold under already-verified weaker upper bounds (e.g., `BVCert8`), without making higher-order (`d = 13`) SDP verifier implementation mandatory.

## Required changes (if REVISE or REJECT)

1. Remove `m ≤ 7` (convex face perimeter `< 2π` bound) from the universal `∀` conditions on arbitrary spherical configurations/graphs, restricting it to normalized configurations proved to have convex faces of perimeter `< 2π`.
2. Explicitly add Lean proof requirements for global optimum attainment (`∃ X_opt` attaining `T(17)`) and normalizability into an unshiftable minimal-edge optimal configuration.
3. Require a single integrated completeness theorem establishing existence of ONE globally optimal configuration simultaneously satisfying ALL adopted structural conditions in `L_17(n)` (with Fallbacks 1–3).
4. Retain full complete-search fallbacks for unproved heptagon, rattler-capacity, and local-pattern conditions, and retain the unconditional ban on candidate deletion via unproved conditions.
5. Prioritize structural theorems valid under existing verified weaker upper bounds (`BVCert8`, etc.), removing any mandatory requirement to implement a higher-order (`d = 13`) SDP verifier.
