import io
from contextlib import contextmanager, nullcontext
from pathlib import Path


@contextmanager
def event_log(target):
    if isinstance(target, (str, Path)):
        with open(target, "a", encoding="utf-8") as file:
            yield file
    else:
        with nullcontext(target) as stream:
            yield stream


def write_event(target, message):
    with event_log(target) as stream:
        stream.write(message + "\n")
