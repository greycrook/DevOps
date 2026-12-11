from contextlib import ExitStack


def merge_scrolls(paths, destination):
    with ExitStack() as stack:
        sources = [
            stack.enter_context(open(path, "r", encoding="utf-8")) for path in paths
        ]
        output = stack.enter_context(open(destination, "w", encoding="utf-8"))
        for source in sources:
            output.write(source.read())
