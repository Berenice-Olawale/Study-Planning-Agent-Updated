# Safe Scheduling and Conflict Detection

## 1. Overview

**Contributor:** Berenice Olawale

**Feature branch:** feature/safe-scheduling

**Project:** Study Planning Agent

This feature improves the safety and reliability of the

Study Planning Agent by introducing a dedicated scheduling

validation component and handling empty calendar availability.

## 2. Problem Identification

The original planner uses the following expression to

allocate calendar slots:

`availability[index % len(availability)]`

When the number of assignments exceeds the number of

available calendar slots, the same slot may be assigned

to multiple assignments.

This can produce duplicate or overlapping study sessions.

Additionally, an empty availability list may cause a

division-by-zero error when assignments exist.

## 3. Requirements

The scheduling component should:

- Detect duplicate study sessions.

- Detect partially overlapping sessions.

- Detect fully contained sessions.

- Allow adjacent study sessions.

- Allow sessions on different days.

- Identify invalid time ranges.

- Handle empty calendar availability explicitly.

- Provide meaningful conflict descriptions.

- Preserve existing tested functionality.

## 4. Implementation

### ScheduleValidator

A new component was introduced in:

`agent/schedule_validator.py`

The class contains three methods:

| Method | Responsibility |

|---|---|

| parse_slot() | Parse and validate calendar slots |

| find_conflicts() | Identify scheduling conflicts |

| is_valid() | Return the validation status |

The validator returns a list of conflict descriptions.

An empty list indicates that no conflicts were detected.

### Conflict Detection Algorithm

Two sessions on the same day overlap when:

`start1 < end2 and start2 < end1`

Strict comparisons allow adjacent sessions without

incorrectly identifying them as overlapping.

Every pair of valid study sessions is compared.

The time complexity is O(n²), and the additional space

complexity is O(n + k), where k is the number of

reported conflicts.

This approach is suitable for the current small study plans.

### Empty Calendar Availability

The planner was updated in:

`agent/planner.py`

When assignments exist but no calendar slots are

available, the planner raises a ValueError with the

following message:

`No calendar availability for scheduling.`

The orchestrator must handle this exception as a

controlled failure.

## 5. Component Workflow

```mermaid

flowchart TD

    A[Receive candidate study plan] --> B[Parse calendar slots]

    B --> C[Record invalid slots]

    C --> D[Compare valid session pairs]

    D --> E{Conflicts detected?}

    E -->|Yes| F[Return conflict descriptions]

    E -->|No| G[Return empty conflict list]

    F --> H[Orchestrator handles rejection]

    G --> I[Orchestrator may accept plan]

```

The orchestrator integration is a separate team

contribution.

## 6. Software Engineering Principles

### Single Responsibility Principle

The planner generates candidate study plans.

The ScheduleValidator checks scheduling conflicts.

The orchestrator coordinates the application workflow.

The repository manages persistence.

Separating these responsibilities improves maintainability,

testability and readability.

### Separation of Concerns

The validator does not directly access the database

or external calendar services.

It operates on existing domain objects, allowing

independent verification.

### Reusability

The validator can be used by the orchestrator,

automated tests and agent evaluation scripts.

## 7. Verification Results

The implementation was independently verified using:

`python verify_scheduler.py`

| Scenario | Expected | Actual |

|---|---|---|

| Valid schedule | Accepted | Accepted |

| Duplicate slots | Rejected | Rejected |

| Partial overlap | Rejected | Rejected |

| Contained session | Rejected | Rejected |

| Adjacent sessions | Accepted | Accepted |

| Invalid time range | Rejected | Rejected |

| Separate sessions | Accepted | Accepted |

| Empty availability | ValueError | ValueError |

All eight manually inspected verification scenarios

produced the expected results.

## 8. Regression Testing

Command:

`python -m unittest discover -s tests -v`

| Metric | Before changes | After changes |

|---|---|---|

| Original tests | 9 | 9 |

| Passed | 9 | 9 |

| Failed | 0 | 0 |

| Execution time | 0.208s | 0.238s |

The original automated test suite continued to pass

after the implementation.

The independent verification script is supplementary

evidence and does not replace formal automated tests.

## 9. Requirements Traceability

| Requirement | Implementation | Evidence |

|---|---|---|

| Duplicate detection | find_conflicts() | Duplicate scenario |

| Overlap detection | find_conflicts() | Partial overlap scenario |

| Contained intervals | find_conflicts() | Contained scenario |

| Adjacent intervals | find_conflicts() | Adjacent scenario |

| Invalid time ranges | parse_slot() | Invalid range scenario |

| Empty calendar | Planner.create_plan() | Empty availability scenario |

| Regression safety | Automated test suite | 17 passing tests, including all 9 original tests |

## 10. Integrated Scheduling Workflow

The orchestrator calls `ScheduleValidator.find_conflicts()` before accepting or persisting a candidate study plan.

A non-empty conflict list results in the `Rejected` state. Rejection reasons are recorded in SQLite, and the unsafe plan is not persisted as a successful result.

Empty calendar availability raises a `ValueError`, which the orchestrator handles by recording the planning error and transitioning to `Failed`.

The integrated implementation is verified by 17 automated tests.

## 11. Limitations and Future Improvements

The current implementation:

- Uses pairwise conflict detection.

- Assumes same-day time intervals.

- Does not support overnight sessions.

- Treats the entire assigned calendar slot as occupied.

- Does not automatically reschedule conflicting sessions.

- Does not verify every possible scheduling constraint.

Future improvements could include:

- Automatic conflict resolution.

- Alternative slot recommendations.

- Date-aware scheduling.

- More efficient conflict detection for larger plans.

## 12. Conclusion

The new scheduling validation component provides

a foundation for safer study planning.

It detects conflicting sessions, returns meaningful

conflict descriptions and handles empty calendar

availability explicitly.

Independent verification produced the expected results

in all eight scenarios, while all nine original

automated tests continued to pass.

Application-level scheduling safety is implemented through the integrated agent reflection and persistence workflow.
 