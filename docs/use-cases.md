# Use Cases

## Actors

- **Student** - primary human actor
- **Calendar Service** - external system used when calendar availability is enabled
- **Team reviewer / tester** - inspects validation and rejection evidence

## Use cases

- **UC-01 Enter assignments**
- **UC-02 Generate weekly plan**
- **UC-03 Review plan and explanation**
- **UC-04 Regenerate plan**
- **UC-05 Read calendar availability**
- **UC-06 Validate candidate schedule**
- **UC-07 Reject unsafe plan**
- **UC-08 Persist request, plan, and reflection**

## Mermaid use-case-style diagram

```mermaid
flowchart LR
    Student["Student"]
    Calendar["Calendar Service"]
    Reviewer["Team reviewer / tester"]

    subgraph SPA["Study Planning Agent"]
        UC1(["UC-01 Enter assignments"])
        UC2(["UC-02 Generate weekly plan"])
        UC3(["UC-03 Review plan and explanation"])
        UC4(["UC-04 Regenerate plan"])
        UC5(["UC-05 Read calendar availability"])
        UC6(["UC-06 Validate candidate schedule"])
        UC7(["UC-07 Reject unsafe plan"])
        UC8(["UC-08 Persist request, plan, and reflection"])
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

## Notes

- Actors are outside the system boundary.
- Use cases are inside the **Study Planning Agent** boundary.
- Use-case names describe goals, not buttons or implementation details.
- Calendar availability is still read-only.
- A generated plan is successful only after UC-06. UC-07 must not complete UC-02 as success.
