# Week 6 Data Model Artefacts

This folder contains the conceptual data model, relational schema, normalization notes, model-to-database mapping, and inspection-query examples for the Study Planning Agent.

- `conceptual-model.md`
- `relational-schema.md`
- `normalization.md`
- `mapping.md`
- `queries.md`

The executable SQL schema is stored in `db/schema.sql`.

For the Safe Scheduling challenge, accepted plans still map to `study_plans` / `plan_items`. Rejected candidates must leave evidence in `planning_requests` and `memory_events` only. See [`docs/challenge/architecture.md`](../challenge/architecture.md).
