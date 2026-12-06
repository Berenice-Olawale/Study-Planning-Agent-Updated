# Sequence Diagram

Messages between the composition root, orchestrator, planner, validator, calendar port, and SQLite-backed persistence.

```mermaid
sequenceDiagram
    actor Student
    participant UI as run.py
    participant Orch as StudyPlanningOrchestrator
    participant Cal as CalendarPort
    participant Planner as Planner
    participant Validator as ScheduleValidator
    participant Repo as StudyRepository
    participant Memory as MemoryStore

    Student->>UI: Generate weekly plan
    UI->>Orch: generate_plan(student, assignments)
    Orch->>Repo: save_student / save_assignments / create_request
    Orch->>Memory: append Observing

    alt assignments missing
        Orch->>Repo: update_request_state WaitingForInput
        Orch-->>UI: empty StudyPlan
        UI-->>Student: Please enter at least one assignment
    else assignments available
        Orch->>Cal: get_availability()
        alt calendar failure
            Cal--xOrch: CalendarUnavailableError
            Orch->>Repo: log_tool_call FAILED
            Orch->>Repo: update_request_state Failed
            Orch-->>UI: empty StudyPlan
            UI-->>Student: Calendar service unavailable
        else calendar success
            Cal-->>Orch: availability slots
            Orch->>Repo: log_tool_call SUCCESS
            Orch->>Planner: create_plan(student, assignments, availability)
            alt no calendar availability
                Planner--xOrch: ValueError
                Orch->>Memory: append rejection reason
                Orch->>Repo: update_request_state Failed
                Orch-->>UI: empty StudyPlan
            else candidate plan created
                Planner-->>Orch: candidate StudyPlan
                Orch->>Validator: find_conflicts(plan)
                alt conflicts found
                    Validator-->>Orch: list of conflict strings
                    Orch->>Memory: append rejection reasons
                    Orch->>Repo: update_request_state Failed
                    Note over Orch,Repo: Do not call save_plan for an unsafe candidate
                    Orch-->>UI: empty StudyPlan / failure result
                    UI-->>Student: Plan rejected because of scheduling conflicts
                else no conflicts
                    Validator-->>Orch: empty list
                    Orch->>Repo: save_plan(plan)
                    Orch->>Memory: append plan generated
                    Orch->>Repo: update_request_state Completed
                    Orch-->>UI: accepted StudyPlan
                    UI-->>Student: Generated plan
                end
            end
        end
    end
```

`ScheduleValidator` is already available for this call. The orchestrator must perform the rejection and SQLite reflection steps before a candidate can be treated as successful.
