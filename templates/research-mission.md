# Mission <id>-M<n>: <short title>

Problem: [<id>](../README.md)
Written: <date> by the main agent

## Goal

<One paragraph: what this mission must establish.>

## Repository

<Where the work goes: an existing library or a new research repository. Name
it and say whether it must be created.>

## Background to read first

<Files in this repository and external references.>

## Tasks

1. ...

## Mathematical success condition

<The precise statement that, once proved or refuted, completes the mission.>

## Verification

<How the result is checked: Lean build, axiom audit, independent re-run of a
search with a fixed seed, certificate checker, etc.>

## Stop conditions

<When to stop and report instead of continuing: time or compute budget,
a counterexample to the plan, a missing foundation.>

## Reporting

<What to report back: commit SHAs, verification logs, the status line to add
to problems/<id>/status.md.>

## Constraints

- Separate facts from inferences in all reports.
- Memory and CPU limits for heavy runs:
  `systemd-run --user --scope -q -p MemoryMax=8G -p MemorySwapMax=0 -p CPUQuota=400% -- <cmd>`.
- No submissions to external services unless the requester approves.
