# Safe Scheduling and Agent Reflection Challenge

**Course:** Software Engineering and AI Agent Fundamentals  
**Assignment:** Safe Scheduling and Agent Reflection Challenge (30 points)  
**Repository:** [Study-Planning-Agent-Updated](https://github.com/Berenice-Olawale/Study-Planning-Agent-Updated)  
**Documentation owner:** Ayana (`feature/architecture-documentation`)

This folder is the architecture and process pack for the challenge. Implementation details for conflict detection are in [`docs/safe-scheduling.md`](../safe-scheduling.md).

## Contents

| Document | Purpose |
|---|---|
| [architecture.md](architecture.md) | Target architecture, component map, and integration contract |
| [solid-and-patterns.md](solid-and-patterns.md) | SOLID review and design patterns used in this increment |
| [requirements-traceability.md](requirements-traceability.md) | Requirements to code, tests, diagrams, and owners |
| [sprint-and-process.md](sprint-and-process.md) | Sprint backlog, Definition of Done, Git workflow, and timeline |

## Related Mermaid sources

- Structural views: [`docs/models/`](../models/README.md)
- Behavioural views: [`docs/behavior/`](../behavior/README.md)
- Architecture views: [`docs/architecture/`](../architecture/README.md)

## Team branches

| Person | Focus | Branch |
|---|---|---|
| Berenice | Safe scheduling and core validation | `feature/safe-scheduling` |
| Miriam | Agent reflection and SQLite persistence | `feature/agent-reflection` |
| David | Automated tests and agent evaluation | `feature/testing-evaluation` |
| Ayana | Architecture, Mermaid diagrams, documentation | `feature/architecture-documentation` |

Do not push directly to `main`. Integrate through Pull Requests.

## Presentation notes for Ayana

- Structural diagrams live in `docs/models/`.
- Behavioural diagrams live in `docs/behavior/`.
- SOLID and patterns: `solid-and-patterns.md` plus Week 9 Factory/Adapter/Decorator.
- Traceability: `requirements-traceability.md` (`CH-01` to `CH-16`).
- Sprint, DoD, GitHub workflow: `sprint-and-process.md`.
- Berenice implemented the validator; Miriam and David still integrate reflection and tests. The diagrams describe the target workflow the team must finish.
