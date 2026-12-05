# Agents

## Roles

- Main agent (topic scout). Surveys sources, checks that problems are really
  open, evaluates and selects topics, writes research briefs and missions,
  keeps the ledger. It does not prove, search numerically at length, or
  implement Lean code, and it does not change the existing Lean libraries.
- Spare agents (researchers). Each takes one mission from
  `problems/<id>/missions/`, works in the repository the mission names (an
  existing library or a dedicated research repository), and reports back
  results with commit SHAs. They do not edit the ledger beyond the status
  lines the mission asks them to update.
- Mission reviewer (independent agent). A capable agent other than the
  mission's author, started without the author's conclusions, that judges
  the mathematics of a mission and writes a review record (see below).
- Reviewer (external). Reads this repository on GitHub. Everything needed to
  audit a decision must be in the repository.

## Mission review and READY

1. The main agent writes missions with `Status: DRAFT`. It does not approve
   its own missions.
2. Mathematical judgment (reductions, completeness of enumerations, kind and
   exactness of certificates, use of unproved hypotheses, budget design) is
   made by an independent mission reviewer, recorded at
   `problems/<id>/reviews/<mission-stem>.md` from
   [templates/mission-review.md](templates/mission-review.md).
3. A mission may be marked `Status: READY` (or `Status: ACTIVE`) and handed
   out only when its review has `Verdict: APPROVE`, names a reviewer other
   than the author, and records the mission's current hash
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
   Those rely on running a genuinely independent reviewer and auditing Git
   history.
5. Compute is staged: every mission starts with a Stage 0 pilot of at most
   10 CPU-hours that measures cost; larger runs need the requester's approval
   based on the measurement.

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
