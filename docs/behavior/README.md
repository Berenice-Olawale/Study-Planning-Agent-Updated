# Behavioral Models

These three views describe the same `generate_plan()` use case after safe scheduling was added.

| File | View |
|---|---|
| [activity-diagram.md](activity-diagram.md) | Actions, validation decision, success and rejection paths |
| [state-machine-diagram.md](state-machine-diagram.md) | `AgentState` transitions, including Failed on unsafe plans |
| [sequence-diagram.md](sequence-diagram.md) | Messages among orchestrator, planner, validator, ports, and SQLite |

Unsafe candidates must not be presented or stored as successful plans. Rejection reasons belong in agent memory and request state.
