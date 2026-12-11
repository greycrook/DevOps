def portal_clock(seconds: int) -> tuple[int, int, int, int]:
    day, rest = divmod(seconds, 86400)
    hour, rest = divmod(rest, 3600)
    minute, second = divmod(rest, 60)
    return day, hour, minute, second
