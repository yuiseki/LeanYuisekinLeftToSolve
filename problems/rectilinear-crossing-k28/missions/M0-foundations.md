# Mission rectilinear-crossing-k28-M0: minimal Lean foundations for deciding cr̄(K_28)

Problem: [rectilinear-crossing-k28](../README.md)
Written: 2026-12-05 by the main agent
Revised: 2026-12-05 after the Audit Agent's review in [PR #3](https://github.com/yuiseki/LeanYuisekinLeftToSolve/pull/3)
Status: READY. Approved in [../reviews/M0-foundations.md](../reviews/M0-foundations.md)

## Goal

Build the smallest set of Lean definitions and theorems through which the
outcome of M1, M2 or M3 becomes a Lean theorem about cr̄(K_28). The
end points are:

- `UpperBound 28 7234`, from an explicit 28-point set;
- the uniqueness theorem: under the known lower bounds L_0, ..., L_12 on
  the (<= k)-edge counts E_{<=k}, a 28-point set in general position with
  7233 crossings has exactly the (<= k)-edge vector
  b = (3, 9, 18, 30, 45, 63, 84, 108, 135, 167, 205, 249, 314);
- `LowerBound 28 7233`, by proving L_0, ..., L_12 for point sets.

Here `LowerBound` and `UpperBound` are the Leaps in Bounds statements (see
Repository). This mission does not decide 7233 versus 7234.

## Scope: only the reductions K28 needs

