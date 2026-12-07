# Review of tammes-17-M5

Mission: missions/M5-global-necessary-conditions.md
Mission hash: 678e32717497aae82172463be0add79474b8b7752dae7a0a21a785be637a3098
Reviewer: OpenAI ChatGPT (GPT-6.2), independent audit of 2026-12-07 (recorded at requester's direction; not the mission's author)
Date: 2026-12-07
Verdict: REVISE

## Scope of the review

Audited `LeanYuisekinLeftToSolve` commit `0de48aebde961d4d6e4dc0fc3270fc4ba207093f` and `TammesContactGraphs` commit `4163271f39de40d14ee2c77e809460f9d9832365`, specifically `missions/M5-global-necessary-conditions.md` and `surveys/2026-12-07-tammes-17-assets-and-strategy.md`.

## Findings

1. Openness: sound. Pre-enumeration structural reductions are needed to make `N = 17` global elimination tractable without compromising completeness.
2. Source faithfulness: sound on the triangle-area counterexample and Hashimoto `d = 13` vs `BVCert8` gap.
3. Logical reduction: defect. The draft conflates necessary conditions holding for *every* optimal configuration with existential structural properties holding for *at least one* optimal configuration (after minimal-edge / unshiftable normalization).
4. Hypotheses: defect. Complete fallback specifications were mandated for heptagons (`m <= 7`), but unproved rattler-capacity bounds (`5`-gon/`6`-gon/`k_max`) and unproved local forbidden patterns also require explicit complete fallback search rules.
5. Completeness and exactness: defect. Needs an explicit unconditional ban on deleting any search candidate via unproved conditions, while limiting SDP checker strengthening strictly to cases where existing `BVCert8` bounds prove insufficient.
6. Computability and budget: sound subject to shared 8 GiB / 4-core / no-swap / 10 CPU-hour shared budget enforcement and Stage 0 no-large-enumeration constraints.

## Required changes (if REVISE or REJECT)

1. Strictly distinguish necessary conditions holding for every optimal configuration (`∀ X_opt`) from structural existence theorems holding for at least one optimal configuration (`∃ X_opt`).
2. Explicitly specify complete search fallbacks not only for heptagon exclusion (`m <= 7`), but also for unproved rattler-capacity limits and unproved local forbidden patterns.
3. Restrict SDP upper-bound strengthening (`d = 13` verifier work) strictly to cases where it is demonstrably necessary beyond existing `BVCert8`.
4. Maintain an explicit unconditional ban on pruning or deleting search candidates using any unproved condition.
