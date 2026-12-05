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
- Reviewer (external). Reads this repository on GitHub. Everything needed to
  audit a decision must be in the repository.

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
  documented. Markdown and Git only.
- No exaggeration: do not call a bound improvement or a formalization of a
  known result a resolution of an open problem.
