from datetime import date

from domain.models import Student, Assignment, PlanItem, StudyPlan

from agent.schedule_validator import ScheduleValidator

validator = ScheduleValidator()

student = Student(1, "Test Student")

assignment1 = Assignment(

    1, "Software Engineering", date(2026, 12, 10), 2.0, 1

)

assignment2 = Assignment(

    2, "Cloud Computing", date(2026, 12, 11), 2.0, 2

)

scenarios = [

    (

        "Valid schedule",

        "Monday 10:00-12:00",

        "Tuesday 10:00-12:00"

    ),

    (

        "Duplicate slots",

        "Monday 10:00-12:00",

        "Monday 10:00-12:00"

    ),

    (

        "Partially overlapping slots",

        "Monday 10:00-12:00",

        "Monday 11:00-13:00"

    ),

    (

        "Contained session",

        "Monday 10:00-14:00",

        "Monday 11:00-12:00"

    ),

    (

        "Adjacent sessions",

        "Monday 10:00-12:00",

        "Monday 12:00-14:00"

    ),

    (

        "Invalid time range",

        "Monday 14:00-10:00",

        "Tuesday 10:00-12:00"

    ),

    (

        "Separate sessions on the same day",

        "Monday 08:00-10:00",

        "Monday 12:00-14:00"

    )

]

for name, slot1, slot2 in scenarios:

    plan = StudyPlan(

        student=student,

        items=[

            PlanItem(assignment1, slot1, 2.0),

            PlanItem(assignment2, slot2, 2.0)

        ]

    )

    conflicts = validator.find_conflicts(plan)

    print("-" * 60)

    print(f"Scenario: {name}")

    print(f"Slot 1: {slot1}")

    print(f"Slot 2: {slot2}")

    if conflicts:

        print("Result: REJECTED")

        for conflict in conflicts:

            print(f"Reason: {conflict}")

    else:

        print("Result: ACCEPTED")

print("-" * 60)

print("Verification completed.")
from agent.planner import Planner
print("-" * 60)
print("Scenario: Empty calendar availability")
planner = Planner()
try:
   planner.create_plan(
       student=student,
       assignments=[assignment1, assignment2],
       availability=[]
   )
   print("FAIL: Empty availability was accepted.")
except ValueError as error:
   print("PASS: Empty availability detected.")
   print(f"Reason: {error}")