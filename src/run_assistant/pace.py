"""Calculate running pace and finish times using metres and seconds.

Pass the unrounded seconds per kilometre from calculate_pace directly to
calculate_finish_time. Use format_pace and format_time only for display.
"""


import math

__all__ = ["calculate_pace", "calculate_finish_time", "format_pace", "format_time"]


def _positive(name: str, value: float | None) -> float:
    """Return a valid measurement or identify the field that needs correcting."""
    if value is None:
        raise ValueError(f"{name} is required.")
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a number.")
    if not math.isfinite(value) or value <= 0:
        raise ValueError(f"{name} must be finite and greater than zero.")
    return float(value)


def calculate_pace(distance_m: float, duration_s: float) -> float:
    """Return the average pace in seconds per kilometre."""
    distance_km = _positive("distance_m", distance_m) / 1_000
    seconds = _positive("duration_s", duration_s)
    return seconds / distance_km


def calculate_finish_time(distance_m: float, pace_s_per_km: float) -> float:
    """Return the finish time in seconds at a constant pace."""
    distance_km = _positive("distance_m", distance_m) / 1_000
    pace = _positive("pace_s_per_km", pace_s_per_km)
    return distance_km * pace


def format_time(seconds: float) -> str:
    """Format a positive duration as M:SS or H:MM:SS."""
    total_s = round(_positive("seconds", seconds))
    minutes, seconds_left = divmod(total_s, 60)
    hours, minutes = divmod(minutes, 60)
    if hours:
        return f"{hours}:{minutes:02d}:{seconds_left:02d}"
    return f"{minutes}:{seconds_left:02d}"


def format_pace(pace_s_per_km: float) -> str:
    """Show a pace in minutes and seconds per kilometre."""
    return f"{format_time(pace_s_per_km)}/km"
