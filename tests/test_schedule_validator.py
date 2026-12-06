
import unittest
from datetime import date

from agent.schedule_validator import ScheduleValidator
from domain.models import Assignment, PlanItem, Student, StudyPlan


class ScheduleValidatorTests(unittest.TestCase):

    def setUp(self):
        self.validator = ScheduleValidator()
        self.student = Student(
            student_id=1,
            name="Test Student"
        )

    def make_item(self, title, slot):
        assignment = Assignment(
            assignment_id=1,
            title=title,
            deadline=date(2026, 12, 20),
            estimated_hours=2.0,
            priority=1
        )

        return PlanItem(
            assignment=assignment,
            scheduled_slot=slot,
            planned_hours=1.0
        )

    def make_plan(self, *items):
        return StudyPlan(
            student=self.student,
            items=list(items)
        )

    def test_detects_duplicate_slots(self):
        plan = self.make_plan(
            self.make_item("Math", "Monday 09:00-10:00"),
            self.make_item("Physics", "Monday 09:00-10:00")
        )

        conflicts = self.validator.find_conflicts(plan)

        self.assertEqual(1, len(conflicts))
        self.assertFalse(self.validator.is_valid(plan))

    def test_detects_partial_and_contained_overlaps(self):
        plan = self.make_plan(
            self.make_item("Math", "Monday 09:00-11:00"),
            self.make_item("Physics", "Monday 10:00-12:00"),
            self.make_item("Biology", "Monday 09:30-10:30")
        )

        conflicts = self.validator.find_conflicts(plan)

        self.assertEqual(3, len(conflicts))
        self.assertFalse(self.validator.is_valid(plan))

    def test_allows_adjacent_sessions_and_different_days(self):
        plan = self.make_plan(
            self.make_item("Math", "Monday 09:00-10:00"),
            self.make_item("Physics", "Monday 10:00-11:00"),
            self.make_item("Biology", "Tuesday 09:00-10:00")
        )

        conflicts = self.validator.find_conflicts(plan)

        self.assertEqual([], conflicts)
        self.assertTrue(self.validator.is_valid(plan))

    def test_rejects_zero_length_and_reversed_ranges(self):
        zero_length = self.make_plan(
            self.make_item("Math", "Monday 09:00-09:00")
        )

        reversed_range = self.make_plan(
            self.make_item("Physics", "Monday 11:00-10:00")
        )

        self.assertFalse(self.validator.is_valid(zero_length))
        self.assertFalse(self.validator.is_valid(reversed_range))

    def test_rejects_invalid_day_and_malformed_slot(self):
        invalid_day = self.make_plan(
            self.make_item("Math", "Funday 09:00-10:00")
        )

        malformed_slot = self.make_plan(
            self.make_item("Physics", "Monday morning")
        )

        self.assertFalse(self.validator.is_valid(invalid_day))
        self.assertFalse(self.validator.is_valid(malformed_slot))

    def test_accepts_empty_study_plan(self):
        plan = self.make_plan()

        conflicts = self.validator.find_conflicts(plan)

        self.assertEqual([], conflicts)
        self.assertTrue(self.validator.is_valid(plan))

    def test_detects_multiple_overlapping_sessions(self):
        plan = self.make_plan(
            self.make_item("Math", "Monday 09:00-11:00"),
            self.make_item("Physics", "Monday 10:00-12:00"),
            self.make_item("Biology", "Monday 10:30-11:30")
        )

        conflicts = self.validator.find_conflicts(plan)

        self.assertEqual(3, len(conflicts))
        self.assertFalse(self.validator.is_valid(plan))


if __name__ == "__main__":
    unittest.main()
