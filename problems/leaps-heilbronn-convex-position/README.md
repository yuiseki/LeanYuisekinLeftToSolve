# Heilbronn upper bounds from a convex-position bound (leaps-heilbronn-convex-position)

Ledger state: BRIEFED
Kind: bound-improvement campaign for Leaps in Bounds, not an open problem to
resolve. It is in the ledger because the requester set more New bounds as a
temporary priority on 2026-12-06.

## Target

Leaps in Bounds families "Heilbronn triangle problem in a square"
(`heilbronn-square-n`) and "Heilbronn triangle problem in a triangle"
(`heilbronn-triangle-n`). Current upper bounds are our
`Proofs/HeilbronnHull.lean` certificates of 2026-11-30 (and Kung 1970 for
square n = 9), from max over h of min(1/(2n − h − 2), 8/h²) (square) or
9/h² (triangle). Upstream 50fe7c0, 2026-12-05.

## Candidates (re-evaluated 2026-12-06 after the audit)

| Group | Constants | Count | External status | Counted as |
|---|---|---:|---|---|
| Square n = 9 | heilbronn-square-9 | 0 | solved: Palomar PALOMAR-2026-11-20-000006 proves H(9) = (9√65 − 55)/320 in Lean ([PROBLEMS.md](../../PROBLEMS.md), excluded) | excluded |
| Square n = 10 | heilbronn-square-10 | 1 | claimed optimal in 2026: arXiv:2603.11107 v2 (MINLP certification) and aixiv 2611.00609 (computer-assisted proof, 2026-11-13); neither is a literature upper bound on the site as of 50fe7c0 ([PROBLEMS.md](../../PROBLEMS.md), parked) | conditional: counts only while no such literature row exists; if one dated before the certificate is added, both the new certificate and our 2026-11-30 certificate for n = 10 stop counting |
| Square n = 11..36 | heilbronn-square-11 to -36 | 26 | n = 11..35 are derived in the note of our own PR #174 (no literature rows); n = 36 is in no source | firm, subject to the pre-submission checks of M1 |
| Triangle n = 9..36 | heilbronn-triangle-9 to -36 | 28 | no claim known to the ledger (triangle n = 8 is parked as claimed) | firm, subject to the pre-submission checks of M1 |

Total: 54 firm and 1 conditional New-bound candidates. The first survey's
56 included square n = 9.

The audit review counted 29 (triangle 28 plus square 36), on the view that
a merge of PR #174 would remove square n = 9..35. That view assumed literature
rows. PR #174 is now note-only, and notes are not data on the site; see M1,
"Relation to upstream PR #174".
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
The triangle case uses an asymmetric gauge and needs counterclockwise
orientation (see M1). Exact rational values are in
[../../surveys/data/2026-12-06-preverification/heilbronn_bounds.tsv](../../surveys/data/2026-12-06-preverification/heilbronn_bounds.tsv).
The square n = 9 row there is not a candidate.

## Evidence so far

[../../surveys/2026-12-06-leaps-preverification.md](../../surveys/2026-12-06-leaps-preverification.md),
section R1. Trela's proof was read and checked. The values are improvements
of 9 to 25 percent and reproduce the current values when the third term is
dropped.
