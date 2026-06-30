"""Interactive VSM Lead Time Calculator."""

from vsm_calculator import calculate_vsm_metrics, format_percent


def read_positive_number(label: str) -> float:
    while True:
        raw_value = input(f"{label}: ").strip()

        try:
            value = float(raw_value)
        except ValueError:
            print("Please enter a valid number.")
            continue

        if value < 0:
            print("Please enter 0 or a positive number.")
            continue

        return value


def read_uptime() -> float:
    while True:
        uptime = read_positive_number("Uptime percentage (1-100)")
        if uptime == 0 or uptime > 100:
            print("Uptime must be greater than 0 and no more than 100.")
            continue
        return uptime


def main() -> None:
    print("VSM Lead Time Calculator")
    print("Use the same time unit for cycle time and changeover time.")
    print()

    cycle_time = read_positive_number("Cycle time")
    changeover_time = read_positive_number("Changeover time")
    uptime_percent = read_uptime()

    result = calculate_vsm_metrics(cycle_time, changeover_time, uptime_percent)

    print()
    print("Results")
    print(f"Process Time: {result.process_time:.2f}")
    print(f"Total Lead Time: {result.total_lead_time:.2f}")
    print(f"Value-Add Ratio: {format_percent(result.value_add_ratio)}")
    print(f"Non-Value-Add Ratio: {format_percent(result.non_value_add_ratio)}")


if __name__ == "__main__":
    main()
