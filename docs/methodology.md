# Methodology

## Pipeline

1. Discover. Collect candidates from the sources in [sources.md](sources.md),
   judged by mathematical content. Record each in [PROBLEMS.md](../PROBLEMS.md)
   as DISCOVERED.
2. Investigate. For each candidate worth a look, establish:
   1. the original source and the exact statement;
   2. evidence that it is still open (latest literature, not only the
      service that listed it);
   3. the main known results and the latest status;
   4. which special cases are settled and which are not;
   5. if a Lean statement exists, whether it is faithful to the source;
   6. what would count as a complete resolution.
3. Evaluate against [selection-criteria.md](selection-criteria.md).
4. Brief. Write `problems/<id>/` from
   [templates/research-brief.md](../templates/research-brief.md).
5. Plan. Split the work into missions from
   [templates/research-mission.md](../templates/research-mission.md), one
   file per independent line of attack.
6. Track. Update the ledger and `problems/<id>/status.md` as missions report.

## Ledger states

| State | Meaning |
|---|---|
| DISCOVERED | Seen in a source, not yet checked. |
| INVESTIGATING | Literature and statement under study. |
| BRIEFED | Brief and missions written; missions DRAFT, awaiting independent review. |
| READY | At least one mission has an approving independent review (see AGENTS.md); research can start. |
| ACTIVE | A spare agent is working on a mission. |
| BLOCKED | A specific obstacle is recorded. |
| PARKED | Set aside for now, with the reason and what would reopen it. |
| SOLVED | Completely resolved by us and verified. |
| EXCLUDED | Out of scope, or already solved in the literature. |

The mathematical status (open, solved, claimed, disputed) is a separate
column from our state.

## Evidence

Every fact carries a source: URL and retrieval date, repository and commit
SHA, or bibliographic reference. Inferences are marked "Inference:". When a
problem's openness cannot be confirmed, the uncertainty is written down.