Every reduction used in this project goes in one direction: from a
28-point set in general position to a combinatorial object. No theorem in
the other direction (realizability of an abstract object, or "every
abstract order type comes from an allowable sequence") is needed, and none
is to be formalized.

- If M1 proves that no object of its class has vector b: a point set with
  7233 crossings has vector b (uniqueness theorem plus L_0..L_12 for point
  sets), its order type is an object of M1's class with vector b
  (soundness of the reduction), a contradiction. With the upper bound this
  gives cr̄(K_28) = 7234.
- If M2 finds a point set with 7233 crossings: its count is checked by the
  machinery of milestone B, and `LowerBound 28 7233` (milestone C) gives
  cr̄(K_28) = 7233.

So the lower bounds L_k are needed for point sets only. The pseudolinear
crossing number, lower bounds for pseudolinear drawings, the crossing
identity for abstract order types, the topological representation theorem,
and a general theory of oriented matroids are out of scope. For M1's
class, any predicate satisfied by the order type of every point set in
general position is sound; a smaller (more restrictive) predicate makes
M1's search easier. Whether the predicate exactly matches the class of
rank-3 oriented matroids does not matter for K28 and is not to be proved.

## Repository and responsibilities

Create `yuiseki/LeanGeometricGraphTheory` (public, Apache-2.0), on Lean and
Mathlib v4.35.0, with LeanComputationalGeometry as a Lake dependency pinned
to `4b1c929` (or a later commit recorded in the design note).

| Library | Owns | In this mission |
|---|---|---|
| LeanComputationalGeometry | planar predicates (`Point2D`, `orient`, `NoThreeCollinear`), `orderType`, the point-set `crossings`, (<= k)-edges (`leftCount`, `edgeLevel`, `ek`, `ekLe`), the identity `crossings x + Σ k (n - 2 - k) e_k = 3 C(n, 4)` (`crossings_add_sum_ek`), `ek_comp_equiv`, `ek_affine`, hulls, triangulations | used, not changed; its main branch is changed only with the requester's approval |
| LeanGeometricGraphTheory (new) | the bridge to the Leaps in Bounds statements, abstract order types as defined below, the reduction from point sets to them, (<= k)-edge lower bounds, the K28 theorems and the interfaces for M1 to M3 | created |
| leaps-in-bounds | the trusted statements `GeneralPosition`, `crossings`, `LowerBound`, `UpperBound` in `formal/LeapsInBounds/Statements/RectilinearCrossing.lean` at `962d70e` | not a dependency: it is on Lean v4.36.0 and cannot share a build with LeanComputationalGeometry on v4.35.0. The statements are copied verbatim with their provenance (file, commit) into the new library, and the copy is checked against the original by `Iff.rfl` in a project on the original's toolchain, as done for LeanCirclePacking |

A thin `SimpleGraph` layer (straight-line drawings of a `SimpleGraph` on
placed vertices) is optional and off the critical path: the Leaps in Bounds
statements quantify over placements of `Fin n` and never mention a graph.

## Definitions to fix (design note, before any Lean)

1. Abstract order type on `Fin n`: a sign map `χ : Fin n → Fin n → Fin n →
   SignType` that is
   - alternating, and nonzero exactly on triples of distinct indices
     (uniform);
   - satisfies the three-term Grassmann-Plücker relations; and
   - is acyclic: for every four distinct indices a, b, c, d, the four signs
     χ(b, c, d), -χ(a, c, d), χ(a, b, d), -χ(a, b, c) are not all equal
     (no positive circuit; in rank 3 uniform, every circuit has exactly
     four elements, so this local condition is the whole axiom).
   Acyclicity is required: without it, reorienting the interior point of a
   four-point configuration gives a sign map satisfying the other axioms
   with e_0 = 0 < 3, so no lower bound on E_{<=k} holds for the larger
   class.
2. Isomorphism of abstract order types: relabelling by a permutation of
   `Fin n`, and global negation χ ↦ -χ (a reflection). Single-element
   reorientation is not an isomorphism here: it can destroy acyclicity and
   change (<= k)-edge counts.
3. (<= k)-edges of an abstract order type: `leftCount`, `edgeLevel`,
   `e_k`, `E_{<=k}` defined from the signs of χ only, mirroring
   LeanComputationalGeometry's definitions.

## Milestones and tasks

The milestones are reviewed and reported separately. Milestone A does not
wait for B or C.

### Milestone A: definitions, reduction, uniqueness, interfaces

1. Bridge to the Leaps in Bounds statements: for `p : Fin n → ℝ × ℝ`
   and the corresponding `Fin n → Point2D`, prove that `GeneralPosition`
   is equivalent to injectivity plus `NoThreeCollinear`, and that, under
   general position, the Leaps in Bounds `crossings` (an `ncard` of
   segment intersections) equals LeanComputationalGeometry's `crossings`.
2. Reduction (point sets to abstract order types): for `x` with
   `NoThreeCollinear x`, `orderType x` is an abstract order type in the sense
   above, including acyclicity (from the affine dependence of four points,
   whose coefficients sum to zero), and its `e_k` and `E_{<=k}` equal
   LeanComputationalGeometry's `ek x k` and `ekLe x k`.
3. Invariance: `e_k` and `E_{<=k}` of an abstract order type are invariant
   under relabelling and global negation, and agree with
   `ek_comp_equiv` and `ek_affine` (with a reflection) on point sets. Any
   symmetry breaking in M1 must be justified by these lemmas only.
4. Uniqueness: an arithmetic lemma on vectors of natural numbers, then
   its instance for point sets. For n = 28, if `crossings x = 7233` (with
   `crossings_add_sum_ek`) and `ekLe x k >= L_k` for k = 0, ..., 12, then
   `(ekLe x 0, ..., ekLe x 12) = b`. The L_k are hypotheses, with their
   values taken from arXiv:1102.5065 and recorded with page and equation
   numbers. The proof re-derives in Lean that every coefficient of the
   identity (written in terms of E_{<=k}) is positive and that the bounds
   reach exactly 7233.
5. Interfaces, as Lean definitions and theorem statements, with no `axiom`
   and no `sorry` in the main build:
   - M1: the decidable predicate `IsVectorB χ` on abstract order types on
     `Fin 28`, and the proved theorem that `(¬ ∃ χ, AbstractOrderType χ ∧
     IsVectorB χ) → (∀ L_k hypotheses proved for point sets) → LowerBound
     28 7234`. M1's encoding must be shown (by M1) to accept every
     abstract order type in this sense, or a superset of the order types of
     point sets with a proved reduction; this is M1's responsibility, not
     M0's;
   - M2: the statement a 7233 point set must satisfy, in the form checked
     by milestone B;
   - M3: the form in which a new inequality on E_{<=k} for point sets
     enters the uniqueness lemma.

### Milestone B: the upper bound

6. Put the 28 integer points of the Leaps in Bounds witness
   (`certificates/rectilinear-crossing/rectilinear-crossing-28-upper-7234.yml`
   at `962d70e`, Aichholzer's `best028.asc`) into Lean, prove general
   position and 7234 crossings by kernel computation (`decide` or a
   verified evaluator, not `native_decide`), and conclude `UpperBound 28
   7234`. Recount independently outside Lean; record the source URL and a
   checksum.

### Milestone C: the lower bounds for point sets

7. Prove L_0, ..., L_12 for 28-point sets in general position:
   - C1: E_{<=k} >= 3 C(k+2, 2), for the k where it is the bound used;
   - C2: the stronger bounds of arXiv:1102.5065 that give L_9 to L_12 at
     n = 28.
   The proofs may go through any intermediate object (for example the
   circular sequence of the point set), but only the direction from the
   point set to that object is to be proved.
8. Combine with item 4 and the identity: `LowerBound 28 7233`.

## Mathematical success condition

Lean theorems in the new library, with only `propext`, `Quot.sound` and
`Classical.choice`, no `sorry`, no `native_decide`:

- Milestone A: items 1 to 5;
- Milestone B: `UpperBound 28 7234`;
- Milestone C: `LowerBound 28 7233`.

A is the minimum deliverable; A with B, or A with C, is partial completion
and must be reported as such.

## Verification

- `lake build` from a clean checkout and `#print axioms` for each headline
  theorem, recorded in the repository.
- The verbatim copy of the Leaps in Bounds statements checked by `Iff.rfl`
  against the original on its own toolchain.
- The Audit Agent reviews the statements of the definitions in items 1 to 3
  and of each headline theorem for faithfulness before any claim is made.
- Milestone B: the independent recount outside Lean.
- Milestone C: each bound with its source location in the paper.

## Stop conditions

- Stage 0 (at most 10 CPU-hours of builds and kernel computation):
  milestone A, and a timing of the item 6 computation on a smaller set (for
  example the optimal 12- or 13-point set). Report the measured cost and an
  extrapolation to n = 28 before running item 6 in full; larger runs only
  with the requester's approval.
- If the kernel computation for item 6 is out of reach, stop and report; do
  not switch to `native_decide` or an unverified oracle without the
  requester's approval.
- If C2 needs machinery beyond this mission, stop after C1 and report the
  precise missing lemmas; A and B remain deliverables.
- If the uniqueness arithmetic of item 4 does not reproduce with the bounds
  as found in the paper, stop and report before milestones B and C; M1 and
  M3 depend on it.

## Reporting

Per milestone: commit SHAs of the new repository, the design note, axiom
audit output, build times, the lists of proved and of stated-only
theorems, and a status line for ../status.md.

## Constraints

- Separate facts from inferences.
- `systemd-run --user --scope -q -p MemoryMax=8G -p MemorySwapMax=0 -p CPUQuota=400% -- <cmd>` for builds and computations.
- No submissions to external services (Leaps in Bounds, Palomar, journals)
  without the requester's approval.
- Only the Proof Agent implements this mission, after the Audit Agent
  approves it (see [AGENTS.md](../../../AGENTS.md)).
