# Mission rectilinear-crossing-k28-M0: common Lean foundations for geometric graphs, order types and rectilinear crossings

Problem: [rectilinear-crossing-k28](../README.md)
Written: 2026-12-05 by the main agent
Status: DRAFT

## Goal

Build, in a new Lean 4 library, the shared definitions and theorems that any
formal resolution of cr̄(K_28) needs, whichever of M1, M2 or M3 succeeds:
geometric (straight-line) graphs, abstract order types as uniform rank-3
chirotopes, allowable sequences, (<= k)-edges, and the rectilinear and
pseudolinear crossing numbers. The concrete end points are Lean proofs of:

1. cr̄(K_28) <= 7234, from an explicit 28-point set;
2. the uniqueness theorem: under the known lower bounds on the
   (<= k)-edge counts, a drawing of K_28 with 7233 crossings has exactly
   one (<= k)-edge vector,
   b = (3, 9, 18, 30, 45, 63, 84, 108, 135, 167, 205, 249, 314);
3. cr̄(K_28) >= 7233, by formalizing those lower bounds (staged; see
   Tasks and Stop conditions).

This mission does not try to decide 7233 versus 7234. It makes the final
step of M1, M2 or M3 checkable in Lean against one set of definitions.

## Repository

Create `yuiseki/LeanGeometricGraphTheory` (public, Apache-2.0, like the
other libraries). Do not change the main branch of LeanComputationalGeometry
or any other existing library without the requester's approval.

Reuse rather than re-prove:

- Mathlib: `SimpleGraph` (`completeGraph`, `edgeFinset`, `Sym2`), `Finset`
  counting, `SignType`.
- LeanComputationalGeometry at `4b1c929` (Lean and Mathlib v4.35.0):
  - `Point2D`, `orient`, `NoThreeCollinear` (`Extremal/Fan.lean`);
  - `orderType`, `orient_plucker`, `convexPosition4_iff`
    (`Extremal/OrderType.lean`);
  - `crossingPairs`, `crossings`, `klein` (`Extremal/Crossing.lean`);
  - `leftCount`, `edgeLevel`, `kEdges`, `ek`, `ekLe`, `sum_ek`, the
    identity `crossings x + Σ k (n - 2 - k) e_k = 3 C(n, 4)`, and the
    invariance lemmas `ek_comp_equiv`, `ek_affine` (`Extremal/KEdge.lean`);
  - `ek_zero_eq_hullCount`, `ekLe_one_ge`, `rectilinearCrossing_seven`,
    `crossings_eight_eq` (`Extremal/KEdgeHull.lean`).

Task 1 decides how to reuse LeanComputationalGeometry: a Lake dependency
pinned to a commit, or a port of the needed modules with provenance recorded
(as LeanCirclePacking did). Record the choice and the reason. Use the same
Lean and Mathlib versions as the reused code unless there is a recorded
reason not to.

## Background to read first

- [../README.md](../README.md), [../approaches.md](../approaches.md),
  [../literature.md](../literature.md), and the reviews of M1 to M3 in
  `../reviews/` (the M3 review reports the forced vector b).
- Ábrego, Fernández-Merchant, Leaños, Salazar et al., arXiv:1102.5065
  (v2): the (<= k)-edge lower bounds, the crossing identity, and the table
  in Section 6 that gives 7233 at n = 28 for pseudolinear drawings.
- Lovász, Vesztergombi, Wagner, Welzl, and Ábrego, Fernández-Merchant
  (2004 to 2005): the bound E_{<=k} >= 3 C(k+2, 2).
- Goodman and Pollack on allowable sequences; Björner, Las Vergnas,
  Sturmfels, White, Ziegler, "Oriented Matroids", for chirotope axioms.
- Leaps in Bounds at `962d70e`:
  - `formal/LeapsInBounds/Statements/RectilinearCrossing.lean`, the trusted
    statements `GeneralPosition`, `crossings`, `LowerBound n c`,
    `UpperBound n c` (Mathlib's `segment` and `Collinear`, points in
    `ℝ × ℝ`);
  - `certificates/rectilinear-crossing/rectilinear-crossing-28-upper-7234.yml`,
    the 28 integer points of Aichholzer's `best028.asc`. This is a
    witness checked by a program, not a Lean proof (fact, read
    2026-12-05);
  - `notes/rectilinear-crossing.md` for the history of the searches.
- [../../../docs/research-assets.md](../../../docs/research-assets.md),
  section on LeanComputationalGeometry.

## Tasks

1. Design note (before any Lean): the definitions, their relations, and
   the reuse decision above. In particular:
   - a geometric graph as a `SimpleGraph V` with an injective placement
     `V -> Point2D` in general position, its crossing pairs, and a proof
     that for `completeGraph (Fin n)` the count agrees with
     LeanComputationalGeometry's `crossings`;
   - cr̄(K_n) as the minimum of `crossings` over placements in general
     position (with the minimum shown to exist);
   - a uniform rank-3 chirotope on `Fin n` (alternating, nonzero on
     distinct triples, three-term Grassmann-Plücker relations), the
     realizable chirotope of a point set (from `orderType`), and
     isomorphism of chirotopes (relabelling, reorientation if used);
   - allowable sequences, and the correspondence with chirotopes that is
     actually needed (state which direction is proved and which is only
     cited);
   - (<= k)-edges and crossings defined from a chirotope alone, so that
     the pseudolinear crossing number cr̃(K_n) is defined, with a proof
     that for realizable chirotopes these agree with the point-set
     definitions, hence cr̃(K_n) <= cr̄(K_n);
   - equivalence with the Leaps in Bounds statements: our lower and upper
     bound predicates for K_n are equivalent to `LeapsInBounds.RectilinearCrossing.LowerBound n c`
     and `UpperBound n c` (copied verbatim with provenance, or depended
     on). This anchors the faithfulness of every headline theorem to a
     statement reviewed outside this project.
