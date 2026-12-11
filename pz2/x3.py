def loot_stream(items):
    if not items:
        raise ValueError
    number = 1
    while True:
        for item in items:
            yield number, item
            number += 1
