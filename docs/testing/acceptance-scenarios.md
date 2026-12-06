# Week 10 - Acceptance Scenarios

## AC-01 - Valid assignments

**Given** a student with a valid assignment and a working calendar adapter,
**When** the student requests a study plan,
**Then** the request reaches `Completed`, a nonempty plan is returned,
and the shorter 1.5-hour estimate is preserved.

Evidence: `test_given_valid_assignment_when_plan_requested_then_plan_completes`.

## AC-02 - Missing assignments

**Given** a student supplies no assignments,
**When** the student requests a study plan,
**Then** the agent enters `WaitingForInput`, returns no plan items,
and does not call the calendar tool.

Evidence: `test_given_no_assignments_when_plan_requested_then_agent_waits_for_input`.

## AC-03 - Calendar unavailable

**Given** valid input and an unavailable calendar adapter,
**When** the student requests a study plan,
**Then** the agent enters `Failed`, returns no misleading plan,
and persists one failed tool-call trace.

Evidence: `test_given_calendar_outage_when_plan_requested_then_failure_is_controlled`.

## AC-04 - Conflicting candidate plan

**Given** a candidate study plan with duplicate or overlapping slots,
**When** `ScheduleValidator.find_conflicts()` runs,
**Then** the conflict list is not empty and `is_valid()` is false.

The integrated orchestrator reaches `Rejected`, does not save a successful study plan, and preserves conflict reasons in SQLite.

Evidence: the automated acceptance test verifies conflict rejection and reflection persistence.

## AC-05 - Adjacent or different-day sessions

**Given** two sessions that only touch at an endpoint, or that occur on different days,
**When** the validator inspects the plan,
**Then** no conflict is reported.

Evidence: `verify_scheduler.py` adjacent and separate-day scenarios and automated schedule validator tests.

## AC-06 - Empty calendar availability

**Given** at least one assignment and an empty availability list,
**When** `Planner.create_plan()` is called,
**Then** it raises `ValueError` with `No calendar availability for scheduling.`

The integrated orchestrator reaches `Failed` without saving a successful study plan.

## Interpretation

All four automated acceptance tests pass, even though
three scenarios deliberately do not complete the requested goal.

Missing input, calendar failure, and scheduling-conflict
rejection represent controlled agent behavior.

Passing means the observed behavior matches the expected
specification, not that every request succeeds.
