
# Activity Diagram

The activity diagram represents the integrated
safe scheduling and agent reflection workflow.

```mermaid
flowchart TD
    Start([Start]) --> Request[Student requests weekly plan]
    Request --> Persist[Persist student and assignments]
    Persist --> Observe[Observe assignments]
    Observe --> HasAssignments{Assignments available?}

    HasAssignments -- No --> Wait[WaitingForInput]
    Wait --> Empty([Return empty plan])

    HasAssignments -- Yes --> Tool[Call CalendarPort]
    Tool --> ToolOK{Calendar call successful?}

    ToolOK -- No --> LogFailure[Record failure reason]
    LogFailure --> Failed([Failed])

    ToolOK -- Yes --> Plan[Planner.create_plan]
    Plan --> Availability{Calendar slots available?}

    Availability -- No --> PlanningError[Record ValueError]
    PlanningError --> Failed

    Availability -- Yes --> Validate[ScheduleValidator.find_conflicts]
    Validate --> Conflicts{Conflicts detected?}

    Conflicts -- Yes --> Reflect[Record rejection reasons in SQLite]
    Reflect --> Reject[Move to Rejected]
    Reject --> Rejected([Return empty plan])

    Conflicts -- No --> Save[Save validated StudyPlan]
    Save --> Completed[Move to Completed]
    Completed --> Done([Return accepted plan])
```

Validation is performed before saving the study plan.
Unsafe candidate plans are rejected, and their conflict
reasons are preserved in SQLite.
