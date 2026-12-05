# Review of rectilinear-crossing-k28-M0

Mission: missions/M0-foundations.md
Mission hash: db5c1a200c5e319b6836eb42963d44ded218adfe1c8ce8d125c685ddf28ee525
Reviewer: Audit Agent (Google Antigravity / Gemini 4 Neon), session of 2026-12-05; not the mission's author
Date: 2026-12-05
Verdict: REVISE

## Scope of the review

Read:
- `problems/rectilinear-crossing-k28/missions/M0-foundations.md` (commit `e920c081d400284d0e3fd82aef3feb00c6836be7`)
- `problems/rectilinear-crossing-k28/{README.md,statement.md,approaches.md,status.md}` and `reviews/M1..M3`
- `AGENTS.md` (`15c8fef`), `PROBLEMS.md`, `STATUS.md`, `logs/2026-12-05.md`, `docs/research-assets.md`
- Direct source checks in sibling repositories:
  - `LeanComputationalGeometry` at `4b1c929`: `Extremal/OrderType.lean` and `Extremal/KEdge.lean`
  - `leaps-in-bounds` at `962d70e`: `formal/LeapsInBounds/Statements/RectilinearCrossing.lean`

Not read: full text of Ábrego et al. (`arXiv:1102.5065` v2) or Björner et al. ("Oriented Matroids"); mathematical facts checked from standard oriented-matroid / allowable-sequence theory and the verified Lean sources above.

## Findings

1. **Openness: sound (common foundation mission).**
   - `cr̄(K_28) ∈ {7233, 7234}` remains open as of 2026-12-05. M0 is scoped as a shared Lean 4 foundation (known upper bound `7234`, uniqueness of vector `b` at `7233`, staged known lower bound `7233`, and interfaces for M1–M3) and explicitly does not claim to decide `7233` vs. `7234`.

