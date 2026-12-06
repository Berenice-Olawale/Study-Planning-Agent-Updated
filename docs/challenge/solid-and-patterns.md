# SOLID Principles and Design Patterns

This review covers the Safe Scheduling increment on top of the Week 9 Factory / Adapter / Decorator work.

## SOLID

### Single Responsibility Principle

| Class | Reason to change |
|---|---|
| `Planner` | How candidate slots are chosen, including the empty-availability guard |
| `ScheduleValidator` | Which interval relationships count as conflicts |
| `PlanningPolicy` | Session-length cap |
| `StudyPlanningOrchestrator` | Workflow order, rejection, and what is persisted |
| `SQLiteStudyRepository` | How rows are written |

Conflict detection logic is encapsulated in ScheduleValidator.
The orchestrator invokes the validator and coordinates rejection
and reflection persistence, while the repository remains
responsible for database operations.

### Open/Closed Principle

`ScheduleValidator.find_conflicts()` is the extension point for additional slot rules (for example overnight sessions later). Callers keep using `is_valid()` / `find_conflicts()`. Calendar logging already follows OCP through `LoggingCalendarDecorator`, which wraps any `CalendarPort` without editing `FakeCalendarAdapter`.

The small calendar factory is still not a plugin system: a new provider name requires a factory change. That limitation is unchanged and acceptable for this project.

### Liskov Substitution Principle

Any `CalendarPort` implementation, including the logging decorator, must return a slot list or raise `CalendarUnavailableError`. The decorator re-raises failures instead of converting them to `[]`, which would look like empty availability and could be confused with the new planner `ValueError`.

`ScheduleValidator` treats every `StudyPlan` the same way: invalid slots become conflict strings; it does not require a special subclass of `StudyPlan`.

### Interface Segregation Principle

Ports stay narrow:

- `CalendarPort.get_availability()`
- `MemoryStore.load()` / `append()`
- `StudyRepository` persistence operations

`ScheduleValidator` is not forced behind a port because it has no external side effects. Tests import the class directly.

### Dependency Inversion Principle

The orchestrator depends on calendar, memory, and repository abstractions, not SQLite classes. `run.py` remains the composition root (factory, decorator, SQLite adapters, planner policy).

The orchestrator uses `ScheduleValidator` as an application service to validate candidate plans before persistence. Scheduling conflicts are rejected, and reflection events preserve the rejection reasons in SQLite.

## Design patterns already in the system

| Pattern | Where | Role in this challenge |
|---|---|---|
| **Factory** | `CalendarAdapterFactory` | Builds a `CalendarPort` without involving the validator |
| **Adapter** | `FakeCalendarAdapter`, SQLite adapters | Translate ports to fake calendar / SQLite |
| **Decorator** | `LoggingCalendarDecorator` | Logs tool calls; does not decide plan safety |
| **Strategy** | `PlanningPolicy` injected into `Planner` | Session-length rule is replaceable in tests |
| **Template / orchestrated workflow** | `StudyPlanningOrchestrator.generate_plan()` | Fixed steps: observe, tool, plan, validate, persist |

## Pattern used for safe scheduling

`ScheduleValidator` is a **dedicated validation service** (a form of Specification / Policy object):

- input: a `StudyPlan`
- output: a list of unmet scheduling constraints
- no persistence and no user interface

That keeps the algorithm reusable for:

- orchestrator rejection
- `verify_scheduler.py`
- David's automated tests and evaluation scenarios

## What we deliberately did not do

- No God-class orchestrator that also parses `"Monday 09:00-11:00"`.
- No new database table required for the validator itself; reflection reuses `planning_requests` and `memory_events`.
- No calendar write operations. The agent still only reads availability.
