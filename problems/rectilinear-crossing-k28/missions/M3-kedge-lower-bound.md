# Mission rectilinear-crossing-k28-M3: sharpen the (<= k)-edge program at n = 28

Problem: [rectilinear-crossing-k28](../README.md)
Written: 2026-12-05 by the main agent

## Goal

Try to prove cr̄(K_28) >= 7234 by finding valid inequalities on (<= k)-edge
vectors of 28-point sets that, added to the known ones, raise the minimum of
the crossing identity from 7233 to 7234.

## Repository

The same new repository as M1 (directory `kedge/`).

## Background to read first

- Ábrego et al., arXiv:1102.5065; Cetina et al., arXiv:1009.4736 (the
  3-decomposability argument that closed n = 30); Aichholzer, García, Orden,
  Ramos on (<= k)-edges lower bounds.
- M1's step 1 output if available.

## Tasks

1. Encode the crossing identity and all known valid inequalities for n = 28
   as an integer linear program; reproduce the optimum 7233 and list all
   optimal (<= k)-edge vectors.
2. For each optimal vector, find what structure a point set (or allowable
   sequence) would need: e.g. hull size, number of halving lines, layers.
3. Look for an inequality violated by every optimal vector, provable for
   n = 28: from small-configuration enumeration (all order types up to 11
   points are known; derive local inequalities), from the argument that
   closed n = 30, or from parity/integrality of halving lines.
4. Write any new inequality as a theorem with a proof a referee can check.

## Mathematical success condition

A proof that every 28-point set in general position has at least 7234
crossings, written so that it can be formalized.

## Verification

Exact rational/integer LP certificates (dual solutions) for every LP claim; an
independent re-derivation of each new inequality.

## Stop conditions

If M1 finds a pseudolinear 7233 drawing, stop: inequalities valid for
pseudolinear drawings cannot succeed. Otherwise stop after the known
inequality families are exhausted, and report the optimal vectors.

## Reporting

Commit SHAs, LP models and certificates, the list of optimal vectors, and a
status line for ../status.md.

## Constraints

As in M1.