2. **Source faithfulness & library reuse: mostly sound, with one toolchain clarification needed.**
   - Fact (verified directly in `LeanComputationalGeometry` `4b1c929`): `orderType`, `orient_plucker`, `plucker_signs`, `leftCount`, `edgeLevel`, `kEdges`, `ek`, `ekLe`, `crossings_add_sum_ek` all exist as stated.
   - Fact (verified directly in `leaps-in-bounds` `962d70e`): `LeapsInBounds.RectilinearCrossing` defines `GeneralPosition`, `crossingPairs`, `crossings`, `LowerBound`, and `UpperBound` on `p : Fin n → ℝ × ℝ` using Mathlib `Collinear ℝ` and `segment ℝ`, under Lean `v4.36.0` (different toolchain/Mathlib revision from `LeanComputationalGeometry`'s `v4.35.0`). Therefore `leaps-in-bounds` cannot be imported as a Lake dependency alongside `LeanComputationalGeometry` `4b1c929`; Task 1 should specify verbatim statement copy with provenance (the Challenge/Solution `Iff.rfl` pattern already used in `LeanCirclePacking`) rather than leaving "or depended on" open.
   - Responsibility boundary for `LeanGeometricGraphTheory`: Task 1 should explicitly state that general planar predicates, hulls, triangulations, and integer/rational geometry remain in `LeanComputationalGeometry`, while `LeanGeometricGraphTheory` owns geometric graphs (`SimpleGraph` + placement), acyclic uniform rank-3 chirotopes / abstract order types, allowable sequences, `(<= k)`-edge lower bounds, and crossing-number theory.

3. **Logical reduction & mathematical definitions: DEFECT (blocking).**
   - **Defect 3a — Missing acyclicity axiom for uniform rank-3 chirotopes:**
     Task 1 (lines 88–98) defines a uniform rank-3 chirotope only by *"alternating, nonzero on distinct triples, three-term Grassmann-Plücker relations"*, and then defines `(<= k)`-edges, `cr̃(K_n)`, Task 4 (uniqueness), and Task 5a–5c (`E_{<=k} >= 3 C(k+2, 2)` and `cr̃(K_28) >= 7233`) over that structure.
     - Without **acyclicity** (equivalently: no positive circuit / existence of a positive covector, corresponding to an affine rather than projective oriented matroid), the structure is a *projective* uniform rank-3 oriented matroid, **not** an abstract order type (affine simple pseudoline arrangement).
     - Counterexample (elementary, `n = 4`): take 4 points in the plane with point `4` strictly inside triangle `123`, and reorient element `4` (negate `χ(i, j, k)` whenever `4 ∈ {i, j, k}`). The resulting sign map still satisfies alternation, non-vanishing on distinct triples, and all three-term Grassmann-Plücker relations, yet every pair `{i, j}` has one remaining point on each side (`leftCount = 1` on both sides), so `e_0 = E_{<=0} = 0 < 3`. Thus `E_{<=0} >= 3`, `E_{<=k} >= 3 C(k+2, 2)`, Task 4, and Task 5c are **false** for general (non-acyclic) uniform rank-3 chirotopes.
   - **Defect 3b — Ambiguous `reorientation` in chirotope isomorphism:**
     Task 1 writes *"isomorphism of chirotopes (relabelling, reorientation if used)"*. Single-element reorientation corresponds to moving the line at infinity in $\mathbb{RP}^2$: it destroys acyclicity and does **not** preserve `k`-edges or crossing counts. Only vertex relabelling and **global sign negation** (`χ ↦ -χ`, corresponding to reflection) preserve abstract order types, `(<= k)`-edges, and crossings.
   - **Defect 3c — Unspecified proof direction between chirotopes and allowable sequences:**
     Task 1 leaves open *"the correspondence with chirotopes that is actually needed (state which direction is proved and which is only cited)"*. However, the standard proofs of Task 5a (`E_{<=k} >= 3 C(k+2, 2)`) and Task 5b (`L_9..L_12` from `arXiv:1102.5065`) use allowable sequences / circular sequences (or direct acyclic-chirotope arguments), and M1 searches allowable sequences while M0 Task 6 states M1's interface in terms of *"no chirotope on 28 elements has vector b"*. If a needed bridge direction is merely "cited" rather than proved in Lean, Task 5c (`LowerBound 28 7233`) and the M1→M0 composition cannot close without `sorry` or extra axioms. Task 1 must specify which single model (acyclic uniform rank-3 chirotopes or simple allowable sequences) carries the formal proof of Tasks 4–5 and M1's interface, and prove the exact bridge direction needed from realizable point sets (`GeneralPosition → acyclic chirotope` and, if allowable sequences are used for Tasks 5/M1, `acyclic chirotope → allowable sequence` or `GeneralPosition → allowable sequence`).

4. **Hypotheses: sound.**
   - M0 does not rely on any unproven conjecture. Task 4 explicitly takes `L_0..L_12` as hypotheses and re-derives the uniqueness arithmetic inside Lean; Stop condition 4 halts before Tasks 5–6 if the arithmetic fails to reproduce.

5. **Completeness and exactness: mostly sound (modulo Defect 3a–3c).**
   - Requiring kernel computation (no `native_decide`, no `sorry`, standard axioms only), an independent external recount of `best028.asc` with URL/checksum, and `#print axioms` audit is rigorous.
   - Note for Task 3 (`UpperBound 28 7234`): $\binom{28}{4} = 20{,}475$ 4-tuples is a substantial kernel computation; gating it behind a Stage 0 timing run on `n = 12` or `13` is good practice.

6. **Computability, scope, and M1–M3 dependencies: sound in spirit, minor staging improvement recommended.**
   - Stage 0 (`<= 10 CPU-hours` for Tasks 1–2 + small-`n` Task 3 timing) is well-bounded.
   - Because M1 and M3 depend on Task 4 (uniqueness of `b`) and Task 6 (interfaces) rather than on Task 3's 28-point kernel computation or Task 5b's heavy lower-bound formalization, staging M0 into explicit milestones—Milestone A (Tasks 1, 2, 4, 6), Milestone B (Task 3), Milestone C (Tasks 5a–5c)—will unblock M1/M3 interfaces early and keep partial completion clean.
   - The temporary placement of M0–M3 dependency notes in `problems/rectilinear-crossing-k28/status.md` (to avoid invalidating M1–M3 approvals) is valid under `AGENTS.md`, provided Task 6's M1 interface aligns with M1's actual SAT domain (allowable sequences vs. acyclic chirotopes).

## Required changes (if REVISE or REJECT)

1. **Add acyclicity to the chirotope definition (Task 1, Tasks 4–6):**
   Define abstract order types as **acyclic** uniform rank-3 chirotopes (explicitly stating the acyclicity axiom—e.g., no positive circuit / existence of a positive covector—and proving that every realizable `orderType` of a general-position point set in `ℝ^2` is acyclic). Restrict isomorphism to relabelling and global sign negation (`χ ↦ -χ`), explicitly excluding single-element reorientation.
2. **Fix the formal bridge between point sets, acyclic chirotopes, and allowable sequences (Task 1, Task 5, Task 6):**
   Remove the ambiguity of "state which direction is proved and which is only cited" for any bridge needed to close Tasks 5a–5c or M1's interface without `sorry`. Specify whether Tasks 5a–5c and M1's Task 6 interface are proved directly over acyclic uniform rank-3 chirotopes or over simple allowable sequences, and require proving the corresponding direction(s) in Lean (at minimum `GeneralPosition →` the chosen model, plus `acyclic chirotope ↔ allowable sequence` for whichever direction M1's SAT certificate requires).
3. **Clarify the `LeapsInBounds` reuse path and `LeanGeometricGraphTheory` boundary (Repository / Task 1):**
   Note that `leaps-in-bounds` (`v4.36.0`) and `LeanComputationalGeometry` (`v4.35.0`) use different toolchains, so the `LeapsInBounds.RectilinearCrossing` statements should be copied verbatim with provenance (matched by `Iff.rfl`), and state the explicit responsibility boundary between `LeanComputationalGeometry` and `LeanGeometricGraphTheory`.
4. **Separate milestones cleanly for M1–M3 consumers (Tasks / Stop conditions):**
   Allow Task 4 (uniqueness of `b`) and Task 6 (M1–M3 interfaces) to be completed and reviewed independently of Task 3's full `n = 28` kernel run and Task 5b's lower-bound formalization.
