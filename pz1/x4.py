import math


def landing_hits(readings: list[float], target: float) -> list[int]:
    return [
        i for i, value in enumerate(readings)
        if math.isclose(value, target, rel_tol=1e-9, abs_tol=1e-12)
    ]
