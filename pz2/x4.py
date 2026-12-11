def parse_alert(line):
    parts = line.split()
    if len(parts) != 2 or parts[0] != "ALERT":
        return None
    try:
        value = int(parts[1])
    except ValueError:
        return None
    return value if value >= 0 else None


def first_alerts(lines, limit):
    if limit < 0:
        raise ValueError
    if limit == 0:
        return
    found = 0
    for line in lines:
        value = parse_alert(line)
        if value is not None and value >= 100:
            yield value
            found += 1
            if found == limit:
                return
