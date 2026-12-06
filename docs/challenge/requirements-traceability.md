# Requirements Traceability Matrix

This matrix connects challenge requirements to code, verification, diagrams, and owners. Identifiers `CH-*` belong to this assignment. They extend, and do not replace, Week 2 `FR-*` / `NFR-*` / `AG-*` IDs.

## Challenge requirements

| ID | Requirement | Source |
|---|---|---|
| CH-01 | Detect duplicate study sessions | Safe scheduling |
| CH-02 | Detect partially overlapping sessions | Safe scheduling |
| CH-03 | Detect fully contained sessions | Safe scheduling |
| CH-04 | Allow adjacent sessions on the same day | Safe scheduling |
| CH-05 | Allow sessions on different days | Safe scheduling |
| CH-06 | Detect invalid time ranges and unparsable slots | Safe scheduling |
| CH-07 | Handle empty calendar availability without crashing | Safe scheduling |
| CH-08 | Expose `find_conflicts()` and `is_valid()` for reuse | Team API contract |
| CH-09 | Integrate validation into the agent workflow | Agent reflection |
| CH-10 | Reject unsafe plans; do not present them as success | Agent reflection |
| CH-11 | Do not save rejected candidates as successful study plans | Agent reflection |
| CH-12 | Preserve request data and rejection reasons in SQLite | Agent reflection |
| CH-13 | Add at least three new automated tests; keep previous tests green | Testing |
| CH-14 | Extend agent evaluation to successful and conflicting schedules | Evaluation |
| CH-15 | Update structural and behavioural Mermaid diagrams | Architecture docs |
| CH-16 | Document architecture, SOLID, patterns, sprint, and DoD | Architecture docs |

## Traceability

| ID | Implementation | Verification | Diagram / doc | Owner |
|---|---|---|---|---|
| CH-01 | `ScheduleValidator.find_conflicts()` | `verify_scheduler.py` duplicate scenario | Activity + class diagrams | Berenice |
| CH-02 | Same-day interval test `start1 < end2 and start2 < end1` | Partial-overlap scenario | `docs/safe-scheduling.md` | Berenice |
| CH-03 | Same overlap test for contained intervals | Contained-session scenario | `docs/safe-scheduling.md` | Berenice |
| CH-04 | Strict inequalities allow touching end/start | Adjacent-session scenario | State / activity notes | Berenice |
| CH-05 | Different-day pairs are skipped | Separate-day scenario | Object diagram | Berenice |
| CH-06 | `parse_slot()` raises; invalid slots become conflict strings | Invalid range scenario | Class diagram | Berenice |
| CH-07 | `Planner.create_plan()` raises `ValueError` | Empty-availability scenario | Sequence diagram | Berenice / Miriam |
| CH-08 | `agent/schedule_validator.py` | Import used by tests and orchestrator | Architecture contract | Berenice |
| CH-09 | Orchestrator must call validator after `create_plan()` | New workflow tests | Sequence + agent architecture | Miriam |
| CH-10 | Terminal state `Rejected`; no successful `PLAN ->` output | Automated acceptance test | State machine | Miriam |
| CH-11 | Do not call `save_plan()` on conflict or empty calendar | Database inspection | Database diagram | Miriam |
| CH-12 | `planning_requests.status` + `memory_events.message` | `inspect_database.py` | ER diagram | Miriam |
| CH-13 | 17 automated tests covering the integrated implementation | `python -m unittest discover -s tests -v` | Testing docs | David |
| CH-14 | `evaluate_agent.py` success and conflict cases | Evaluation report | `docs/testing/agent-evaluation.md` | David |
| CH-15 | `docs/models/*`, `docs/behavior/*`, `docs/architecture/*` | Diagram review | This folder | Ayana |
| CH-16 | `docs/challenge/*` and root `README.md` | Peer review of documentation PR | Sprint process doc | Ayana |

## Mapping to existing Week 2 requirements

| Challenge need | Existing requirement | Comment |
|---|---|---|
| Safe weekly plan | FR-02 | A plan with overlapping slots is not a valid 7-day plan |
| Transparent rejection | FR-04, AG-04 | Conflict strings explain why the candidate was refused |
| Preserve data on failure | NFR-04 | Rejection must not delete saved students or assignments |
| No invented calendar writes | NFR-02, AG-03 | Validator only reads the candidate; it does not write a calendar |
| Controlled failure | AG-01 family | Empty input, tool failure, and unsafe schedule are explicit states |


## Status at documentation time

| ID | Status |
|---|---|
| CH-01 to CH-08 | Implemented and verified: all eight independent verification scenarios pass |
| CH-09 to CH-12 | Implemented and integrated; conflict rejection and SQLite persistence verified by automated tests |
| CH-13 | Implemented and verified: all 17 automated tests pass |
| CH-14 | Partially implemented: four baseline evaluation scenarios are available; dedicated scheduling-conflict evaluation is pending |
| CH-15 to CH-16 | Architecture diagrams and challenge documentation updated to reflect the final integrated implementation |

