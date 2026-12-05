# Statement

For a finite set P of points in the plane in general position (no three on a
line), cr(P) is the number of unordered pairs of segments {ab, cd}, with
a, b, c, d distinct points of P, whose relative interiors intersect.
Equivalently, cr(P) is the number of 4-subsets of P in convex position.
cr̄(K_n) = min { cr(P) : |P| = n, P in general position }.

Problem: is cr̄(K_28) equal to 7233 or to 7234?

## Lean

Leaps in Bounds (daniel-munro/leaps-in-bounds at 24de565069f4b826fc3807fa44330567146a90ed),
`formal/LeapsInBounds/Statements/RectilinearCrossing.lean`, gives the
statement predicates for lower and upper bounds (LowerBound / UpperBound for
`rectilinear-crossing-n`). Their faithfulness to the definition above was not
re-audited here; a mission that writes a final theorem must check that the
predicate counts crossing pairs with general position, as LiB's notes say it
does (they mention that three or more diagonals may be concurrent, which is
allowed and counted pairwise).
