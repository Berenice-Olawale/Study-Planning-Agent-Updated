# Database Diagram

This ER diagram matches `db/schema.sql`. Business data, request state, agent memory, and tool traces are stored together so a rejected plan can still leave an auditable record.

```mermaid
erDiagram
    STUDENTS ||--o{ ASSIGNMENTS : owns
    STUDENTS ||--o{ STUDY_PLANS : receives
    STUDENTS ||--o{ PLANNING_REQUESTS : submits
    STUDY_PLANS ||--o{ PLAN_ITEMS : contains
    ASSIGNMENTS ||--o{ PLAN_ITEMS : scheduled_as
    PLANNING_REQUESTS ||--o{ MEMORY_EVENTS : records
    PLANNING_REQUESTS ||--o{ TOOL_CALLS : logs

    STUDENTS {
        INTEGER student_id PK
        TEXT name
    }

    ASSIGNMENTS {
        INTEGER assignment_id PK
        INTEGER student_id FK
        TEXT title
        TEXT deadline
        REAL estimated_hours
        INTEGER priority
    }

    PLANNING_REQUESTS {
        INTEGER request_id PK
        INTEGER student_id FK
        TEXT status
        TEXT created_at
        TEXT updated_at
    }

    STUDY_PLANS {
        INTEGER plan_id PK
        INTEGER student_id FK
        TEXT created_at
    }

    PLAN_ITEMS {
        INTEGER plan_item_id PK
        INTEGER plan_id FK
        INTEGER assignment_id FK
        TEXT scheduled_slot
        REAL planned_hours
    }

    MEMORY_EVENTS {
        INTEGER memory_event_id PK
        INTEGER request_id FK
        TEXT event_type
        TEXT message
        TEXT created_at
    }

    TOOL_CALLS {
        INTEGER tool_call_id PK
        INTEGER request_id FK
        TEXT tool_name
        TEXT status
        TEXT details
        TEXT created_at
    }
```

## Persistence rule for this challenge

| Outcome | `planning_requests.status` | `study_plans` / `plan_items` | Reflection evidence |
|---|---|---|---|
| Successful valid plan | `Completed` | Saved | Memory event that a plan was generated |
| Missing assignments | `WaitingForInput` | Not saved as a successful plan | Clarification message |
| Calendar unavailable | `Failed` | Not saved as a successful plan | `tool_calls.status = FAILED` |
| Empty calendar | `Failed` | Not saved as a successful plan | Planning error in `memory_events` |
| Scheduling conflict | `Rejected` | Not saved as a successful plan | Rejection reasons in `memory_events` |
Unsafe candidates remain inspectable through request status and memory events. They must not appear as completed study plans.
