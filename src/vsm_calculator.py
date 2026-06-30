"""Value Stream Mapping lead time calculations."""

from dataclasses import dataclass


@dataclass(frozen=True)
class VSMResult:
    cycle_time: float
    changeover_time: float
    uptime_percent: float
    process_time: float
    total_lead_time: float
    value_add_ratio: float
    non_value_add_ratio: float


def calculate_vsm_metrics(
    cycle_time: float,
    changeover_time: float,
    uptime_percent: float,
) -> VSMResult:
    """Calculate lead time, process time, and VA/NVA ratios.

    All time values should use the same unit, such as minutes or hours.
    Uptime should be entered as a percentage from 0 to 100.
    """
    if cycle_time < 0:
        raise ValueError("Cycle time cannot be negative.")
    if changeover_time < 0:
        raise ValueError("Changeover time cannot be negative.")
    if uptime_percent <= 0 or uptime_percent > 100:
        raise ValueError("Uptime must be greater than 0 and no more than 100.")

    process_time = cycle_time + changeover_time
    uptime_factor = uptime_percent / 100
    total_lead_time = process_time / uptime_factor

    if total_lead_time == 0:
        value_add_ratio = 0
        non_value_add_ratio = 0
    else:
        value_add_ratio = cycle_time / total_lead_time
        non_value_add_ratio = 1 - value_add_ratio

    return VSMResult(
        cycle_time=cycle_time,
        changeover_time=changeover_time,
        uptime_percent=uptime_percent,
        process_time=process_time,
        total_lead_time=total_lead_time,
        value_add_ratio=value_add_ratio,
        non_value_add_ratio=non_value_add_ratio,
    )


def format_percent(value: float) -> str:
    """Format a decimal ratio as a percentage string."""
    return f"{value * 100:.2f}%"
