# Approaches

## A. Targeted search for f(10) > 3 (M1)

Earlier searches scanned angles with penalties or LP-in-angles. Untried
structures to target: configurations not near the 3 x 3 grid, e.g. 2 x 2 large
squares plus small ones (as in Halász-type constructions), or mixtures with
two or more tilted squares. Use exact LP for fixed angles and combinatorial
types (which squares touch which), enumerating contact patterns rather than
sampling. Risk: f(10) = 3 may be true; then the search only gives evidence.

## B. Reduction to the axis-parallel case (M2)

Show that a packing with a tilted square can be transformed into an
axis-parallel packing of 10 squares (or fewer) without decreasing the side
sum by more than the slack that the axis-parallel bound leaves, or show
directly that tilted squares force waste near the boundary. Risk: at n = 17
exactly this transformation loses (the counterexample), so the argument must
use features specific to n = 10.

## C. Newman's argument (M2)

Find Newman's proof of f(5) = 2 (via Erdős's papers, Soifer's books, or later
citations), and test whether its structure extends to f(10) = 3.
