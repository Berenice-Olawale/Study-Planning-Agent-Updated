# Use Case Diagram

The following use-case diagram shows student goals, calendar integration, and the new safe-scheduling boundary.

```mermaid
flowchart LR
    Student["Student"]
    Calendar["Calendar Service"]
    Reviewer["Team reviewer / tester"]

    subgraph SPA["Study Planning Agent"]
        UC1(["Enter assignments"])
        UC2(["Generate weekly plan"])
        UC3(["Review plan and explanation"])
        UC4(["Regenerate plan"])
        UC5(["Read calendar availability"])
        UC6(["Validate candidate schedule"])
        UC7(["Reject unsafe plan"])
        UC8(["Persist request, plan, and reflection"])
    end

    Student --- UC1
    Student --- UC2
    Student --- UC3
    Student --- UC4
    Reviewer --- UC6
    Reviewer --- UC7

    Calendar --- UC5
    UC2 --> UC5
    UC2 --> UC6
    UC6 --> UC7
    UC2 --> UC8
    UC7 --> UC8
```

A generated plan is accepted only after schedule validation. Unsafe candidates are rejected, and the request outcome is preserved in SQLite rather than presented as a successful plan.
