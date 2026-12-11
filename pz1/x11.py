from collections.abc import Iterable


def energy_report(values: Iterable[int]) -> tuple[int, int, float | None]:
    count = 0
    total = 0
    for value in values:
        count += 1
        total += value
    average = total / count if count else None
    return count, total, average
