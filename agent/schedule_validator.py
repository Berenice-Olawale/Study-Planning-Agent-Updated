from datetime import datetime

from domain.models import StudyPlan


class ScheduleValidator:

    @staticmethod

    def parse_slot(slot):

        """Convert a calendar slot into a day, start time and end time."""

        day, time_range = slot.strip().split(maxsplit=1)

        start, end = time_range.split("-")

        start_time = datetime.strptime(

            start.strip(), "%H:%M"

        ).time()

        end_time = datetime.strptime(

            end.strip(), "%H:%M"

        ).time()

        day = day.lower()

        valid_days = {

            "monday", "tuesday", "wednesday",

            "thursday", "friday", "saturday", "sunday"

        }

        if day not in valid_days:

            raise ValueError("Invalid day")

        if start_time >= end_time:

            raise ValueError("Invalid time range")

        return day, start_time, end_time

    def find_conflicts(self, plan: StudyPlan) -> list[str]:

        """Return the reasons a study plan is unsafe."""

        conflicts = []

        parsed_items = []

        # Parse and validate every scheduled slot.

        for item in plan.items:

            try:

                day, start, end = self.parse_slot(

                    item.scheduled_slot

                )

                parsed_items.append(

                    (item, day, start, end)

                )

            except (ValueError, AttributeError):

                conflicts.append(

                    f"Invalid slot: {item.scheduled_slot}"

                )

        # Compare every pair of valid study sessions.

        for i in range(len(parsed_items)):

            for j in range(i + 1, len(parsed_items)):

                first, day1, start1, end1 = parsed_items[i]

                second, day2, start2, end2 = parsed_items[j]

                # Sessions on different days cannot overlap.

                if day1 != day2:

                    continue

                # Detect duplicate or overlapping sessions.

                if start1 < end2 and start2 < end1:

                    conflicts.append(

                        f"Scheduling conflict between "

                        f"{first.assignment.title} and "

                        f"{second.assignment.title}: "

                        f"{first.scheduled_slot} overlaps "

                        f"{second.scheduled_slot}"

                    )

        return conflicts

    def is_valid(self, plan: StudyPlan) -> bool:

        """Return True when the plan has no detected conflicts."""

        return len(self.find_conflicts(plan)) == 0
 