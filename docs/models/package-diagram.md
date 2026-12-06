# Package Diagram

The package diagram shows the current repository layout and allowed dependency direction.

```mermaid
flowchart TB
    subgraph Presentation["Presentation / composition root"]
        RUN["run.py"]
        EVAL["evaluate_agent.py"]
        VERIFY["verify_scheduler.py"]
        TESTS["tests/"]
    end

    subgraph Agent["agent/"]
        ORCH["orchestrator.py"]
        PLANNER["planner.py"]
        POLICY["planning_policy.py"]
        VALIDATOR["schedule_validator.py"]
        STATES["states.py"]
    end

    subgraph Domain["domain/"]
        MODELS["models.py"]
    end

    subgraph Ports["ports/"]
        CAL["calendar_port.py"]
        MEM["memory_store.py"]
        REPO["study_repository.py"]
    end

    subgraph Adapters["adapters/"]
        FAKE["fake_calendar.py"]
        LOG["logging_calendar.py"]
        SQLITE_REPO["sqlite_repository.py"]
        SQLITE_MEM["sqlite_memory.py"]
        SQLITE_DB["sqlite_database.py"]
    end

    subgraph Factories["factories/"]
        FACTORY["calendar_factory.py"]
    end

    RUN --> ORCH
    RUN --> FACTORY
    RUN --> LOG
    EVAL --> ORCH
    TESTS --> VALIDATOR
    TESTS --> PLANNER
    VERIFY --> VALIDATOR
    VERIFY --> PLANNER

    ORCH --> PLANNER
    ORCH --> VALIDATOR
    ORCH --> STATES
    ORCH --> CAL
    ORCH --> MEM
    ORCH --> REPO
    PLANNER --> POLICY
    PLANNER --> MODELS
    VALIDATOR --> MODELS

    FACTORY --> FAKE
    LOG --> CAL
    FAKE --> CAL
    SQLITE_REPO --> REPO
    SQLITE_MEM --> MEM
```

The application core depends on ports and domain types. Concrete calendar, memory, and SQLite adapters implement those ports. Tests and verification scripts may use `ScheduleValidator` directly without going through the orchestrator.
