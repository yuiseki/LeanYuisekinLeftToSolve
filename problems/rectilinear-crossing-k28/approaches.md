# Approaches

## A. Constructive search for 7233 (mission M2)

Local search from new starting structures rather than from the 2007 set:
3-fold symmetric sets with a fixed point or an extra orbit (n = 28 = 3*9 + 1),
sets derived from the optimal 27- and 30-point sets (adding a point, removing
two), and "nested triangle" layered structures. Exact integer orientation
tests. Risk: decades of search by several groups found nothing below 7234;
a negative result does not resolve the problem.

## B. Pseudolinear decision (mission M1)

Work with allowable sequences (or abstract order types), where crossing counts
and (<= k)-edge vectors are combinatorial. The known lower bound 7233 holds in
this larger class. Decide whether a pseudolinear drawing with 7233 crossings
exists, using the k-edge constraints to prune (E_{<=k} must be at its lower
bound for most k to reach 7233). If none exists, cr̄(K_28) = 7234 follows,
since rectilinear drawings are pseudolinear. If one exists, test
realizability; a stretchable one gives 7233, but a non-stretchable one
decides nothing unless all 7233 drawings are enumerated. An UNSAT answer
needs both a checked proof and evidence that the encoding is complete.
Risk: the search space is huge; the pruning must be strong.

## C. Sharper linear program (mission M3)

The crossing number is a linear function of the (<= k)-edge vector. Write the
known valid inequalities on (<= k)-edge vectors at n = 28 as a linear or
integer program, verify that its optimum is 7233, then look for additional
valid inequalities (from 3-decomposability, from the structure of halving
lines, or derived from small configurations by exhaustive enumeration) that
raise the optimum to 7234. Integer optimality needs an exact integer
certificate; LP duals bound only the relaxation. Risk: if approach B finds a pseudolinear 7233
drawing, any inequality valid for pseudolinear drawings is useless.
