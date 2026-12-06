# Class Diagram

The class diagram covers the domain model and the application components used by the Safe Scheduling and Agent Reflection Challenge.

```mermaid
classDiagram
    direction TB

    class Student {
        +int student_id
        +string name
    }

    class Assignment {
        +int assignment_id
        +string title
        +date deadline
        +float estimated_hours
        +int priority
    }

    class StudyPlan {
        +Student student
        +list~PlanItem~ items
    }

    class PlanItem {
        +Assignment assignment
        +string scheduled_slot
        +float planned_hours
    }

    class PlanningPolicy {
        +session_hours(estimated_hours)
    }

    class Planner {
        +PlanningPolicy policy
        +create_plan(student, assignments, availability)
    }

    class ScheduleValidator {
        +parse_slot(slot)
        +find_conflicts(plan) list~string~
        +is_valid(plan) bool
    }

    class StudyPlanningOrchestrator {
        +Planner planner
        +CalendarPort calendar
        +MemoryStore memory
        +StudyRepository repository
        +ScheduleValidator validator
        +generate_plan(student, assignments)
    }

    class AgentState {
        <<enumeration>>
        IDLE
        OBSERVING
        WAITING_FOR_INPUT
        CALLING_TOOL
        PLANNING
        COMPLETED
        FAILED
    }

    Student "1" --> "0..*" Assignment : owns
    Student "1" --> "0..*" StudyPlan : receives
    StudyPlan "1" *-- "0..*" PlanItem : contains
    PlanItem "0..*" --> "1" Assignment : schedules
    Planner --> PlanningPolicy : uses
    Planner --> StudyPlan : creates
    ScheduleValidator --> StudyPlan : inspects
    StudyPlanningOrchestrator --> Planner : delegates candidate plan
    StudyPlanningOrchestrator --> ScheduleValidator : validates candidate
    StudyPlanningOrchestrator --> AgentState : records workflow state
```

## Reading notes

- `Planner` produces a **candidate** study plan. It does not decide whether the plan is safe to accept.
- `ScheduleValidator` inspects the candidate and returns conflict descriptions. An empty list means no detected conflict.
- `StudyPlanningOrchestrator` is the only component that should accept, reject, persist, or present a plan.
- `ScheduleValidator` is implemented in `agent/schedule_validator.py`. Orchestrator injection of the validator is the agent-reflection integration owned by the `feature/agent-reflection` branch.
