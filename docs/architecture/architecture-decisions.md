# Architecture Decisions

## ADR-01 - Use layered architecture with ports/adapters at external boundaries

**Status:** Accepted

**Decision:** Keep domain concepts independent, coordinate the use case in an orchestrator, and access external capabilities through abstract ports.

**Reason:** The design is beginner-friendly while demonstrating lower coupling, higher cohesion, replaceable integrations, and clear dependency direction.

## ADR-02 - Keep schedule validation separate from planning and persistence

**Status:** Accepted

**Decision:** Implement conflict detection in `agent/schedule_validator.py` as `ScheduleValidator`. Keep it out of `Planner`, `StudyPlanningOrchestrator` internals that talk to SQLite, and calendar adapters.

**Reason:** Candidate generation, safety checking, workflow coordination, and storage change for different reasons. Independent verification (`verify_scheduler.py`) and upcoming automated tests can exercise the validator without a database. The orchestrator remains the only place that may accept a plan, reject it, and record reflection data.

**Consequences:**

- `Planner.create_plan()` may still produce overlapping candidates when slot reuse occurs.
- Safety is enforced after generation, not by making the planner the only source of valid plans.
- Empty calendar availability is a planner precondition (`ValueError`) because there is no candidate to validate.
- Agent-reflection work must call the validator before `save_plan()` and before presenting a successful result.

## Coupling and cohesion review

| Component | Cohesion | Coupling observation |
|---|---|---|
| `domain/models.py` | High: domain data only | Does not depend on calendar or SQLite |
| `planner.py` | High: candidate scheduling | Domain objects, policy, and availability list |
| `schedule_validator.py` | High: conflict detection only | Depends on `StudyPlan` / `PlanItem` |
| `orchestrator.py` | High: workflow coordination | Uses ports, planner, and validator |
| `planning_policy.py` | High: session-length rule | No I/O |
| `fake_calendar.py` | High: calendar adapter only | Replaceable without changing planner |
| `sqlite_repository.py` | High: relational persistence | Implements `StudyRepository` |

## Dependency direction

Preferred:

```text
Presentation -> Orchestrator -> Planner / ScheduleValidator / Ports -> Domain
                                    ^
                                    |
                              Adapters implement Ports
```
