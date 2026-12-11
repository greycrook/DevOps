from itertools import groupby


def mood_runs(moods):
    for state, group in groupby(moods):
        yield state, sum(1 for _ in group)
