# Heilbronn upper bounds from a convex-position bound (leaps-heilbronn-convex-position)

Ledger state: BRIEFED
Kind: bound-improvement campaign for Leaps in Bounds, not an open problem to
resolve. It is in the ledger because the requester set more New bounds as a
temporary priority on 2026-12-06.

## Target

Leaps in Bounds families "Heilbronn triangle problem in a square"
(`heilbronn-square-n`, n = 9 to 36) and "Heilbronn triangle problem in a
triangle" (`heilbronn-triangle-n`, n = 9 to 36): 56 constants. Current upper
bounds are our `Proofs/HeilbronnHull.lean` certificates of 2026-11-30 (and
Kung 1970 for square n = 9), from the bound
max over h of min(1/(2n − h − 2), 8/h²) (square) or 9/h² (triangle).

## Statement used

`formal/LeapsInBounds/Statements/Heilbronn.lean` (trusted): `UpperBound K n
v` for `unitSquare` and `unitTriangle`. Triangle values are areas in the
coordinates of `unitTriangle`, i.e. half the fraction of its area, as in
`triangle_upper_9 : UpperBound unitTriangle 9 (1/8/2)`.

## Claim to be proved

With h hull vertices, all triangles of area at least b:

- square: b ≤ min(1/(2n − h − 2), 8/h², 32/h³);
- triangle: b/area ≤ min(1/(2n − h − 2), 9/h², 27/h³).

H(n) is at most the maximum over h = 3..n. The third term is Trela's bound
for points in convex position (arXiv:2611.33233, Theorems 1.1, 2.2, 3.1).
Exact rational values for all 56 constants are in
[../../surveys/data/2026-12-06-preverification/heilbronn_bounds.tsv](../../surveys/data/2026-12-06-preverification/heilbronn_bounds.tsv).

## Evidence so far

[../../surveys/2026-12-06-leaps-preverification.md](../../surveys/2026-12-06-leaps-preverification.md),
section R1. Trela's proof was read and checked. The values are improvements
of 9 to 25 percent and reproduce the current values when the third term is
dropped.
