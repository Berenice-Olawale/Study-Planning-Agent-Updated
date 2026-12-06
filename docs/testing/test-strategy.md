# Week 10 Test Strategy

## Scope and purpose


| Level | File | Tests | What is verified |
|---|---|---:|---|
| Unit | `tests/test_planning_policy.py` | 3 | Session duration and input validation |
| Unit | `tests/test_schedule_validator.py` | 7 | Schedule conflicts and slot validation |
| Integration | `tests/test_calendar_integration.py` | 2 | Calendar success and failure |
| System | `tests/test_system_planning.py` | 1 | End-to-end planning and SQLite persistence |
| Acceptance | `tests/test_acceptance_workflows.py` | 4 | Success, missing input, calendar failure, conflict rejection |
| **Total** | | **17** | |


## Isolation and reproducibility

- Unit tests do not use the calendar or database.
- Integration tests use a deterministic fake calendar and captured log output.
- System and acceptance tests create separate temporary SQLite databases.
- Each test is repeatable and does not modify `study_planning_agent.db`.
- Standard library only: `unittest`, `tempfile`, `io`, and `sqlite3`.

## What counts as success?

- All 17 automated test methods pass.
- Conflicting candidate plans reach `Rejected`.
- Rejection reasons are preserved in SQLite.
- Unsafe plans are not saved as successful study plans.
- `python run.py --reset-db` still generates a persisted nonempty plan.
- `--no-assignments` stops in `WaitingForInput` without a calendar call.
- `--calendar-fail` stops in `Failed` with a failed tool trace.
- The two-hour session rule is enforced by the new policy.

## Commands

```powershell
python -m unittest tests.test_planning_policy -v
python -m unittest tests.test_calendar_integration -v
python -m unittest tests.test_system_planning -v
python -m unittest tests.test_acceptance_workflows -v
python -m unittest discover -s tests -v
```

## Limits

These tests use a fake calendar and fixed data. They do not prove real API
availability, probabilistic LLM quality, or performance at scale.

## Automated Test Results

The integrated implementation has been verified with 17 passing automated tests.

Test coverage includes:

- Schedule validation
- Calendar integration
- Planning policies
- Acceptance workflows
- System planning
- Scheduling-conflict rejection
- Reflection persistence

All 17 automated tests passed in the integrated project.
