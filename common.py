from typing import Tuple


def clean_lists(exit_days: list, num_contestants: int) -> Tuple[list, list]:
    """Remove duplicate days in exit_days and then fix num_contestants to be same length"""
    last_day = -1
    new_days = []
    new_contestants = []
    for i, day in enumerate(exit_days):
        if day == last_day:
            new_contestants[-1] = new_contestants[-1] - 1
            continue
        new_days.append(day)
        new_contestants.append(num_contestants - i)
        last_day = day
    return new_days, new_contestants
