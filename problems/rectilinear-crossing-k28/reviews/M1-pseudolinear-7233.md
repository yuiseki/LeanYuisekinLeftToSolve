# Review of rectilinear-crossing-k28-M1

Mission: missions/M1-pseudolinear-7233.md
Mission hash: 7408f6d42fed3af04fa4d1f2aad48c0fa4c7c43f502011c24bd5954d8cb558cb
Reviewer: independent reviewer agent (Claude Opus 5.5, claude-opus-5-5), Claude Code subagent session of 2026-12-05; not the mission's author
Date: 2026-12-05
Verdict: APPROVE

## Scope of the review

Read: the mission (repository commit 985e0c8), the problem's README.md,
statement.md, literature.md, approaches.md, status.md, AGENTS.md (section
"Mission review and READY") and templates/mission-review.md.

Sources read in the original:

- Ábrego, Cetina, Fernández-Merchant, Leaños, Salazar, arXiv:1102.5065v2,
  abstract page https://arxiv.org/abs/1102.5065 and the TeX source
  (https://arxiv.org/e-print/1102.5065), retrieved 2026-12-05. Read:
  Section 1 (Inequality (lower), Identity (crossingsvsksets)), Section 2
  (allowable sequences), Theorem 1 (Central Theorem), the n <= 27 section,
  Section 5 (Theorem "recursive", Corollary "explicit"), Section 6 (table of
  lower bounds on the pseudolinear crossing number for 28 <= n <= 99).
- Leaps in Bounds `notes/rectilinear-crossing.md` at
  24de565069f4b826fc3807fa44330567146a90ed
  (raw.githubusercontent.com, retrieved 2026-12-05).

Not read: the published DCG version (only arXiv v2); Aichholzer's archived
page; OEIS A014540; TheoremDB P2800; Goodman-Pollack and the
Aichholzer-Krasser papers; Balogh et al. on the hull of optimal pseudolinear
drawings.

## Findings

1. Openness: sound. The LiB notes at 24de565 (dated up to 2026-12-04) record
   no set below 7234 at n = 28 and no lower bound above 7233; a web search on
   2026-12-05 ("rectilinear crossing number K_28 7233 7234") returned nothing
   newer. A search is not proof of absence; I have no evidence of a
   resolution.

2. Source faithfulness: sound, verified for the load-bearing fact. The table
   at the end of Section 6 of arXiv:1102.5065v2 states
   `\widetilde{cr}(28) >= 7233` for the pseudolinear crossing number, and
   Section 2 states cr̃(n) <= cr̄(n) because point sets are the stretchable
   allowable sequences. Section 2 also says Identity (crossingsvsksets) was
   originally proved for allowable sequences and that Inequality (lower) holds
   for allowable sequences [ABFLS2]; Theorem "recursive" is proved for
   allowable sequences in its proof. I recomputed the bound with a short
   script (integer arithmetic, seconds): with Inequality (lower) for
   k <= 11 and u_12 = 314 from Theorem "recursive" (m = 12), the vector of
   lower bounds is

   (E_{<=0}, ..., E_{<=12}) >= (3, 9, 18, 30, 45, 63, 84, 108, 135, 167, 205, 249, 314)

   and Identity (crossingsvsksets), sum_{k=0}^{12} (25 - 2k) E_{<=k} - 2457,
   gives exactly 7233. The same script reproduces the paper's 3699 (n = 24)
   and the known 6180 (n = 27). The upper bound 7234 is from the LiB notes
   (Aichholzer's best028.asc recounted by LiB); I did not recount it.
   The README's "lower bound appeared on Aichholzer's page in 2009" was not
   checked; it is not load-bearing.

3. Logical reduction: sound. The "no" branch: if no allowable sequence on 28
   elements has exactly 7233 crossings, then (since cr̃(28) >= 7233) every
   allowable sequence has >= 7234, so every point set does, and with the
   7234 set cr̄(K_28) = 7234. The reduction is robust even in a worse case:
   a rectilinear drawing has >= 7233 crossings, so "no allowable sequence
   with exactly 7233" already excludes rectilinear 7233 drawings. The "yes"
   branch is correctly described as non-decisive unless a stretchable
   drawing is found; the mission does not overclaim.

   A useful consequence the author did not state (reviewer's derivation,
   elementary, please re-check): all coefficients 25 - 2k are positive and
   the lower bounds are integers summing to exactly 7233, so a 7233
   allowable sequence must attain every bound with equality. Task 2's
   answer is therefore exactly one vector, the one displayed above, as long
   as only these bounds are used. It forces a triangular hull
   (E_{<=0} = 3) and h = 378 - 314 = 64 halving lines. Putting it into
   Theorem 1 of the paper (with k replaced by k+1:
   E_{>=k+1} <= (n-2k-3) E_k - (s/2)(E_k - n + 1), s = s(k+1, π)) gives
   s(12, π) = 0 and s(13, π) = 0 for every halfperiod π (k = 11:
   129 <= 132 - 8.5 s; k = 12: 64 <= 65 - 19 s) and s(11, π) <= 3 (k = 10).
   These are strong pruning constraints for task 3. The stop condition
   "more than a few hundred vectors" cannot trigger.

4. Hypotheses: sound. No unproved hypothesis is used as a premise. The brief's
   H1 is the mission's question, not a premise. One caution, not a
   defect: task 1 says "every known valid lower bound on E_{<=k}". A bound
   proved only for point sets (not for allowable sequences) may be used for
   pruning without endangering the rectilinear conclusion (see point 3), but
   then the result is not a statement about cr̃. The report should record,
   for each bound used, the class it is proved for.

5. Completeness and exactness: sound as specified. The mission correctly says
   that a DRAT/LRAT certificate only shows the CNF is unsatisfiable and asks
   for encoding completeness (a written correspondence proof covering
   every symmetry-breaking and pruning constraint, small-n reproductions, and
   a second independent encoder). Non-blocking remarks:
   - Controls: "the numbers of allowable sequences are known" is the wrong
     object for most encoders. An encoder over signotopes / chirotopes
     (abstract order types) should be checked against counts of that object
     (for example numbers of simple pseudoline arrangements or of abstract
     order types for small n), and against cr̃(n) for small n (SAT at
     cr̄(n), UNSAT at cr̄(n) - 1, using the paper's statement that the
     values for n <= 27 hold for allowable sequences too). Counts of
     allowable sequences themselves (which carry the order of switches) are
     a different, larger number.
   - Task 4: a numerical realization is not a certificate. If found, it
     must be rounded to integer coordinates and checked exactly (general
     position and 7233 crossings by two counters, as in M2) before
     claiming cr̄ = 7233.
   - Exhaustive enumeration of all 7233 drawings "up to isomorphism" needs a
     precise isomorphism notion (relabelling, reflection) stated in advance.

6. Computability and budget: sound. Stage 0 is defined (tasks 1, 2, 5 and a
   timing run on one vector), capped at 10 CPU-hours, with larger runs
   gated on the measurement and the requester's approval. Tasks 1 and 2 are
   minutes. Realistic risk, correctly left to Stage 0: a CNF with
   C(28,3) = 3276 orientation variables, C(28,4) = 20475 convexity
   indicators and an exact cardinality constraint may be far beyond reach,
   and an UNSAT proof at that size may be enormous; the mission asks for a
   measured extrapolation before more is spent.

## Required changes (if REVISE or REJECT)

None. Non-blocking suggestions (the author may adopt them, which would
require a new review because the hash changes): state the unique candidate
vector and the s(k, π) consequences in task 2; require the class of each
bound to be recorded; replace "numbers of allowable sequences" by counts of
the object the encoder actually encodes; require exact integer coordinates
for any realization found in task 4.
