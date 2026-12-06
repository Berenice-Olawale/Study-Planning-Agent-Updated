# Activity Diagram

This activity view is the generate-plan workflow including candidate validation and rejection.

```mermaid
flowchart TD
    Start([Start]) --> Request[Student requests weekly plan]
    Request --> PersistStudent[Persist student, assignments, and planning request]
    PersistStudent --> Observe[Observe assignments]
    Observe --> HasAssignments{Assignments available?}

    HasAssignments -- No --> Wait[Move to WaitingForInput]
    Wait --> EmptyPlan([Return empty plan])

    HasAssignments -- Yes --> Tool[Call CalendarPort]
    Tool --> ToolOK{Calendar call successful?}

    ToolOK -- No --> ToolFail[Log failed tool call]
    ToolFail --> Failed([Failed: preserve input, return empty plan])

    ToolOK -- Yes --> Plan[Planner.create_plan]
    Plan --> EmptyCal{Empty availability with assignments?}
    EmptyCal -- Yes --> EmptyFail[Catch ValueError: No calendar availability for scheduling]
    EmptyFail --> RejectEmpty[Move to Failed, record reason, do not save successful plan]
    RejectEmpty --> FailedEmpty([Failed])

    EmptyCal -- No --> Validate[ScheduleValidator.find_conflicts]
    Validate --> Conflicts{Conflict list empty?}

    Conflicts -- No --> Reject[Move to Failed]
    Reject --> Reflect[Store rejection reasons in memory / SQLite]
    Reflect --> NoSave[Do not save candidate as a successful study plan]
    NoSave --> FailedConflict([Failed])

    Conflicts -- Yes --> Save[Save StudyPlan and PlanItems]
    Save --> Complete[Move to Completed]
    Complete --> Done([Return accepted StudyPlan])
```

Validation happens after a candidate exists and before success persistence. The validator reports conflicts; the orchestrator owns rejection, reflection, and the user-visible result.
