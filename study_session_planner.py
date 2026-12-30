"""A standalone study-session planning tool for the Student Study Assistant."""


def plan_study_session(
    total_minutes: int,
    focus_minutes: int = 25,
    break_minutes: int = 5,
) -> str:
    """
    Create a simple focus/break schedule for a study session.

    Args:
        total_minutes: Total time available, in minutes.
        focus_minutes: Length of each focused study block.
        break_minutes: Break length between focus blocks.

    Returns:
        A readable study schedule, or an error message for invalid input.
    """
    values = (total_minutes, focus_minutes, break_minutes)
    if any(type(value) is not int for value in values):
        return "Error: All time values must be whole numbers."

    if total_minutes <= 0:
        return "Error: Total study time must be greater than zero."
    if focus_minutes <= 0:
        return "Error: Focus time must be greater than zero."
    if break_minutes < 0:
        return "Error: Break time cannot be negative."
    if focus_minutes > total_minutes:
        return "Error: Focus time cannot exceed the total available time."

    schedule = []
    remaining = total_minutes
    block_number = 1

    while remaining > 0:
        current_focus = min(focus_minutes, remaining)
        schedule.append(
            f"{block_number}. Study for {current_focus} minute(s)."
        )
        remaining -= current_focus

        if remaining > 0 and break_minutes > 0:
            current_break = min(break_minutes, remaining)
            schedule.append(
                f"   Take a {current_break}-minute break."
            )
            remaining -= current_break

        block_number += 1

    return (
        f"Study plan ({total_minutes} minutes available):\n"
        + "\n".join(schedule)
    )
