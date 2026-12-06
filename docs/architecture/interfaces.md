# Interfaces

```mermaid
classDiagram
    class CalendarPort {
        <<interface>>
        +get_availability()
    }

    class MemoryStore {
        <<interface>>
        +load()
        +append(event)
    }

    class StudyRepository {
        <<interface>>
        +save_student(student)
        +save_assignments(student_id, assignments)
        +create_request(student_id)
        +update_request_state(request_id, state)
        +log_tool_call(request_id, tool_name, status, details)
        +save_plan(plan)
    }

    class FakeCalendarAdapter {
        -bool should_fail
        +get_availability()
    }

    class LoggingCalendarDecorator {
        -CalendarPort wrapped
        +get_availability()
    }

    class SQLiteMemoryStore {
        +load()
        +append(event, request_id)
    }

    class SQLiteStudyRepository {
        +save_student(student)
        +save_plan(plan)
        +update_request_state(request_id, state)
    }

    class StudyPlanningOrchestrator {
        -Planner planner
        -CalendarPort calendar
        -MemoryStore memory
        -StudyRepository repository
        -ScheduleValidator validator
        +generate_plan(student, assignments)
    }

    class Planner {
        +create_plan(student, assignments, availability)
    }

    class ScheduleValidator {
        +parse_slot(slot)
        +find_conflicts(plan)
        +is_valid(plan)
    }

    FakeCalendarAdapter ..|> CalendarPort : implements
    LoggingCalendarDecorator ..|> CalendarPort : implements
    LoggingCalendarDecorator --> CalendarPort : wraps
    SQLiteMemoryStore ..|> MemoryStore : implements
    SQLiteStudyRepository ..|> StudyRepository : implements
    StudyPlanningOrchestrator --> CalendarPort : uses
    StudyPlanningOrchestrator --> MemoryStore : uses
    StudyPlanningOrchestrator --> StudyRepository : uses
    StudyPlanningOrchestrator --> Planner : delegates candidate plan
    StudyPlanningOrchestrator --> ScheduleValidator : validates candidate
```

## Why these interfaces matter

`CalendarPort`, `MemoryStore`, and `StudyRepository` keep the orchestrator independent of SQLite and of a particular calendar provider. `ScheduleValidator` is a cohesive application service rather than a port: it has no I/O. Tests can construct a `StudyPlan` and call `find_conflicts()` without a database.

The composition root in `run.py` constructs the
`StudyPlanningOrchestrator` without an explicit validator argument.

The orchestrator creates a default `ScheduleValidator` when
none is provided. Every generated candidate plan is validated
before persistence, ensuring that unsafe schedules are rejected.