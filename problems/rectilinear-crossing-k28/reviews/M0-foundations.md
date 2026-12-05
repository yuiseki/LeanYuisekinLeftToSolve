# Review of rectilinear-crossing-k28-M0

Mission: missions/M0-foundations.md
Mission hash: 85c2a09fb03834b25acb5f83e873884a7c4fb8a323b14ff9e175fe0ccb4548e3
Reviewer: Audit Agent (Google Antigravity / Gemini 4 Neon), session of 2026-12-05; not the mission's author
Date: 2026-12-05
Verdict: APPROVE

## Scope of the review

Read:
- Revised `problems/rectilinear-crossing-k28/missions/M0-foundations.md` (commit `69185b654e7ed1b7cc3938a20d562f775c687dc4`)
- `problems/rectilinear-crossing-k28/{README.md,status.md}` and the prior `REVISE` review (`46c7fc6`, PR #3)
- Cross-checked the acyclicity sign condition directly against `orient_four` in `LeanComputationalGeometry/Extremal/OrderType.lean` (`4b1c929`) and against the `n = 4` single-element reorientation counterexample.

## Findings

1. **Openness: sound.**
   - `cr̄(K_28) ∈ {7233, 7234}` remains open as of 2026-12-05. M0 is scoped strictly as the minimal shared Lean 4 foundation (`UpperBound 28 7234`, uniqueness of vector `b`, `LowerBound 28 7233`, and interfaces for M1–M3) and does not attempt to decide `7233` vs. `7234`.

2. **Source faithfulness & library reuse: sound.**
   - Prior Required Change #3 is resolved: `LeanComputationalGeometry` (`4b1c929`, Lean `v4.35.0`) is pinned as a Lake dependency with clear ownership of planar predicates, `orderType`, `crossings`, `(<= k)`-edges, and `crossings_add_sum_ek`; `LeanGeometricGraphTheory` owns only the Leaps in Bounds bridge, abstract order types, the one-way reduction, `(<= k)`-edge lower bounds, and the K28 theorems/interfaces; and `leaps-in-bounds` (`962d70e`, Lean `v4.36.0`) statements are copied verbatim with provenance and verified by `Iff.rfl` on the original toolchain.

3. **Logical reduction & mathematical definitions: sound (all prior defects resolved).**
   - **Acyclicity & isomorphism (Prior Required Change #1 resolved):**
     Abstract order types are now defined as uniform alternating rank-3 sign maps satisfying three-term Grassmann-Plücker relations **and** acyclicity: for all distinct `a, b, c, d`, the four signs `χ(b, c, d), -χ(a, c, d), χ(a, b, d), -χ(a, b, c)` are not all equal. Verified directly:
     - For real point sets in general position, `orient_four` (`orient b c d - orient a c d + orient a b d - orient a b c = 0` in `LeanComputationalGeometry`) implies these four signs cannot all agree, so `orderType x` is acyclic.
     - For the `n = 4` single-element reorientation counterexample (point `4` inside triangle `123`, then reorienting `4`), all four signs become `-1`, so the counterexample is excluded.
     - Isomorphism is restricted to vertex relabelling and global negation `χ ↦ -χ`, explicitly excluding single-element reorientation.
   - **One-way reduction sufficiency (Prior Required Change #2 resolved):**
     Verified that one-direction reductions (`point set → combinatorial object`) completely close the logic for both possible resolutions of `cr̄(K_28)` without needing realizability, the topological representation theorem, general oriented-matroid theory, or `allowable sequence ↔ chirotope` equivalence:
     - *If `cr̄(K_28) = 7234` (via M1):* `GeneralPosition p` + `crossings p <= 7233` → (Milestone A item 1 + Milestone C `LowerBound 28 7233`) `crossings x = 7233` and `ekLe x k >= L_k` → (Milestone A item 4) `(ekLe x) = b` → (Milestone A item 2) `orderType x` is an `AbstractOrderType` satisfying `IsVectorB` → contradicts M1's `¬ ∃ χ, AbstractOrderType χ ∧ IsVectorB χ`, yielding `LowerBound 28 7234`; combined with Milestone B (`UpperBound 28 7234`), this settles `cr̄(K_28) = 7234`.
     - *If `cr̄(K_28) = 7234` (via M3):* a new point-set inequality excluding `b` plugs directly into Milestone A item 4 to yield `LowerBound 28 7234`.
     - *If `cr̄(K_28) = 7233` (via M2):* Milestone B's kernel checker proves `UpperBound 28 7233`, which combined with Milestone C (`LowerBound 28 7233`) settles `cr̄(K_28) = 7233`.
     - Milestone C (`L_0..L_12`) is required only for point sets; any intermediate object (such as circular sequences) requires only the direction from point sets to that object. M1 retains responsibility for proving that its encoding accepts every `AbstractOrderType` (or a sound superset of point-set order types).

4. **Hypotheses: sound.**
   - No unproven hypothesis is used as a premise; Milestone A item 4 takes `L_0..L_12` explicitly as hypotheses and re-derives the uniqueness arithmetic inside Lean, with a stop condition if the paper's bounds fail to reproduce it.

5. **Completeness and exactness: sound.**
   - Requires standard axioms only (`propext`, `Quot.sound`, `Classical.choice`), no `sorry`, no `native_decide`, clean `lake build`, `#print axioms` audit, `Iff.rfl` check of the Leaps in Bounds statements, and an independent external recount of `best028.asc` with URL and checksum.

6. **Computability, budget, and milestone staging: sound.**
   - Prior Required Change #4 is resolved: Milestones A (definitions, reduction, uniqueness, interfaces), B (`UpperBound 28 7234`), and C (`LowerBound 28 7233`) are cleanly separated so M1–M3 consumers are not blocked by Milestone B's full `n = 28` kernel run or Milestone C2.
   - Stage 0 (`<= 10 CPU-hours`) covers Milestone A plus small-`n` (`n = 12, 13`) timing for Milestone B before any full `n = 28` kernel computation.

## Required changes (if REVISE or REJECT)

None.
