# Map folding upper bounds by block decomposition (leaps-map-folding-blocks)

Ledger state: BRIEFED
Kind: bound-improvement campaign for Leaps in Bounds, not an open problem to
resolve. It is in the ledger because the requester set more New bounds as a
temporary priority on 2026-12-06.

## Target

Leaps in Bounds family "Map folding", constants `map-folding-m-n` for the 38
open maps 3 × 16 to 3 × 18, 4 × 13 to 4 × 18, 5 × 11 to 5 × 18, 6 × 9 to
6 × 18 and 7 × 8 to 7 × 18. Their current upper bound is (mn)!
(`Proofs/MapFoldingFactorial.lean`; upstream 50fe7c0, 2026-12-05). The lower
bounds come from product witnesses and are not affected.

## Statement used

`formal/LeapsInBounds/Statements/Folding.lean` (trusted): `IsFolding`,
`count m n`, `UpperBound m n N`. A folding is an equivalence from cells to
levels, with no normalization.

## Claim to be proved

For any partition of the m × n cells into sub-rectangles B,
count(m, n) ≤ (mn)! / ∏_B |B|! · ∏_B U(B), where U(B) is a proved upper
bound on count of B (or of its transpose). The partitions and the exact
integer bounds for all 38 constants are in
[../../surveys/data/2026-12-06-preverification/map_folding_bounds.tsv](../../surveys/data/2026-12-06-preverification/map_folding_bounds.tsv).

## Evidence so far

[../../surveys/2026-12-06-leaps-preverification.md](../../surveys/2026-12-06-leaps-preverification.md),
section R2. The restriction lemma was checked by brute force against an
exact mirror of `IsFolding` on all sub-rectangles of maps up to 3 × 3. No
published upper bound below (mn)! was found; Lunnon 1971 (Computer J. 14)
was not read (paywalled).
