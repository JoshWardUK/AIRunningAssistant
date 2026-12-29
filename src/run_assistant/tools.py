from pydantic import BaseModel, Field
from langchain_core.tools import tool
from .pace import calculate_pace, calculate_finish_time, format_pace, format_time

class PaceInput(BaseModel):
    distance_m: float = Field(gt=0, description="Total distance in metres; 5K = 5000.")
    duration_s: float = Field(gt=0, description="Total finish time in seconds; 30 minutes = 1800.")

class FinishInput(BaseModel):
    distance_m: float = Field(gt=0, description="Total distance in metres.")
    pace_s_per_km: float = Field(gt=0, description="Seconds per kilometre; 6:00/km = 360.")

@tool(args_schema=PaceInput)
def goal_pace(distance_m: float, duration_s: float) -> str:
    """Calculate required pace for a target distance and total finish time."""
    return format_pace(calculate_pace(distance_m, duration_s))

@tool(args_schema=FinishInput)
def finish_time(distance_m: float, pace_s_per_km: float) -> str:
    """Calculate total finish time for a distance at a specified pace per kilometre."""
    return format_time(calculate_finish_time(distance_m, pace_s_per_km))

TOOLS = [goal_pace, finish_time]

