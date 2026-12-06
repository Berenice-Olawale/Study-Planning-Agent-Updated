# State Machine Diagram

Agent states remain those defined in `agent/states.py`. Unsafe schedules use the existing `Failed` terminal state rather than being marked `Completed`.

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
    Planning --> Failed: ScheduleValidator reports conflicts
    Planning --> Completed: validator reports no conflicts

    Failed --> [*]: report failure and keep reflection evidence
    Completed --> [*]: return accepted plan
```

## State meanings for this challenge

| State | Meaning |
|---|---|
| `Observing` | Required assignment input is being checked |
| `WaitingForInput` | The agent refuses to invent missing assignments |
| `CallingCalendarTool` | Availability is requested through `CalendarPort` |
| `Planning` | A candidate plan is created and then validated |
| `Completed` | Only a **validated** plan may reach this state |
| `Failed` | Calendar failure, empty availability, or scheduling conflict |

A rejected plan is a controlled failure. It is not a successful goal completion.
