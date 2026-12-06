from enum import Enum

class AgentState(Enum):
    IDLE = "Idle"
    OBSERVING = "Observing"
    WAITING_FOR_INPUT = "WaitingForInput"
    CALLING_TOOL = "CallingCalendarTool"
    PLANNING = "Planning"
    REJECTED = "Rejected"
    COMPLETED = "Completed"
    FAILED = "Failed"
