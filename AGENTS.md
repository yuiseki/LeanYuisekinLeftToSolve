# Agents

## Research organization (as of 2026-12-06)

| Role | Agent | Model | Reasoning effort |
|---|---|---|---|
| Main Agent | Claude Code | Opus 5.5 | Medium |
| Audit Agent | OpenAI Codex | GPT-6 Luna | Medium |
| Proof Agent | Google Antigravity | Gemini 4 Neon | Low |
| Supervisory Agent | OpenAI ChatGPT | GPT-6.2 | High |

The requester changed this assignment on 2026-12-06 to balance usage: the
Audit Agent and the Proof Agent swapped providers, and the Proof Agent's
reasoning effort became Low. The Main Agent and the Supervisory Agent are
unchanged. See "Role change of 2026-12-06" below for the rules that
apply to work done before the change.

Previous assignment, in force from 2026-12-05 until the change on
2026-12-06:

| Role | Agent | Model | Reasoning effort |
|---|---|---|---|
| Main Agent | Claude Code | Opus 5.5 | Medium |
| Audit Agent | Google Antigravity | Gemini 4 Neon | Medium |
| Proof Agent | OpenAI Codex | GPT-6 Luna | Medium |
| Supervisory Agent | OpenAI ChatGPT | GPT-6.2 | High |

Responsibilities:

- Main Agent: searches for open problems, maintains the ledger, and writes
  research briefs and missions. It does not prove, search numerically at
  length, or implement Lean code, and it does not change the existing Lean
  libraries. It does not approve its own missions.
- Audit Agent: independently audits and approves the mission candidates
  newly added to the ledger, and nothing else (requester's rule of
  2026-12-06). Its review records are the only basis for marking a mission
  READY. Implementation results are accepted by machine verification (see
  "Independent audit and machine verification").
- Proof Agent: carries out mathematical research, proof search and Lean
  formalization on approved (READY) missions, in the repository each
  mission names, and reports results with commit SHAs. It does not edit the
  ledger beyond the status lines a mission asks it to update.
- Supervisory Agent: research strategy, audit of deliverables when the
  requester asks for one, coordination between agents, and advice to the
  requester.

The human requester holds the final decision on everything.

No agent performs another role without the requester's permission. In
particular, the Main Agent does not start its own subagents to audit or
approve missions or to prove results: agents of the same provider share
blind spots, which is why the roles are split across providers. The Main
Agent may use subagents only for preparatory survey work (reading
literature and web pages), and their findings never replace an audit.

The model assignments are the current operating policy and can be changed
by the requester.

Older documents in this repository say "spare agents" for the agents that
work on missions; that is the Proof Agent. "Independent reviewer" in older
records and in `scripts/check_ready.py` means the Audit Agent. External
readers of this repository on GitHub are not a role, but everything needed
to audit a decision must be in the repository.

## Role change of 2026-12-06

1. Past records stand. Review records, audit records and approvals made
   before the change remain valid as they are. Examples are the reviews
   under `problems/<id>/reviews/` and the audits under `docs/audits/` by
   Google Antigravity / Gemini 4 Neon as Audit Agent, and the 2026-12-05
   re-reviews. Their `Reviewer:`, `Auditor:` and author fields, the status
   lines and the logs are not rewritten. A role name in a past record means
   the agent that held the role on that record's date, per the tables
   above.
