# Rectilinear crossing number of K28 (rectilinear-crossing-k28)

Ledger state: READY
Mathematical status: open (as of 2026-12-05; see [status.md](status.md))

## Statement

Let cr̄(K_n) be the least number of crossing pairs of edges over all
straight-line drawings of the complete graph K_n whose n vertices are in
general position (no three collinear). Decide whether cr̄(K_28) = 7233 or
cr̄(K_28) = 7234. Details and the Lean statement: [statement.md](statement.md).

## Sources

See [literature.md](literature.md). Key: Ábrego, Cetina, Fernández-Merchant,
Leaños, Salazar, Discrete Comput. Geom. 48 (2012) 192-215, arXiv:1102.5065;
Aichholzer's Rectilinear Crossing Number project page (TU Graz; archived);
Leaps in Bounds `literature/bounds/rectilinear-crossing.csv` and
`notes/rectilinear-crossing.md` at 24de565.

## Why we believe it is open

- Leaps in Bounds at 24de565 (2026-12-04) records 7233 <= cr̄(K_28) <= 7234
  and no better certificate, after recounting the 2026 point sets of
  Chappell (rcn-records, 2026-08-04), which improve n = 32 and above but not
  28 (fact, source: LiB notes).
- TheoremDB P2800 lists it as open, status checked 2026-07-31 (fact, web,
  retrieved 2026-12-05).
- MathWorld and OEIS A014540 give 7233 or 7234 (fact, per TheoremDB's
  citations; OEIS not re-read here).
- A web search on 2026-12-05 found no claimed resolution (fact; a search is
  not proof of absence).

## What counts as a complete resolution

Either a point set of 28 points in general position with exactly 7233
crossings (then cr̄(K_28) = 7233, since 7233 is a proved lower bound), or a
proof that every such point set has at least 7234 crossings. For the Lean
goal: the first case needs an exact-coordinate certificate (checkable by
computation) plus a formal proof of the lower bound 7233; the second needs a
formal proof of the lower bound 7234. In both cases the matching side is
already a certificate (upper 7234: Aichholzer's `best028.asc`, certified in
LiB).

## Known results

- Exact values for n <= 27 (Ábrego et al. 2012, Table 1) and n = 30 (Cetina,
  Hernández-Vélez, Leaños, Villalobos, Discrete Math. 311 (2011) 1646-1657).
  n = 28 and 29 are the first open cases (29: 8421 <= cr̄ <= 8423).
- The lower bound 7233 appeared on Aichholzer's page in 2009 and in Section 6
  of Ábrego et al. 2012, as a lower bound on the pseudolinear crossing
  number, which is at most the rectilinear one (fact, LiB sources.yml).
- The upper bound 7234 dates from Aichholzer's page, 2007-04 (fact).

## Known strategies and their limits

- Lower bounds: identities expressing the crossing number through the numbers
  E_{<=k} of (<= k)-edges, combined with lower bounds on E_{<=k}
  (Lovász-Vesztergombi-Wagner-Welzl; Ábrego and Fernández-Merchant; Aichholzer
  et al.; Ábrego et al. 2012; "3-decomposability" in Cetina et al.). These
  arguments hold for pseudolinear drawings (allowable sequences).
  Inference: if some pseudolinear drawing of K_28 has 7233 crossings, no
  argument of this kind can prove 7234; realizability would have to enter.
- Upper bounds: local search over point sets (Aichholzer et al.;
  Fabila-Monroy and López 2014; Chappell 2026 with an AI model; LiB's own
  annealing reached 7237 and its local search did not improve 28). No one has
  beaten 7234 since 2007 (fact for the recorded sources).

## Existing assets

- LeanComputationalGeometry: `rectilinearCrossing_seven` (cr̄(K_7) = 9) and
  the k-edge identity `crossings_add_sum_ek` (see
  [docs/research-assets.md](../../docs/research-assets.md)); exact rational
  orientation predicates and convex-hull machinery.
- Leaps in Bounds: Lean statement `formal/LeapsInBounds/Statements/RectilinearCrossing.lean`
  and the certified 28-point set for 7234.
- OpenAI's Lean proof of Hill's bound for drawings with curves (openai/math at
  adc7f12, per LiB notes) gives only Z(28), far below 7233.

## Missing foundations

- A formal (Lean) proof of the (<= k)-edge lower bounds of Ábrego et al. 2012
  for general n, or at least for n = 28; nothing of this exists in our
  libraries.
- A data structure and checker for allowable sequences / abstract order types.

## Approaches

See [approaches.md](approaches.md). In short: A, search for a 7233-crossing
point set from new starting structures; B, decide whether a pseudolinear
(allowable-sequence) drawing with 7233 crossings exists, and if so try to
realize it; C, sharpen the k-edge linear program at n = 28 with additional
valid inequalities to reach 7234.

## Division of work

- [M1](missions/M1-pseudolinear-7233.md): approach B (decisive for the
  direction of the answer).
- [M2](missions/M2-point-set-search.md): approach A.
- [M3](missions/M3-kedge-lower-bound.md): approach C.
M1 and M2 are independent; M3 benefits from M1's findings but can start.

## First hypotheses to test

1. H1: no allowable sequence on 28 elements realizes 7233 crossings with
   the (<= k)-edge vector forced by the known bounds (M1).
2. H2: the optimal 28-point sets are obtained from optimal 27- or 30-point
   structures (3-decomposable, nested triangles) by a small number of
   moves, and the search space near them contains no 7233 set (M2).

## Continue / stop conditions

- Stop the search (M2) after its compute budget with no improvement; record
  the explored neighbourhoods.
- If M1 finds a pseudolinear 7233 drawing, M3's route through inequalities
  valid for all pseudolinear drawings is dead. One stretchable 7233 drawing
  settles cr̄ = 7233; one non-stretchable drawing settles nothing, since
  another may be stretchable (corrected 2026-12-05 after the audit in
  [PR #1](https://github.com/yuiseki/LeanYuisekinLeftToSolve/pull/1)). The
  7234 side would then need all 7233 pseudolinear drawings enumerated and
  shown non-stretchable, or a realizability argument; park until a mission
  can address it.
- If M1 shows that no pseudolinear 7233 drawing exists, the problem is
  resolved (cr̄ = 7234) modulo writing the proof; this becomes the main line.

## Facts vs inferences

Inferences in this brief: the dead-end consequence for k-edge arguments if a
pseudolinear 7233 drawing exists; the relevance of 3-decomposable structures
(H2); the feasibility judgments in approaches.md.