2. Implement task 1's definitions and bridge lemmas, with small sanity
   theorems (for example, recover `klein` and `cr̄(K_7) = 9` through the new
   definitions).
3. Upper bound: put the 28 points of the Leaps in Bounds witness into
   Lean as integer coordinates, prove general position and the crossing
   count by kernel computation (`decide` or a verified evaluator; not
   `native_decide`), and conclude `UpperBound 28 7234` in the Leaps in
   Bounds sense.
4. Uniqueness: prove, for n = 28, that if a chirotope (hence also a point
   set) has 7233 crossings and its (<= k)-edge counts satisfy the stated
   lower bounds L_0, ..., L_12, then its vector is exactly b. Take the
   bounds as explicit hypotheses in this task, so the theorem is
   unconditional as a statement about the identity and does not wait for
   task 5. Re-derive the arithmetic (all identity coefficients positive,
   the bounds summing to exactly 7233) in the proof, not as a comment.
5. Lower bound, staged:
   - 5a: E_{<=k} >= 3 C(k+2, 2) for chirotopes (hence point sets), for the
     range of k where the paper proves it;
   - 5b: the stronger bounds of arXiv:1102.5065 that give L_9 to L_12 at
     n = 28, with page and equation numbers recorded;
   - 5c: combine with tasks 4 and the identity to obtain cr̃(K_28) >= 7233
     and cr̄(K_28) >= 7233.
6. Interfaces for M1 to M3 (statements only, as Lean `def`s and
   documented `theorem` statements to be proved later, not `axiom`s or
   `sorry` in the main build):
   - M1: what a certified "no chirotope on 28 elements has vector b" must
     state, so that with tasks 4 and 5 it yields cr̄(K_28) = 7234;
   - M2: the statement a 7233 point set must satisfy, checkable by the
     task 3 machinery;
   - M3: where a new inequality on (<= k)-edges plugs into task 4.

## Mathematical success condition

Lean theorems, in the new library, with only the standard axioms
(`propext`, `Quot.sound`, `Classical.choice`), no `sorry` and no
`native_decide`:

- the bridge from `SimpleGraph` drawings of `completeGraph (Fin n)` to
  LeanComputationalGeometry's `crossings`, and from point sets to
  realizable chirotopes, with cr̃(K_n) <= cr̄(K_n);
- the equivalence of our bound predicates with the Leaps in Bounds
  `LowerBound` and `UpperBound`;
- `UpperBound 28 7234`;
- the uniqueness theorem of task 4;
- for full completion, `LowerBound 28 7233` (task 5c). Tasks 1 to 4 and 6
  without 5c is partial completion, and must be reported as such.

## Verification

- `lake build` from a clean checkout; an axiom audit (`#print axioms`) of
  every headline theorem, recorded in the repository.
- The statement of each headline theorem reviewed for faithfulness against
  the paper (definitions of k-edge, crossing, general position, the
  minimum), by the Audit Agent, before any claim is made.
- For task 3, an independent recount of the 28-point set by a program
  outside Lean, and the source of the coordinates recorded with its URL and
  checksum.
- For task 5, each bound stated with its source location in the paper, and
  any step not proved in Lean listed explicitly.

## Stop conditions

- Stage 0 (at most 10 CPU-hours of builds and kernel computation): tasks 1
  and 2, plus a timing of the task 3 computation on a smaller set (for
  example the n = 12 or 13 optimum). Report the measured build cost and an
  extrapolation to n = 28 before running task 3 in full; larger runs only
  with the requester's approval.
- If the kernel computation for task 3 is out of reach, stop and report;
  do not switch to `native_decide` or an unverified oracle without the
  requester's approval.
- If task 5b turns out to need machinery beyond this mission (for example
  a long continuous-motion argument), stop after 5a and report the precise
  missing lemmas. Tasks 1 to 4 and 6 remain the deliverable.
- If the uniqueness of b fails under the bounds as found in the paper
  (that is, the review's arithmetic does not reproduce), stop and report
  before tasks 5 and 6; M1 and M3 depend on it.

## Reporting

Commit SHAs of the new repository, the design note, axiom audit output,
build times, the list of proved and of stated-only theorems, and a status
line for ../status.md.

## Constraints

- Separate facts from inferences.
- `systemd-run --user --scope -q -p MemoryMax=8G -p MemorySwapMax=0 -p CPUQuota=400% -- <cmd>` for builds and computations.
- No submissions to external services (Leaps in Bounds, Palomar, journals)
  without the requester's approval.
- Only the Proof Agent implements this mission, after the Audit Agent
  approves it (see [AGENTS.md](../../../AGENTS.md)).
