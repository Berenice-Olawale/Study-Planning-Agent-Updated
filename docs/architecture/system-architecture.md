# System Architecture

## Selected style

The project uses a **layered architecture** with **ports and adapters** at external boundaries. Safe scheduling adds a dedicated validation component inside the application layer. It does not sit in the SQLite adapter or the calendar provider.

```mermaid
flowchart LR
    subgraph PRESENTATION["Presentation"]
        CLI["run.py / evaluate_agent.py"]
    end

    subgraph APPLICATION["Application / Agent"]
        ORCH["StudyPlanningOrchestrator"]
        PLANNER["Planner"]
        POLICY["PlanningPolicy"]
        VALIDATOR["ScheduleValidator"]
        STATES["AgentState"]
    end

    subgraph DOMAIN["Domain"]
        STUDENT["Student"]
        ASSIGNMENT["Assignment"]
        PLANITEM["PlanItem"]
        STUDYPLAN["StudyPlan"]
    end

    subgraph PORTS["Ports / Contracts"]
        CALPORT["CalendarPort"]
        MEMPORT["MemoryStore"]
        REPOPORT["StudyRepository"]
    end

    subgraph ADAPTERS["Adapters / Infrastructure"]
        FACTORY["CalendarAdapterFactory"]
        CALADAPTER["FakeCalendarAdapter"]
        LOGCAL["LoggingCalendarDecorator"]
        SQLITE_REPO["SQLiteStudyRepository"]
        SQLITE_MEM["SQLiteMemoryStore"]
    end

    CLI --> ORCH
    CLI --> FACTORY
    FACTORY --> CALADAPTER
    CALADAPTER --> LOGCAL
    CLI --> LOGCAL
    ORCH --> PLANNER
    ORCH --> VALIDATOR
    ORCH --> STATES
    ORCH --> CALPORT
    ORCH --> MEMPORT
    ORCH --> REPOPORT
    PLANNER --> POLICY
    PLANNER --> STUDYPLAN
    VALIDATOR --> STUDYPLAN
    LOGCAL -. implements .-> CALPORT
    SQLITE_MEM -. implements .-> MEMPORT
    SQLITE_REPO -. implements .-> REPOPORT
```

## Dependency rule

The core application depends on abstractions (`CalendarPort`, `MemoryStore`, `StudyRepository`) and on small domain types. Concrete adapters depend on those abstractions. `ScheduleValidator` depends only on `StudyPlan` / `PlanItem`. It does not import SQLite, the calendar factory, or the orchestrator.

## Responsibility split for this challenge

| Component | Does | Does not |
|---|---|---|
| `Planner` | Create a candidate schedule; raise `ValueError` when assignments exist but availability is empty | Decide whether the candidate is safe |
| `ScheduleValidator` | Detect duplicates, overlaps, contained sessions, and invalid ranges | Persist data or print user results |
| `StudyPlanningOrchestrator` | Call planner and validator; reject unsafe plans; persist outcomes | Contain overlap arithmetic |
| `StudyRepository` / `MemoryStore` | Store requests, accepted plans, memory, and tool traces | Invent scheduling rules |
