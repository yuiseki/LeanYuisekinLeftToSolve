# Review of tammes-17-M1

Mission: missions/M1-audit-15-16.md
Mission hash: afc563baf5989fb6a2c3fbf9c64efdf97a3496203545102ed230fe89ce3c6bd4
Reviewer: independent reviewer agent (Claude Opus 5.5, claude-opus-5-5), Claude Code subagent session of 2026-12-05; not the mission's author
Date: 2026-12-05
Verdict: APPROVE

## Scope of the review

Read: the mission (repository commit 985e0c8), the problem's README.md,
statement.md, literature.md, approaches.md, status.md, AGENTS.md (section
"Mission review and READY") and templates/mission-review.md.

Sources read, retrieved 2026-12-05:

- Zenodo record of mt0-svg, "The Tammes problem for fifteen points",
  https://doi.org/10.5281/zenodo.23450670 (resolves to record 23450670,
  version v1.4.0, 2026-10-18): description only, not the PDF.
- Zenodo record of K. Kępiński, "The Tammes problem for sixteen points: a
  computer-assisted proof candidate", https://doi.org/10.5281/zenodo.23312436
  (resolves to record 23312437, version 1.0, 2026-10-12): description only.
- H. Cohn, table of spherical codes, https://cohn.mit.edu/spherical-codes/.
- arXiv:2612.01131 (Hass, Schlafly), abstract page only.

Not read: either PDF, either code base, the Musin-Tarasov papers, the
Hass-Schlafly full text.

## Findings

1. Openness: sound. Cohn's table (retrieved 2026-12-05) marks n = 3, N = 15
   and N = 16 as optimal (with the minimal polynomials 13x^5 - x^4 + 6x^3 +
   2x^2 - 3x - 1 and 23x^6 + 6x^5 + 5x^4 + 4x^3 - 3x^2 - 2x - 1, citing the
   two preprints) and N = 17 as not optimal, cosine 0.628094415070021646...,
   minimal polynomial of degree 10, reference Danzer. A web search on
   2026-12-05 ("Tammes problem seventeen points proof 2026") found no claim
   for 17. The README's attribution of this to Hass-Schlafly could not be
   checked from the abstract, but Cohn's table itself confirms it.

2. Source faithfulness: sound. The Zenodo descriptions match the brief: N = 15
   value arccos u ≈ 53.65785°, attained by exactly two configurations
   (Buddenhagen-Kottwitz) with non-isomorphic contact graphs; N = 16 is
   explicitly a "candidate", not reviewed by anyone outside the authors.
   Facts the mission should take into account (from the records):
   - The N = 15 Lean proof takes as hypotheses the plane graph enumeration
     (plantri plus a filter to maximum degree <= 5) and the refutation by
     the interval program; the trusted components are named there.
   - The N = 16 package was ported from the N = 15 package ("is derived from
     10.5281/zenodo.23063365"). Agreement between the two pipelines is
     therefore not independent evidence, and a flaw in the shared method
     would affect both.
   - The N = 16 enumeration covers 4,256,414,982 class graphs, with 3,282,365
     first-level survivors at n = 16, and the certificate trees are not
     stored (regenerable at a cost given in its section 6).

3. Logical reduction: sound. The mission's outcome is an audit verdict, not a
   claim about T(17), and its success condition (correct / repairable gaps /
   incorrect, with controls) follows from the tasks. The brief's
   consequence "if 16 has a gap, re-scope to 16" is correct ordering.

4. Hypotheses: sound. H1 ("the pipelines are correct and reusable") is what
   the mission tests, not a premise. The audit report is asked to separate
   proved, computed and assumed steps, which is exactly what is needed given
   the hypotheses listed in the N = 15 record.

5. Completeness and exactness: sound, with remarks. Task 2 asks the right
   questions (completeness of the graph enumeration, rigour of the interval
   elimination). Non-blocking:
   - The N = 13 and 14 control "compare counts with Musin-Tarasov" works only
     if Musin-Tarasov published counts for the same graph class as the
     2026 pipelines (degree filter, free-point handling, "class graphs");
     I did not verify that they did. The robust control is reproducing the
     known optimum and the optimal contact graph(s) for N = 13 and 14, and
     comparing counts only where the classes coincide.
   - The independent re-implementation of the enumeration should be
     independent of both 2026 packages, since one is a port of the other.
   - The audit should explicitly cover the local rigidity estimate near the
     known optima (the N = 15 record says the interval computation rules
     out everything "except near the two known optima, where a local rigidity
     estimate concludes"); that junction is a typical place for gaps.

6. Computability and budget: sound. Stage 0 (get the material, run the
   N = 13 and 14 controls, estimate the cost of re-running 15 and 16) is
   defined and capped at 10 CPU-hours; re-running N = 16 (over 4 * 10^9
   graphs and regenerating 3.6 * 10^6 trees) is gated on approval. The
   fallback to a paper-only audit is sensible.

## Required changes (if REVISE or REJECT)

None. Non-blocking: note that the N = 16 package is a port of the N = 15
package; make the N = 13 and 14 controls "known optimum and contact graph"
rather than counts unless the classes coincide; ask the audit to examine the
local rigidity step near the optima.
