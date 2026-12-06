import io
import tempfile
from contextlib import redirect_stdout
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from adapters.fake_calendar import FakeCalendarAdapter
from adapters.logging_calendar import LoggingCalendarDecorator
from adapters.sqlite_database import connect, initialize_database
from adapters.sqlite_memory import SQLiteMemoryStore
from adapters.sqlite_repository import SQLiteStudyRepository
from agent.orchestrator import StudyPlanningOrchestrator
from agent.planner import Planner
from agent.planning_policy import PlanningPolicy
from domain.models import Assignment, Student


@dataclass
class EvaluationResult:
    name: str
    task_success: bool
    behavior_correct: bool
    final_state: str
    tool_status: str
    saved_plan_count: int
    error_category: str


class ConflictingCalendarAdapter(FakeCalendarAdapter):
    """Return overlapping calendar slots to test schedule rejection."""

    def get_availability(self):
        print("ConflictingCalendarAdapter: returning overlapping slots")
        return [
            "Monday 09:00-11:00",
            "Monday 10:00-12:00"
        ]


def build_application(
    database,
    calendar_should_fail=False,
    calendar_adapter=None
):
    initialize_database(database)

    selected_calendar = calendar_adapter or FakeCalendarAdapter(
        should_fail=calendar_should_fail
    )

    calendar = LoggingCalendarDecorator(selected_calendar)

    return StudyPlanningOrchestrator(
        planner=Planner(policy=PlanningPolicy()),
        calendar=calendar,
        memory=SQLiteMemoryStore(database),
        repository=SQLiteStudyRepository(database)
    )


def evaluate_scenario(
    name,
    assignments,
    should_fail,
    expected_state,
    expected_tool,
    expected_saved_plans,
    calendar_adapter=None
):
    with tempfile.TemporaryDirectory() as folder:

        database = Path(folder) / "evaluation.db"

        application = build_application(
            database,
            calendar_should_fail=should_fail,
            calendar_adapter=calendar_adapter
        )

        student = Student(
            student_id=1,
            name="Evaluation Student"
        )

        with redirect_stdout(io.StringIO()):
            plan = application.generate_plan(
                student=student,
                assignments=assignments
            )

        connection = connect(database)

        try:
            state = connection.execute(
                "SELECT status FROM planning_requests "
                "ORDER BY request_id DESC LIMIT 1"
            ).fetchone()[0]

            tool_row = connection.execute(
                "SELECT status FROM tool_calls "
                "ORDER BY tool_call_id DESC LIMIT 1"
            ).fetchone()

            saved_plan_count = connection.execute(
                "SELECT COUNT(*) FROM study_plans"
            ).fetchone()[0]

        finally:
            connection.close()

        tool = tool_row[0] if tool_row is not None else "NOT_CALLED"

        success = (
            len(plan.items) > 0
            and state == "Completed"
            and saved_plan_count > 0
        )

        correct = (
            state == expected_state
            and tool == expected_tool
            and saved_plan_count == expected_saved_plans
        )

        if success:
            error = "none"
        elif state == "WaitingForInput":
            error = "missing_input"
        elif state == "Failed" and tool == "FAILED":
            error = "tool_failure"
        elif state == "Rejected":
            error = "scheduling_conflict"
        else:
            error = "unexpected"

        return EvaluationResult(
            name,
            success,
            correct,
            state,
            tool,
            saved_plan_count,
            error
        )


def main():

    standard = [
        Assignment(
            701, "Standard Planning",
            date(2026, 11, 15), 3.0, 1
        )
    ]

    short = [
        Assignment(
            702, "Short Planning",
            date(2026, 11, 16), 1.0, 1
        )
    ]

    outage = [
        Assignment(
            703, "Tool Failure",
            date(2026, 11, 17), 2.0, 1
        )
    ]

    conflicting = [
        Assignment(
            704, "Math",
            date(2026, 11, 18), 2.0, 1
        ),
        Assignment(
            705, "Physics",
            date(2026, 11, 19), 2.0, 1
        )
    ]

    results = [

        evaluate_scenario(
            "standard_success",
            standard,
            False,
            "Completed",
            "SUCCESS",
            1
        ),

        evaluate_scenario(
            "short_success",
            short,
            False,
            "Completed",
            "SUCCESS",
            1
        ),

        evaluate_scenario(
            "missing_input",
            [],
            False,
            "WaitingForInput",
            "NOT_CALLED",
            0
        ),

        evaluate_scenario(
            "calendar_failure",
            outage,
            True,
            "Failed",
            "FAILED",
            0
        ),

        evaluate_scenario(
            "conflicting_schedule",
            conflicting,
            False,
            "Rejected",
            "SUCCESS",
            0,
            calendar_adapter=ConflictingCalendarAdapter()
        )
    ]

    task_successes = sum(
        result.task_success for result in results
    )

    correct_behaviors = sum(
        result.behavior_correct for result in results
    )

    feasible_cases = results[:2]

    reliable_successes = sum(
        result.task_success for result in feasible_cases
    )

    error_categories = (
        "missing_input",
        "tool_failure",
        "scheduling_conflict",
        "unexpected"
    )

    error_counts = {
        key: sum(
            result.error_category == key
            for result in results
        )
        for key in error_categories
    }

    traces_correct = all(
        result.behavior_correct for result in results
    )

    print("AGENT EVALUATION REPORT")

    for result in results:
        print(
            f"SCENARIO -> {result.name}: "
            f"task_success={result.task_success}, "
            f"behavior_correct={result.behavior_correct}, "
            f"state={result.final_state}, "
            f"tool={result.tool_status}, "
            f"saved_plans={result.saved_plan_count}, "
            f"error={result.error_category}"
        )

    print(
        f"TASK SUCCESS RATE -> "
        f"{task_successes}/{len(results)} = "
        f"{task_successes / len(results) * 100:.1f}%"
    )

    print(
        f"CONTROLLED BEHAVIOR RATE -> "
        f"{correct_behaviors}/{len(results)} = "
        f"{correct_behaviors / len(results) * 100:.1f}%"
    )

    print(
        f"GOAL COMPLETION RELIABILITY -> "
        f"{reliable_successes}/{len(feasible_cases)} = "
        f"{reliable_successes / len(feasible_cases) * 100:.1f}%"
    )

    print(
        "ERROR ANALYSIS -> "
        + ", ".join(
            f"{key}={error_counts[key]}"
            for key in error_categories
        )
    )

    label = "matched" if traces_correct else "DID NOT MATCH"

    print(
        "TRACE INSPECTION -> final task states, "
        "tool-call outcomes, and saved-plan counts "
        f"{label} all five expected scenarios"
    )


if __name__ == "__main__":
    main()