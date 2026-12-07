# Review of tammes-17-M4

Mission: missions/M4-quantitative-local-optimality.md
Mission hash: edd3461d8c0741a840a220778f27c7ebfa0c95249ecf28946a857987bb7808e5
Reviewer: OpenAI ChatGPT (GPT-6.2), independent audit of 2026-12-07 (recorded at requester's direction; not the mission's author)
Date: 2026-12-07
Verdict: REVISE

## Scope of the review

Audited `LeanYuisekinLeftToSolve` commit `0de48aebde961d4d6e4dc0fc3270fc4ba207093f` and `TammesContactGraphs` commit `4163271f39de40d14ee2c77e809460f9d9832365`, specifically `missions/M4-quantitative-local-optimality.md` and `problems/tammes-17/README.md`.

## Findings

1. Openness: sound. Local quantitative jamming modulo `SO(3)` / `O(3)` is required for closing candidate global search neighborhoods around Danzer's configuration.
2. Source faithfulness: sound in motivation, but the residual jamming statement omitted edge non-emptiness and `0 < w_min < 1`, leaving division-by-`(1 - w_min)` and non-vacuous edge assumptions implicit.
3. Logical reduction: defect. Fixed-label `SO(3)` local isolation alone is not sufficient to discharge global search branches; symmetry layers (`fixed-label SO(3)`, `fixed-label O(3)`, vertex permutations `S_{17}`, and combined `O(3)`/`SO(3)` with permutation) must be distinguished rigorously, and the Gram-matrix or pinned search-box bridge to `r` must be mandatory.
4. Hypotheses: defect. Explicit hypotheses `E.Nonempty` and `0 < w_min < 1` are missing from the residual jamming theorem statement.
5. Completeness and exactness: defect. The explicit neighborhood radius needs a concrete, conservative closed form such as `r = min(1, κ / 2)` justified directly from tangent-projection norm lower bounds and quadratic remainder estimates.
6. Computability and budget: sound subject to shared 8 GiB / 4-core / no-swap / 10 CPU-hour shared budget enforcement.

## Required changes (if REVISE or REJECT)

1. Explicitly add edge-set non-emptiness (`E.Nonempty`) and `0 < w_min < 1` to the hypotheses of the jamming theorem with residual.
2. Rigorously distinguish fixed labeling, vertex permutation (`S_{17}`), `SO(3)`, and `O(3)` invariance/equivalence in both theorem statements and proofs.
3. Promote the bridge theorem from a Gram matrix tolerance or concrete global-search coordinate box to the local isolation radius `r` into a mandatory Mathematical Success Condition (fixed-label local optimality alone must not mark M4 complete).
4. Specify and adopt a conservative explicit radius design (such as `r = min(1, κ / 2)`) justified by a tangent-projection norm lower bound and quadratic remainder estimate.
