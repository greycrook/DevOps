from itertools import islice


def batches(items, size):
    if size < 1:
        raise ValueError
    iterator = iter(items)
    while True:
        batch = tuple(islice(iterator, size))
        if not batch:
            return
        yield batch