2. No agent independently audits its own implementation. This holds for
   work done before or after the change, and for every independent audit of
   an implementation, whether a mission requires it, a material change
   triggers it, or the requester asks for it. In particular, OpenAI Codex
   (GPT-6 Luna), the Audit Agent from 2026-12-06, does not audit
   deliverables it implemented as Proof Agent before the change. Who
   implemented what is taken from the ledger (status lines, audit records),
   certificate notes and commit messages. Known cases:

   | Deliverable | Implemented by | Source of the attribution |
   |---|---|---|
   | LeanGeometricGraphTheory, K28 M0 milestone A (`fe321d2`) and milestone B (`d0a98fb`), already audited PASS | OpenAI Codex / GPT-6 Luna, Proof Agent on 2026-12-05 | `problems/rectilinear-crossing-k28/status.md`, `docs/audits/2026-12-05-k28-m0-milestone-*-audit.md` |
   | LeanGeometricGraphTheory commits after milestone B, up to `71ecdc6` (allowable-sequence foundations) | the Proof Agent of 2026-12-05, i.e. OpenAI Codex / GPT-6 Luna (inference from the role assignment; the commits do not name the agent) | role table above; commit history |
   | LeanCirclePacking circle-in-circle lower bounds (Oler's inequality) | GPT-6 Luna Medium, ported with Claude Code | certificate notes on Leaps in Bounds |
   | LeanSphericalCovering covering lower bounds, N = 9 to 18 | Google Gemini 4 Neon Medium | certificate notes on Leaps in Bounds |
   | Leaps in Bounds `Proofs/HeilbronnHull.lean` | Claude (Opus 5.5) | certificate notes on Leaps in Bounds |

   If a deliverable implemented by OpenAI Codex before the change needs a
   new independent audit, OpenAI Codex does not perform it. Neither does
   OpenAI ChatGPT, which is from the same provider and so is not
   independent of it. The Main Agent does not perform it either. The
   requester designates the auditor (for example Google Antigravity, by
   explicit permission for that audit, since it then acts outside its
   Proof Agent role). Until then such deliverables keep their existing
   audit status. A later audit by the new Audit Agent of new work that
   builds on them covers only the new work.
3. Google Antigravity, the Proof Agent from 2026-12-06, may implement
   missions that it approved as Audit Agent before the change. Approving a
   mission is not auditing an implementation. Its implementations are
   accepted by machine verification as described in "Independent audit and
   machine verification". Any independent audit of them follows rule 2.
4. Unchanged by the role change: the research plans, the missions and
   their approvals, the proof requirements (axioms, `sorry`,
   `native_decide`, statement faithfulness, certificate rules), the compute
   staging and resource limits, the prohibitions, and the process check
   (`scripts/check_ready.py` and its CI). Missions approved before the
   change keep `Status: READY`. Missions awaiting audit, such as
   `leaps-heilbronn-convex-position-M1`, go to the new Audit Agent, which
   is not their author.

## Mission review and READY

1. The Main Agent writes missions with `Status: DRAFT`. It does not approve
   its own missions.
2. Mathematical judgment (reductions, completeness of enumerations, kind and
   exactness of certificates, use of unproved hypotheses, budget design) is
   made by the Audit Agent, recorded at
   `problems/<id>/reviews/<mission-stem>.md` from
   [templates/mission-review.md](templates/mission-review.md).
3. A mission may be marked `Status: READY` (or `Status: ACTIVE`) and handed
   to the Proof Agent only when its review is by the Audit Agent, has
   `Verdict: APPROVE`, names a reviewer other than the author, and records the mission's current hash
   (`python3 scripts/check_ready.py hash <mission.md>`). Any edit to the
   mission other than its header `Status:` line—or any edit to dependent
   problem documents (`README.md`, linked `approaches.md`, etc.)—invalidates
   the review. Only the single header line starting with `Status:` is excluded
   from the hash: change that line alone, keep it on one line in new missions,
   and do not touch any continuation line.
4. CI ([.github/workflows/mission-process.yml](.github/workflows/mission-process.yml))
   enforces only this process (header integrity, `READY`/`ACTIVE` gating,
   mission + dependent-document hash binding, substantive review sections
   without open required changes, no orphan reviews, and `PROBLEMS.md`
   `READY`/`ACTIVE` consistency). It makes no mathematical judgment and must
   not be extended with pattern checks on mission wording.
   What CI cannot guarantee mechanically: reviewer identity authenticity
   (`Reviewer != Author` is a string check), mathematical soundness of prose
   or proofs, accuracy of external citations, or compute-budget realism.
   Those rely on the Audit Agent being a different provider from the
   author, and on auditing Git history.
   Record of 2026-12-05: review records written that day by a Claude
   subagent started by the Main Agent were same-provider pre-checks, not
   audits. They were superseded by the Audit Agent's re-reviews merged in
   PR #1 (`d878d78`) and never count as approval.
5. Compute is staged: every mission starts with a Stage 0 pilot of at most
   10 CPU-hours that measures cost; larger runs need the requester's approval
   based on the measurement.

## Independent audit and machine verification

Two different checks apply to different objects.

### A. Independent audit of the research plan (required)

An independent audit by the Audit Agent, recorded under
`problems/<id>/reviews/` and gating `Status: READY` as described above, is
required for every mission candidate newly added to the ledger. It is the
only audit the Audit Agent performs (requester's rule of 2026-12-06), and it
covers these parts of the candidate:

1. the problem setting: what is open, the sources, and what counts as a
   result;
2. the mathematical statements to be proved, including the exact Lean
   statement or the trusted statement file it must match, and any
   hypotheses;
3. the proof strategy and the reductions it relies on;
4. the novelty claim, including how the result relates to recorded bounds
   and to other work;
5. the success conditions;
6. the stop conditions, including the compute budget.

Machine checking cannot judge these, so they need a reviewer of another
provider than the author.

### B. Machine verification of implementation results (sufficient)

An implementation result of an approved mission is accepted without an
independent audit by another AI when all of the following hold and are
recorded:

1. Statement match. The headline theorems match the approved statements,
   and the match is checked mechanically. Examples: the Leaps in Bounds
   checker (`scripts/check_lean.lean`, which builds the statement from the
   trusted file), Comparator against an approved Challenge file, or
   `Iff.rfl` against a verbatim copy of the approved statement. Where no
   such check exists, the result is not accepted under B, and the Main
   Agent reports it to the requester.
2. Kernel check. The proofs are checked by the Lean kernel: a clean
   `lake build`, and kernel replay where the target uses it.
3. Axioms. `#print axioms` shows only the axioms the mission allows
   (normally `propext`, `Quot.sound`, `Classical.choice`): no `sorry`, no
   `native_decide`, no new axioms.
4. Checks pass. The builds, regression tests and certificate checks that
   the mission or the target repository prescribes all succeed.
5. Success condition. The mission's mathematical success condition is met,
   as stated in the approved mission.

The Proof Agent writes these items into a verification record, with the
commands, their output or exit status, commit SHAs and toolchain versions,
in the mission's report and in the target repository. Every item must be
reproducible from the record by anyone, including the requester. The Main
Agent may record acceptance in the problem's `status.md` once the record is
complete, without making any mathematical judgment of its own. Acceptance
by machine verification is reported as such: "machine-verified against the
approved statement", not "independently audited".

This does not lower the proof requirements. It changes who must confirm
them. The statements are reviewed once, in the audit of the candidate (A,
item 2); after implementation the mechanical match of B.1 takes the place
of any further review. A request in a mission's Verification section for
the Audit Agent to review statements or results after implementation,
including in missions written before this rule, is not carried out. The requester
or the Supervisory Agent may still ask for an independent audit of any
implementation, and rule 2 of "Role change of 2026-12-06" then applies.

### C. When a re-audit is required

A material change is made by writing a revised mission candidate, which
the Audit Agent audits as a newly added candidate (A). This is required
only when the implementation or a revision makes a material change to:

- the statements: a different theorem, a weaker statement, a changed
  constant or value beyond what the mission allows, or a different
  statement file;
- the hypotheses: a new assumption, a conditional result, or an unproved
  input;
- the proof strategy: a route other than the approved one, such as a
  different reduction, a fallback the mission reserves for the requester's
  approval, or a numerical or search component that the mission did not
  plan;
- the trust boundary: kernel checking replaced by attestation or an
  external oracle, a new trusted file or checker, a change of the statement
  source, or a trusted generator in place of a checked one.

Refactoring, performance work, smaller certificates, a stronger value
proved by the approved route, and toolchain ports that keep the checks of
B need no re-audit. When in doubt, the Main Agent asks the requester.

### D. Records

Past review and audit records, including those that independently audited
implementations under the earlier practice (`docs/audits/`), are kept as
they are and not rewritten. This section changes only what is required from
2026-12-06 on.

## Working rules

1. Separate facts from inferences. A fact has a source (URL with retrieval
   date, repository with commit SHA, or a bibliographic reference with
   version). An inference is labelled as such.
2. Do not trust a service's open/solved status or field label. Check the
   original source and the recent literature.
3. A problem solved mathematically but not in Lean is not open. Unrefereed
   claims, unverified AI proofs and mis-formalized statements are recorded as
   such, not as solutions or as open problems.
4. Record the mathematical status of a problem separately from our own
   progress on it.
5. Keep excluded and parked candidates with the reason, so that they are not
   surveyed again and can be revisited when foundations change.
6. Commit and push at each meaningful unit of survey. Commit messages in
   English.
7. Public documents are in English. Reports to the requester are in Japanese.
8. Prefer local clones to remote APIs. Stop querying a service at the first
   rate limit or server error.
9. Wrap programs that load large data in a memory and CPU limit (the host has
   no swap): `systemd-run --user --scope -q -p MemoryMax=8G -p MemorySwapMax=0 -p CPUQuota=400% -- <cmd>`.

## Prohibitions

- No credentials, private information, machine-specific secrets or absolute
  local paths in this repository.
- No full texts of papers whose redistribution is not allowed; cite them.
- On open-math-agents (lefttosolve.com): use it only to discover candidates.
  No leases, heartbeats, submissions, proof shortening or pull requests.
- No web application, database, crawler or dashboard until a need is
  documented. Markdown and Git only, apart from the process check in
  `scripts/check_ready.py` and its CI workflow.
- No exaggeration: do not call a bound improvement or a formalization of a
  known result a resolution of an open problem.
