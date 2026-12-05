# Approaches

## A. Irreducible contact graphs (M1 then M2)

Reproduce the N = 15 and 16 pipelines (graph generation with the local
properties of irreducible contact graphs; rigorous elimination of every
non-optimal graph), audit them, then run at N = 17. Formalization later:
the local lemmas (degree bounds, face constraints) in Lean using the spherical
geometry in LeanGeodesy and LeanSphericalCovering, and the elimination as
certificates checked by a verified interval evaluator.

## B. Sharper SDP (not a mission yet)

Add to the three-point SDP constraints that encode contact structure (e.g.
the number of near-contacts per point). Inference: SDP bounds have not been
sharp for Tammes at any N where the contact graph is irregular, so B is
unlikely to close the gap alone; keep as a fallback for pruning.
