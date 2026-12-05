# Mission leaps-map-folding-blocks-M1: block decomposition upper bounds for 38 maps

Problem: [leaps-map-folding-blocks](../README.md)
Written: 2026-12-06 by the main agent
Status: READY. Approved in [../reviews/M1-block-decomposition.md](../reviews/M1-block-decomposition.md)

## Goal

Prove in Lean, in the Leaps in Bounds `formal/` project, `UpperBound m n N`
for each of the 38 open maps listed in the brief, with N the exact integer
in the pre-verification table, by a general block-decomposition theorem.

## Repository

A fork of `daniel-munro/leaps-in-bounds`, new files only under
`formal/LeapsInBounds/Proofs/` (Lean v4.36.0, the project's toolchain),
next to `MapFoldingFactorial.lean`. Statements are not to be changed.
Total size of new proof files under 500 kB.

## Background to read first

- `formal/LeapsInBounds/Statements/Folding.lean` (trusted statement).
- `formal/LeapsInBounds/Proofs/MapFoldingFactorial.lean`,
  `StampFoldingSmall.lean`, `StampFoldingCount.lean`,
  `StampFoldingEight.lean`, `StampFoldingNine.lean`, `MapFoldingParallel/`
  and `MapFoldingEnumeration.lean`/`MapFoldingPacked.lean` (the existing
  verified upper bounds for 2 × 2 to 2 × 8, 3 × 3, 3 × 4, 3 × 5, 4 × 4 and
  strips up to 9, and the transposition equivalence).
- `notes/map-folding.md` of the site.
- [../../../surveys/2026-12-06-leaps-preverification.md](../../../surveys/2026-12-06-leaps-preverification.md),
  section R2, and `surveys/data/2026-12-06-preverification/blocks.py`,
  `brute.py`, `map_folding_bounds.tsv`.

## Tasks

1. Restriction lemma. For `ℓ` with `IsFolding ℓ` on the m × n map and a
   sub-rectangle with offset (r0, c0) and size r × s inside it, the map
   sending each cell of the block to its rank among the block's levels is
   an equivalence `Fin r × Fin s ≃ Fin (r * s)` satisfying `IsFolding`.
   (Parities shift by r0 or c0 for both creases of a pair; `Cross` depends
   only on relative order.)
2. Counting lemma. For a list of disjoint sub-rectangles covering the map,
   the map `ℓ ↦ (set of levels of each block, restriction to each block)`
   is injective. Hence
   `count m n * ∏ (|B|)! ≤ (m * n)! * ∏ count(B)`. Stating it for guillotine
   partitions (recursive horizontal and vertical cuts) is enough.
3. Transposition: use the existing equivalence count r s = count s r where
   a block is used in the other orientation.
4. Instances. For each of the 38 constants, the partition and the integer N
   of the table, with each block's count bounded by an existing verified
   theorem. Check the integer arithmetic by `decide`/`norm_num`, as
   `MapFoldingFactorial` does.
5. Literature check before any submission: read Lunnon 1971 (Computer J.
   14, 75–80) for an upper bound on map foldings; report what it states.

## Mathematical success condition

Lean theorems `UpperBound m n N` for the 38 pairs with the N of the table
(or smaller), axioms only `propext`, `Quot.sound`, `Classical.choice`, no
`sorry`, no `native_decide`.

## Verification

- `lake build` of the `formal/` project and `#print axioms` for each of the
  38 theorems.
- The site's checker `scripts/check_certificates.py` (with
  `scripts/check_lean.lean`) on draft certificate files, run locally; no
  pull request.
- The Audit Agent reviews the restriction and counting lemma statements
  against `Statements/Folding.lean` before any claim.

## Stop conditions

- Stage 0: tasks 1 and 2 and one instance (3 × 16). Stop and report if the
  restriction lemma fails for any block placement, or if the counting
  argument needs more than the guillotine form.
- Stop if Lunnon 1971 or another source states a bound at least as strong
  for these maps: then the result is a formalization of a known bound
  (class C), and the requester decides.
- Builds stay within 2 CPU-hours unless the requester approves more.

## Reporting

Commit SHAs of the fork, the axiom output, build times, the list of proved
constants with their N, the Lunnon 1971 finding, and a status line for
../status.md.

## Constraints

- Separate facts from inferences in all reports.
- `systemd-run --user --scope -q -p MemoryMax=8G -p MemorySwapMax=0 -p CPUQuota=400% -- <cmd>` for builds.
- No pull request to Leaps in Bounds and no other external submission
  without the requester's approval. Submit the strongest version at once,
  not a sequence of small improvements.
- Only the Proof Agent implements this mission, after the Audit Agent
  approves it (see [AGENTS.md](../../../AGENTS.md)).
