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
    subgraph Implemented["Implemented on main"]
        V["ScheduleValidator"]
        P["Planner empty-calendar guard"]
        D["docs/safe-scheduling.md"]
    end

    subgraph Integration["Required integration"]
        O["Orchestrator calls validator"]
        R["Reject + persist reasons"]
        T["New tests and evaluation cases"]
    end

    P --> V
    V --> O
    O --> R
    V --> T
    R --> T
```

## Integration contract

Other team members can rely on this API:

```python
from agent.schedule_validator import ScheduleValidator

validator = ScheduleValidator()
conflicts = validator.find_conflicts(plan)  # list[str]; empty means safe
ok = validator.is_valid(plan)               # bool
```

`Planner.create_plan()` raises `ValueError("No calendar availability for scheduling.")` when assignments exist and the availability list is empty.

The orchestrator should:

1. Catch that `ValueError` and move the request to `Failed`.
2. Call `find_conflicts()` on every candidate plan.
3. If the conflict list is not empty, record the reasons, move to `Failed`, and return an empty plan.
4. Call `save_plan()` only after validation succeeds.
5. Keep student/assignment rows and request history even when the plan is rejected.

## Why this shape

Validation is a closed, testable policy over `StudyPlan` objects. Putting overlap arithmetic in the SQLite adapter would hide scheduling rules behind SQL. Putting it only inside the planner would mix generation with safety and make independent tests harder. The orchestrator already owns state transitions and persistence, so rejection belongs there.
