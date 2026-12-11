def room_loot(items):
    count = 0
    for item in items:
        yield item
        count += 1
    return count


def raid(rooms):
    total = 0
    for room in rooms:
        total += yield from room_loot(room)
    yield f"Итого: {total}"
