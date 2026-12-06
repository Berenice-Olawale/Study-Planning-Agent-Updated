
# State Machine Diagram

The state machine represents the final integrated
Study Planning Agent workflow.

```mermaid
stateDiagram-v2
    [*] --> Idle

    Idle --> Observing: generate_plan()

    Observing --> WaitingForInput: no assignments
    WaitingForInput --> [*]: return empty plan

    Observing --> CallingCalendarTool: assignments available

    CallingCalendarTool --> Failed: calendar error
    CallingCalendarTool --> Planning: availability received

    Planning --> Failed: empty calendar ValueError
    Planning --> Rejected: scheduling conflicts detected
    Planning --> Completed: validation successful

    Failed --> [*]: report failure
    Rejected --> [*]: preserve rejection reasons
    Completed --> [*]: return accepted plan
```

## State descriptions

| State | Description |
|---|---|
| Idle | Agent waits for a planning request. |
| Observing | Agent checks the input assignments. |
| WaitingForInput | Required assignments are missing. |
| CallingCalendarTool | Agent requests calendar availability. |
| Planning | Agent generates and validates a candidate plan. |
| Rejected | Scheduling conflicts or invalid slots are detected. |
| Failed | Calendar or planning errors occur. |
| Completed | A validated study plan is saved successfully. |

Rejected plans are not saved as successful study plans.
Rejection reasons are preserved in SQLite memory events.
