
# Sequence Diagram

The sequence diagram represents the final integrated Study Planning Agent workflow, including safe scheduling, agent reflection, and SQLite persistence.

```mermaid
sequenceDiagram
    actor Student
    participant UI as run.py
    participant Orch as StudyPlanningOrchestrator
    participant Cal as CalendarPort
    participant Planner
    participant Validator as ScheduleValidator
    participant Repo as StudyRepository
    participant Memory as MemoryStore

    Student->>UI: Generate weekly plan
    UI->>Orch: generate_plan(student, assignments)
    Orch->>Repo: Persist student and assignments
    Orch->>Repo: create_request(student_id)
    Repo-->>Orch: request_id

    alt Missing assignments
        Orch->>Repo: Update state to WaitingForInput
        Orch-->>UI: Return empty plan

    else Assignments available
        Orch->>Cal: get_availability()

        alt Calendar failure
            Cal--xOrch: CalendarUnavailableError
            Orch->>Repo: Log failed calendar call
            Orch->>Memory: Record failure reason
            Orch->>Repo: Update state to Failed
            Orch-->>UI: Return empty plan

        else Calendar success
            Cal-->>Orch: Availability slots
            Orch->>Repo: Log successful calendar call
            Orch->>Planner: create_plan()

            alt Empty calendar availability
                Planner--xOrch: ValueError
                Orch->>Memory: Record planning error
                Orch->>Repo: Update state to Failed
                Orch-->>UI: Return empty plan

            else Candidate plan generated
                Planner-->>Orch: Candidate StudyPlan
                Orch->>Validator: find_conflicts(plan)

                alt Scheduling conflicts detected
                    Validator-->>Orch: Conflict reasons
                    Orch->>Memory: Record rejection reasons
                    Orch->>Repo: Update state to Rejected
                    Note over Orch,Repo: Unsafe plan is not saved
                    Orch-->>UI: Return empty plan

                else No conflicts
                    Validator-->>Orch: Empty conflict list
                    Orch->>Repo: save_plan(plan)
                    Orch->>Memory: Record successful planning
                    Orch->>Repo: Update state to Completed
                    Orch-->>UI: Return validated StudyPlan
                end
            end
        end
    end
```

## Integrated Workflow

- Every planning request is recorded in SQLite.
- Successful and failed calendar calls are logged.
- Candidate study plans are validated before persistence.
- Scheduling conflicts result in the `Rejected` state.
- Calendar failures and planning errors result in the `Failed` state.
- Missing assignments result in the `WaitingForInput` state.
- Only validated study plans are saved successfully.
- Rejected plans preserve their conflict reasons in SQLite.
- The integrated implementation is covered by 17 automated tests.
