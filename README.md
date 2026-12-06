# Study Planning Agent

**Course:** Software Engineering and AI Agent Fundamentals  
**Course code:** GAINBAN-SZOFMEIN-1  
**Project type:** Semester laboratory project  
**Current assignment:** Safe Scheduling and Agent Reflection Challenge (30 points)

## About This Repository

This repository contains the semester project for the Software Engineering and AI Agent Fundamentals course. The teacher-provided Study Planning Agent is extended so that unsafe study plans are detected, rejected, and recorded.

Team repository: [https://github.com/Berenice-Olawale/Study-Planning-Agent-Updated](https://github.com/Berenice-Olawale/Study-Planning-Agent-Updated)

## Challenge objective

Extend the application to:

- detect scheduling conflicts in candidate study plans
- reject unsafe plans instead of presenting them as success
- preserve request data and rejection reasons in SQLite
- add automated tests and agent evaluation
- keep architecture documentation and Mermaid diagrams aligned with the code

## Team and branches

Work only on the assigned feature branch. Open a Pull Request into `main`. Do not push directly to `main`.

| Person | Responsibility | Branch |
|---|---|---|
| Berenice | Safe scheduling and core validation | `feature/safe-scheduling` |
| Miriam | Agent reflection and SQLite persistence | `feature/agent-reflection` |
| David | Automated testing and agent evaluation | `feature/testing-evaluation` |
| Ayana | Architecture, Mermaid diagrams, documentation | `feature/architecture-documentation` |

## How to run

From the project root:

```bash
python -m unittest discover -s tests -v
python evaluate_agent.py
python run.py --reset-db
python verify_scheduler.py
python inspect_database.py
```

Useful `run.py` scenarios:

```bash
python run.py --reset-db
python run.py --reset-db --calendar-fail
python run.py --reset-db --no-assignments
```

`ScheduleValidator` usage for integration and tests:

```python
from agent.schedule_validator import ScheduleValidator

validator = ScheduleValidator()
conflicts = validator.find_conflicts(plan)  # empty list means no conflicts
ok = validator.is_valid(plan)
```

If assignments exist but the calendar has no slots, `Planner.create_plan()` raises `ValueError` with the message `No calendar availability for scheduling.`

## Documentation map

| Topic | Location |
|---|---|
| Challenge architecture, SOLID, traceability, sprint | [`docs/challenge/README.md`](docs/challenge/README.md) |
| Safe-scheduling algorithm and verification | [`docs/safe-scheduling.md`](docs/safe-scheduling.md) |
| Structural Mermaid diagrams | [`docs/models/README.md`](docs/models/README.md) |
| Behavioural Mermaid diagrams | [`docs/behavior/README.md`](docs/behavior/README.md) |
| System and agent architecture | [`docs/architecture/README.md`](docs/architecture/README.md) |
| Week 9 SOLID / patterns lab | [`docs/design-patterns/README.md`](docs/design-patterns/README.md) |
| Week 8 Scrum simulation | [`docs/project-management/README.md`](docs/project-management/README.md) |
| Week 10 tests and evaluation | [`docs/testing/README.md`](docs/testing/README.md) |

## Current status

- Safe scheduling and the empty-calendar guard are fully integrated.
- The ScheduleValidator detects overlapping sessions, duplicate slots, and invalid time intervals.
- Agent reflection is implemented. Scheduling conflicts are recorded in SQLite, and unsafe plans are rejected.
- Scheduling conflicts result in the `Rejected` state.
- Calendar failures and planning errors result in the `Failed` state.
- Missing assignments result in the `WaitingForInput` state.
- Only validated study plans are saved to the database.
- All 17 automated tests pass successfully.
- Conflict rejection and reflection persistence are covered by automated acceptance tests.
- The standalone evaluation script currently contains four baseline scenarios.
- Architecture documentation and Mermaid diagrams reflect the final integrated implementation.


## Current Repository Structure

```text
study-planning-agent/
|-- adapters/
|-- agent/
|   |-- orchestrator.py
|   |-- planner.py
|   |-- planning_policy.py
|   |-- schedule_validator.py
|   `-- states.py
|-- db/
|   `-- schema.sql
|-- docs/
|   |-- architecture/
|   |-- behavior/
|   |-- challenge/
|   |-- data-model/
|   |-- design-patterns/
|   |-- models/
|   |-- project-management/
|   |-- testing/
|   `-- safe-scheduling.md
|-- domain/
|-- factories/
|-- ports/
|-- tests/
|-- evaluate_agent.py
|-- inspect_database.py
|-- README.md
|-- run.py
`-- verify_scheduler.py
```

## Laboratory history

- Week 1: Git workflow and introductory agent simulator
- Week 2: requirements engineering and use-case modeling
- Week 3: structural models and Python domain model
- Week 4: behavioral models and executable agent workflow
- Week 5: architectural decomposition and interfaces
- Week 6: conceptual data model, relational design, and SQLite persistence
- Week 7: coding standards, code review, branching and traceability
- Week 8: Scrum planning simulation
- Week 9: SOLID refactoring, Factory / Adapter / Decorator
- Week 10: automated testing, TDD, and agent evaluation
- Challenge: safe scheduling, agent reflection, tests, and architecture documentation
