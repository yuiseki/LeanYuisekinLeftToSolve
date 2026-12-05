# Erdős Problem 106 at n = 10: is f(10) = 3? (erdos-106-f10)

Ledger state: READY
Mathematical status: open (erdosproblems.com/106, retrieved 2026-12-05)

## Statement

Let f(n) be the largest possible sum of the side lengths of n squares, in any
orientation, placed inside the closed unit square with pairwise disjoint
interiors. Is f(10) = 3? See [statement.md](statement.md).

## Sources

erdosproblems.com/106 (retrieved 2026-12-05); Erdős [Er94b]; Halász [Ha84];
Erdős and Soifer [ErSo95]; Campbell and Staton [CaSt05]; Praton [Pr08]
(arXiv:math/0504341); Baek, Koizumi, Ueoro [BKU24] (arXiv:2411.07274);
Raj Singh (arXiv:2601.22163); the f(17) > 4 construction (Claude Opus 5,
prompted by Silverstein; repository Sprite143/erdos-106-counterexample);
AlphaEvolve report arXiv:2511.02864, Section 35. Details:
[literature.md](literature.md).

## Why we believe it is open

erdosproblems.com/106, retrieved 2026-12-05, states that f(5) = 2 is known
(Newman) and that it is not known whether f(10) = 3 (fact). The f(17)
counterexample's README says that k = 3 is untouched and that an extensive
search at n = 10 found nothing (fact, per that source). No claimed resolution
was found in a web search on 2026-12-05 (fact; not proof of absence).

## What counts as a complete resolution

Either 10 squares in the unit square, interiors disjoint, with side sum > 3
(exact coordinates; then f(10) > 3), or a proof that every such packing has
side sum <= 3 (then f(10) = 3, since f(10) >= 3 by the classical construction
f(k^2 + 1) >= k).

## Known results

- f(k^2) = k (Cauchy-Schwarz and the grid); f(2) = 1 (Erdős); f(5) = 2
  (Newman, personal communication to Erdős; no published proof known to us).
- Axis-parallel variant: g(k^2 + 2c + 1) = k + c/k for all k, c (BKU24), so
  g(10) = 3 (fact, per erdosproblems.com). Its Lean formalization (Aristotle)
  covers only axis-parallel squares (per the f(17) repository's README).
- f(17) > 4 (2026): sixteen axis-parallel squares and one tilted square;
  together with Raj Singh's monotonicity of k(f(k^2+1) - k), the conjecture
  f(k^2 + 1) = k fails for every k >= 4 (per erdosproblems.com and the
  repository). k = 3 is the only remaining case of the original question.
- Upper bound: Cauchy-Schwarz gives f(10) <= sqrt(10) ≈ 3.162. Inference: we
  found no better published upper bound for n = 10; a mission must check.

## Known strategies and their limits

- Search: for fixed angles the problem is a linear program (per the f(17)
  repository), so searches scan angles. Searches at n = 10 (that repository;
  AlphaEvolve with free angles) found nothing above 3. Inference from that
  README: the 3 x 3 grid tiles exactly, leaving no slack for a tilted square,
  unlike 4 x 4 + 1, where the counterexample exploits a hole.
- Proof: Newman's f(5) = 2 argument (unpublished) and BKU24's axis-parallel
  method. The obstacle is tilted squares.

## Existing assets

Little in our libraries. LeanComputationalGeometry has exact rational
polygon predicates and convex-hull tools; no square-packing development.
BKU24's Lean formalization (axis-parallel) exists externally.

## Missing foundations

A formal treatment of packings of rotated squares (separating-axis
disjointness, containment), and a lemma library for "a tilted square in a
container wastes area" type estimates.

## Approaches

See [approaches.md](approaches.md): A, a targeted search for f(10) > 3 that
avoids the failure modes of earlier searches; B, a proof of f(10) = 3 by
reduction to the axis-parallel case plus a loss estimate for tilted squares;
C, recover and generalize Newman's f(5) = 2 argument.

## Division of work

- [M1](missions/M1-search-f10.md): approach A.
- [M2](missions/M2-proof-f10.md): approaches B and C (literature first).
Independent.

## First hypotheses to test

1. H1: any packing of 10 squares with sum > 3 - ε for small ε is close to
   the 3 x 3 grid plus one square of side near 0 (stability). If true, a
   local analysis around the grid suffices for the proof.
2. H2: replacing a tilted square by the largest axis-parallel square in its
   hole loses at most a computable amount, and the axis-parallel bound has
   enough slack at n = 10 to absorb it.

## Continue / stop conditions

- Stop M1 after its budget if nothing above 3 appears, recording the
  structures searched (this strengthens H1 heuristically, nothing more).
- If M2 finds Newman's argument and it does not extend, record why and park
  the proof line.

## Facts vs inferences

Inferences: absence of a better upper bound than sqrt(10); the explanation of
why searches fail at n = 10; H1 and H2.
