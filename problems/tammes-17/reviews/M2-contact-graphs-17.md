# Review of tammes-17-M2

Mission: missions/M2-contact-graphs-17.md
Mission hash: f47ec5923b6a8ac479ccd7a7063659cf72598234c40d07b5d819f87ce5eac247
Reviewer: independent reviewer agent (Claude Opus 5.5, claude-opus-5-5), Claude Code subagent session of 2026-12-05; not the mission's author
Date: 2026-12-05
Verdict: REVISE

## Scope of the review

Read: the mission (repository commit 985e0c8), the problem's README.md,
statement.md, literature.md, approaches.md, status.md, AGENTS.md (section
"Mission review and READY") and templates/mission-review.md.

Sources read, retrieved 2026-12-05: Zenodo records 23450670 (N = 15, v1.4.0)
and 23312437 (N = 16, v1.0), descriptions only; Cohn's table
https://cohn.mit.edu/spherical-codes/; the Zenodo record of Hashimoto,
https://doi.org/10.5281/zenodo.24815980 (title and date only; the value
51.54865 was not visible without reading the PDF).

Not read: Musin-Tarasov papers, Danzer 1986, Tarnai-Gáspár 1983,
Bachoc-Vallentin 2008, the Hashimoto PDF.

## Findings

1. Openness: sound. Cohn's table (2026-12-05) lists N = 17 without the
   optimality mark: cosine 0.628094415070021646..., i.e. about 51.0903°,
   minimal polynomial of degree 10, reference Danzer.

2. Source faithfulness: partly verified. Danzer's value agrees with Cohn's
   table. The upper bounds 51.69 (Bachoc-Vallentin), 51.56993 (Xia) and
   51.54865 (Hashimoto, Zenodo 2026-12-04, record exists) were not checked
   against the documents. The brief's expectation (H2: "thousands, not
   millions" of graphs; stop at about 10^6) is contradicted by the N = 16
   data: the N = 16 record reports 4,256,414,982 candidate ("class") graphs
   and 3,282,365 first-level survivors at n = 16. N = 17 will be larger.

3. Logical reduction: defect in task 4. The overall scheme is right: if
   T(17) > t_D, an optimal configuration has an irreducible contact graph in
   the enumerated class, realized with d = T(17) > t_D; eliminating every
   graph except those whose maximum is t_D proves T(17) = t_D. The mission
   also correctly warns that eliminating at t_D + δ proves only
   T(17) <= t_D + δ. But task 4 allows "a proved local-optimality argument"
   to determine a survivor's maximum d. Local optimality of the known
   realization does not exclude another realization of the same graph
   with larger d: the realization space of a graph with edge length d can
   have several components or local maxima. What is needed is global:
   certified exclusion of d > t_D on the whole realization space except a
   small explicit neighbourhood of the known realization, plus a local
   uniqueness (rigidity) estimate inside that neighbourhood. This is the
   structure of the N = 15 proof as described in its record ("an interval
   computation rules out each of them except near the two known optima,
   where a local rigidity estimate concludes").

4. Hypotheses: defect (needs to be made explicit). The local lemmas of task 1
   (degrees, face sizes, angle sums) are derived for d in a range, and the
   upper end of that range is a proved upper bound on T(17). The mission
   does not say which upper bound is used. The sharpest ones (Xia 2026,
   Hashimoto 2026) are unrefereed preprints; using one of them as a premise
   is using an unchecked result. Either use the refereed Bachoc-Vallentin
   bound (51.69°), or re-verify the exact rational certificate of the chosen
   bound as part of the mission, and state which. (Degree bound sanity check
   by the reviewer: for d ≈ 51.09°, two neighbours at distance d from a
   vertex and at least d from each other subtend at least
   arccos(cos d / (1 + cos d)) ≈ 67.3° at the vertex, so degree <= 5 holds
   for all d >= t_D; but face-size and angle lemmas may need the upper end.)

5. Completeness and exactness: mostly sound. Task 1 explicitly keeps rattlers,
   cut vertices, disconnected and low-connectivity graphs unless excluded by
   a proved lemma, and task 2 requires covering what a generator omits; task
   3 requires outward rounding or exact arithmetic. Two gaps:
   - The exact value t_D is needed for task 4 ("maximum is t_D exactly").
     The mission should name the exact description (Cohn's table gives a
     degree-10 minimal polynomial for cos t_D; Danzer / Tarnai-Gáspár for
     the configuration) and require the agent to verify it independently.
   - The elimination criterion should be stated as "no realization with
     d > t_D" (strictly), or with d >= t_D and then the survivors handled by
     the corrected task 4; the current wording mixes "d >= t_D" with
     "non-edges longer than d" and "a rigorous value below t_D", which is
     consistent but should be one precise statement.

6. Computability and budget: defect. Stage 0 is defined and capped, but the
   brief's stop rule ("explodes beyond about 10^6 graphs") would fire at
   once given the N = 16 baseline of over 4 * 10^9 graphs; the mission
   should replace it by its own rule based on the N = 16 figures, and the
   extrapolation in Stage 0 should start from those figures (graphs,
   survivors, trees, CPU cost reported by the N = 16 package). "Two
   independent enumerations" at 10^10 graphs or more is itself a large cost
   that must be in the budget request. Also, the README says the
   enumeration "can start at once", while the mission says "do not start
   before M1 reports"; the mission's rule is the safer one, and the brief
   should agree with it.

## Required changes (if REVISE or REJECT)

1. Task 4: replace "a proved local-optimality argument" by a global argument:
   certified exclusion of d > t_D outside an explicit neighbourhood of each
   known realization, plus a proved local uniqueness / rigidity estimate
   inside it (or an exact algebraic determination of the global maximum
   over the whole realization space).
2. Task 1: name the upper bound on T(17) that the local lemmas rely on, and
   either use a refereed one (Bachoc-Vallentin 51.69°) or require
   independent verification of the chosen preprint certificate.
3. State the exact algebraic description of t_D to be used and require its
   independent verification.
4. State the elimination criterion as one precise condition (d > t_D
   strictly, or d >= t_D with survivors passed to the corrected task 4).
5. Replace the inherited stop rule of about 10^6 graphs by a rule based on the
   N = 16 figures (about 4.3 * 10^9 graphs, 3.3 * 10^6 survivors), make the
   Stage 0 extrapolation start from them, and include the cost of the second
   independent enumeration in the budget request.
