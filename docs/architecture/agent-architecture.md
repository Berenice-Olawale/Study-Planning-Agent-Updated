# Agent Architecture

```mermaid
flowchart TD
    GOAL["Goal: generate a safe weekly study plan"] --> ORCH["Orchestrator"]
    ORCH --> OBSERVE["Observe assignments"]
    OBSERVE --> INPUT{"Assignments available?"}
    INPUT -- No --> WAIT["Wait for input"]
    INPUT -- Yes --> TOOL["Call CalendarPort"]
    TOOL --> TOOLRESULT{"Tool succeeded?"}
    TOOLRESULT -- No --> FAIL["Controlled failure + tool trace"]
    TOOLRESULT -- Yes --> PLAN["Delegate to Planner"]
    PLAN --> EMPTY{"Availability empty?"}
    EMPTY -- Yes --> REJECT1["Failed: record empty-calendar reason"]
    EMPTY -- No --> VALIDATE["ScheduleValidator.find_conflicts"]
    VALIDATE --> SAFE{"Conflict list empty?"}
    SAFE -- No --> REJECT2["Failed: record conflict reasons"]
    SAFE -- Yes --> SAVE["Persist StudyPlan"]
    SAVE --> MEMORY["Store success event via MemoryStore"]
    MEMORY --> DONE["Return accepted StudyPlan"]
    REJECT1 --> REFLECT["Preserve request state and reason in SQLite"]
    REJECT2 --> REFLECT
    FAIL --> REFLECT
    REFLECT --> EMPTYRESULT["Return empty plan, not a successful schedule"]
```

## Agent responsibilities

- **Orchestrator:** controls the workflow, calls tools, accepts or rejects a candidate, and coordinates persistence.
- **Planner:** contains deterministic scheduling of assignments onto calendar slots.
- **ScheduleValidator:** inspects a candidate plan and returns human-readable conflict descriptions.
- **PlanningPolicy:** isolates the two-hour session-length rule.
- **Tool port:** defines calendar availability without provider details.
- **Memory and repository ports:** store events, request state, tool traces, and accepted plans.
- **Adapters:** implement SQLite and the fake calendar without becoming core policy.

## Reflection rule

Rejected plans must remain visible as failed requests with stored reasons. They must not be written to `study_plans` / `plan_items` as successful results, and they must not be printed as accepted `PLAN ->` lines.
