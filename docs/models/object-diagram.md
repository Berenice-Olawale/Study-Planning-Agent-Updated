# Object Diagram

This snapshot uses the same student and assignment identifiers as `run.py`. It shows one valid candidate plan after calendar slots have been assigned.

```mermaid
flowchart LR
    student1["student1 : Student<br/>student_id = 1<br/>name = Alex Student"]
    a101["assignment101 : Assignment<br/>title = Unit and Integration Testing<br/>priority = 1"]
    a102["assignment102 : Assignment<br/>title = AI Agent Evaluation<br/>priority = 2"]
    plan["plan : StudyPlan"]
    item1["item1 : PlanItem<br/>Monday 09:00-11:00<br/>2.0 h"]
    item2["item2 : PlanItem<br/>Monday 13:00-15:00<br/>1.5 h"]
    validator["validator : ScheduleValidator"]
    conflicts["conflicts : list<br/>empty"]

    student1 --> a101
    student1 --> a102
    student1 --> plan
    plan --> item1
    plan --> item2
    item1 --> a101
    item2 --> a102
    validator --> plan
    validator --> conflicts
```

Adjacent or different-day slots are valid. Duplicate, overlapping, contained, or invalid slots would produce a non-empty conflict list, and that candidate must not be saved as a successful `StudyPlan`.
