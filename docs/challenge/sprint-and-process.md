# Sprint Backlog, Definition of Done, and Engineering Process

## Sprint goal

Make the Study Planning Agent refuse unsafe schedules, keep an auditable SQLite record of what happened, and prove that behaviour with tests, evaluation, and architecture documentation.

This is a **real implementation sprint**, not the Week 8 classroom simulation. Week 8 artefacts stay in `docs/project-management/` as historical lab work.

## Roles

| Accountability | Person |
|---|---|
| Product Owner / coordinator | Berenice |
| Safe scheduling developer | Berenice |
| Agent reflection and persistence | Miriam |
| Testing and evaluation | David |
| Architecture and documentation | Ayana |

## Sprint backlog

| ID | Item | Owner | Branch | Points | Status |
|---|---|---|---|---:|---|
| PB-SS-01 | Conflict detection and empty-calendar guard | Berenice | `feature/safe-scheduling` | 8 | Done (merged to `main`) |
| PB-SS-02 | Orchestrator rejection, reflection, SQLite evidence | Miriam | `feature/agent-reflection` | 8 | Done |
| PB-SS-03 | New automated tests and extended evaluation | David | `feature/testing-evaluation` | 8 | Automated tests done (17/17); conflict evaluation pending |
| PB-SS-04 | Mermaid diagrams, SOLID, traceability, README, process | Ayana | `feature/architecture-documentation` | 6 | Done |

Selected work totals 30 points, matching the assignment weight.

### Acceptance for PB-SS-01

- Duplicates, overlaps, contained sessions, and invalid ranges are detected.
- Adjacent and different-day sessions are allowed.
- Empty availability raises a clear `ValueError`.
- Original tests still pass.

### Acceptance for PB-SS-02

- Validator is called on the generate-plan path.
- Scheduling conflicts move the request to `Rejected`.
- Empty-calendar errors and calendar failures move the request to `Failed`.
- Rejection reasons are preserved in SQLite.
- Unsafe candidates are not saved as successful study plans.
- Rejection reasons are stored.
- `save_plan()` is not used for unsafe candidates.

### Acceptance for PB-SS-03

- At least three new automated tests.
- Previous tests remain green.
- Evaluation covers a successful schedule and a conflicting schedule.
- Metrics and TDD notes are recorded.

### Acceptance for PB-SS-04

- Structural and behavioural diagrams match the challenge architecture.
- SOLID and patterns are documented with code references.
- Traceability matrix exists.
- README describes the challenge, team workflow, and how to run the project.
- Sprint backlog and Definition of Done are written.

## Definition of Done

A challenge item is done only when all of the following are true:

1. The behaviour required by its acceptance list is implemented or, for documentation, published in the repository.
2. The change lives on the owner's feature branch and is submitted as a Pull Request. Nothing is pushed straight to `main`.
3. `python -m unittest discover -s tests -v` passes on the branch.
4. Architecture boundaries are respected: validator stays free of SQLite; orchestrator owns workflow; adapters stay behind ports.
5. Relevant diagrams or owner docs are updated in the same PR if the public behaviour changed.
6. A teammate can explain the change from the PR description and the linked Markdown.
7. Runtime database files (`*.db`, `*.db-shm`, `*.db-wal`) and secrets are not committed.
8. Unsafe plans are never documented or demonstrated as successful results.

The Week 8 simulation checklist still applies only to the historical Scrum lab. This Definition of Done applies to the 30-point challenge.

## GitHub workflow

```text
clone repository
  -> checkout feature/<assigned-branch>
  -> commit locally with a clear message
  -> push the feature branch
  -> open a Pull Request into main
  -> review
  -> merge
```

Integration order:

1. Safe scheduling (validator API) — already merged.
2. Architecture documentation can merge in parallel because it does not change runtime behaviour.
3. Agent reflection and automated conflict rejection tests are integrated into the project.
4. Testing/evaluation should run against the integrated validator and orchestrator.

## Timeline

| Date | Intent |
|---|---|
| 5 December | Start individual branches; first commits |
| 6 December | Finish individual work, integrate, run tests, start slides |
| 7 December | Review, rehearsal, submission |

## Daily coordination

- Announce API or schema changes in the group chat before pushing them.
- Berenice's validator API is frozen for Miriam and David: `find_conflicts(plan) -> list[str]`, `is_valid(plan) -> bool`.
- Empty-calendar message is exactly `No calendar availability for scheduling.`
- Ayana updates diagrams if those contracts change.

## Engineering practices

- **TDD for new tests:** failing test for a conflict case, then assert on `ScheduleValidator` or orchestrator behaviour, then refactor.
- **Regression:** keep the original nine tests.
- **Evidence:** `verify_scheduler.py` for algorithm scenarios; `inspect_database.py` for persistence; `evaluate_agent.py` for agent metrics.
- **Review:** each feature PR should name the requirement IDs it covers from the [traceability matrix](requirements-traceability.md).
