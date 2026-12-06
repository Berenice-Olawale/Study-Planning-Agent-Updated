from agent.states import AgentState
from agent.schedule_validator import ScheduleValidator
from domain.models import StudyPlan
from ports.calendar_port import CalendarUnavailableError


class StudyPlanningOrchestrator:

    def __init__(self, planner, calendar, memory, repository, validator=None):
        self.planner = planner
        self.calendar = calendar
        self.memory = memory
        self.repository = repository
        self.validator = validator if validator is not None else ScheduleValidator()
        self.state = AgentState.IDLE

    def move_to(self, new_state, request_id):
        self.state = new_state
        print(f"STATE -> {self.state.value}")
        self.repository.update_request_state(request_id, self.state.value)
        self.memory.append(f"State: {self.state.value}", request_id=request_id)

    def generate_plan(self, student, assignments):

        self.repository.save_student(student)
        self.repository.save_assignments(student.student_id, assignments)
        request_id = self.repository.create_request(student.student_id)

        print(f"REQUEST -> {request_id} created for {student.name}")

        self.move_to(AgentState.OBSERVING, request_id)

        if not assignments:
            self.move_to(AgentState.WAITING_FOR_INPUT, request_id)
            print("RESULT -> Please enter at least one assignment.")
            return StudyPlan(student=student)

        self.move_to(AgentState.CALLING_TOOL, request_id)

        try:
            availability = self.calendar.get_availability()

            self.repository.log_tool_call(
                request_id,
                "CalendarTool",
                "SUCCESS",
                f"{len(availability)} slots returned"
            )

            self.memory.append(
                "Calendar availability received",
                request_id=request_id
            )

        except CalendarUnavailableError as error:
            self.repository.log_tool_call(
                request_id,
                "CalendarTool",
                "FAILED",
                str(error)
            )

            self.memory.append(
                f"REFLECTION: Calendar unavailable. Reason: {error}",
                request_id=request_id
            )

            self.move_to(AgentState.FAILED, request_id)

            print(f"RESULT -> Could not generate plan: {error}")
            return StudyPlan(student=student)

        self.move_to(AgentState.PLANNING, request_id)

        try:
            plan = self.planner.create_plan(
                student=student,
                assignments=assignments,
                availability=availability
            )

        except ValueError as error:
            self.memory.append(
                f"REFLECTION: Planning failed. Reason: {error}",
                request_id=request_id
            )

            self.move_to(AgentState.FAILED, request_id)

            print(f"RESULT -> Could not generate plan: {error}")
            return StudyPlan(student=student)

        conflicts = self.validator.find_conflicts(plan)

        if conflicts:
            rejection_reason = "; ".join(conflicts)

            self.memory.append(
                f"REFLECTION: Candidate plan rejected. Reasons: {rejection_reason}",
                request_id=request_id
            )

            self.move_to(AgentState.REJECTED, request_id)

            print("RESULT -> Study plan rejected due to scheduling conflicts.")

            for conflict in conflicts:
                print(f"REJECTION REASON -> {conflict}")

            return StudyPlan(student=student)

        plan_id = self.repository.save_plan(plan)

        self.memory.append(
            f"Study plan {plan_id} generated",
            request_id=request_id
        )

        print(f"DATABASE -> study plan {plan_id} saved")

        self.move_to(AgentState.COMPLETED, request_id)

        print("RESULT -> Study plan generated")

        return plan
