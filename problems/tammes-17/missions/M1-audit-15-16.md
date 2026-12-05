# Mission tammes-17-M1: audit and reproduce the 2026 proofs for N = 15 and 16

Problem: [tammes-17](../README.md)
Written: 2026-12-05 by the main agent
Revised: 2026-12-05 after the audit in [PR #1](https://github.com/yuiseki/LeanYuisekinLeftToSolve/pull/1)
Status: DRAFT. Previously approved in [../reviews/M1-audit-15-16.md](../reviews/M1-audit-15-16.md) under the mission-only hash; re-review required under dependent-document hashing
(see [AGENTS.md](../../../AGENTS.md#mission-review-and-ready)).

## Goal

Establish whether the 2026 computer-assisted proofs of the Tammes problem for
N = 15 (mt0-svg) and N = 16 (Kępiński, "proof candidate") are correct, and
extract a reusable, documented pipeline for N = 17.

## Repository

Create `yuiseki/TammesContactGraphs` (public). Do not modify LeanGeodesy or
LeanSphericalCovering main branches; Lean experiments go in this repository.

## Background to read first

- [../README.md](../README.md).
- Musin-Tarasov papers on N = 13 and 14 and on irreducible contact graphs.
- The two Zenodo preprints and their code (doi:10.5281/zenodo.23450670,
  doi:10.5281/zenodo.23312436; GitHub mt0-svg/tammes-15).

## Tasks

1. Obtain both preprints and their code; record versions (DOI version, commit).
2. Re-run each pipeline under the resource limits; check every step against
   the paper: graph enumeration completeness (compare counts with
   Musin-Tarasov for N = 13, 14 as controls), local lemmas, and rigour of the
   numerical elimination (interval arithmetic or exact?).
3. Write an audit report: what is proved, what is computed, what is assumed,
   any gap; classify each as fact or inference.
4. Package the reproducible pipeline with tests (N = 13, 14 controls).

## Mathematical success condition

An audit conclusion for each of N = 15 and 16: correct as stated, correct
with repairable gaps (listed), or incorrect (with the failing step), plus a
pipeline that reproduces the controls.

## Verification

Controls (N = 13, 14 known results reproduced); independent re-implementation
of at least the graph enumeration step.

## Stop conditions

- If the code is unavailable or does not run after reasonable effort,
  report and switch to a paper-only audit.
- Stage 0 (pilot, at most 10 CPU-hours): obtain the material and re-run the
  N = 13 and 14 controls. Report the measured cost and an estimate for
  re-running N = 15 and 16. Larger runs only after the requester approves a
  budget based on that measurement.

## Reporting

Commit SHAs, audit report, status lines for ../status.md (and a note for the
ledger if N = 16 turns out to be open).

## Constraints

- Separate facts from inferences.
- `systemd-run --user --scope -q -p MemoryMax=8G -p MemorySwapMax=0 -p CPUQuota=400% -- <cmd>` for heavy runs.
- Report problems found in others' work to the requester first; do not contact
  authors or post publicly without approval.
