# Challenge Architecture

## Goal

Extend the existing Study Planning Agent so that overlapping or otherwise unsafe study sessions are detected, rejected, and recorded. A rejected candidate is not a successful plan.

## Current baseline

The semester project already provides:

- a layered agent (`StudyPlanningOrchestrator`, `Planner`, `PlanningPolicy`)
- ports for calendar, memory, and study persistence
- SQLite tables for students, assignments, requests, plans, memory events, and tool calls
- Factory + Adapter + Decorator construction of the calendar tool
- Week 10 tests and evaluation for success, missing input, and calendar failure

The missing safety property was that `Planner` can reuse calendar slots with `availability[index % len(availability)]`, which creates duplicate or overlapping sessions when there are more assignments than slots.


## Component map

```mermaid
flowchart TB
    O[StudyPlanningOrchestrator] --> P[Planner]
    P -->|Candidate plan| O
    O --> V[ScheduleValidator]
    V -->|Validation results| O
    O -->|Conflicts: Rejected| R[MemoryStore and StudyRepository]
    O -->|No conflicts: Completed| R
    O -->|Calendar or planning error: Failed| R
    R --> DB[(SQLite)]
    T[Automated tests] --> V
    T --> O
```



## Integration contract

The orchestrator implements the following workflow:

1. Generate a candidate study plan using the Planner.
2. Handle empty calendar availability as a planning failure.
3. Validate the candidate using ScheduleValidator.
4. If conflicts are detected, record the rejection reasons
   and transition to Rejected.
5. Return an empty plan when the candidate is rejected.
6. Save the study plan only when validation succeeds.
7. Transition to Completed after successful persistence.
8. Preserve student data, assignments, request history,
   and reflection events in SQLite.


```python
from agent.schedule_validator import ScheduleValidator

validator = ScheduleValidator()
conflicts = validator.find_conflicts(plan)  # list[str]; empty means safe
ok = validator.is_valid(plan)               # bool
```

`Planner.create_plan()` raises `ValueError("No calendar availability for scheduling.")` when assignments exist and the availability list is empty.

The integrated orchestrator performs the following steps:

1. Catch that `ValueError` and move the request to `Failed`.
2. Call `find_conflicts()` on every candidate plan.
3. If the conflict list is not empty, record the reasons, move to `Rejected`, and return an empty plan.
4. Call `save_plan()` only after validation succeeds.
5. Keep student/assignment rows and request history even when the plan is rejected.

## Why this shape

Validation is a closed, testable policy over `StudyPlan` objects. Putting overlap arithmetic in the SQLite adapter would hide scheduling rules behind SQL. Putting it only inside the planner would mix generation with safety and make independent tests harder. The orchestrator already owns state transitions and persistence, so rejection belongs there.
