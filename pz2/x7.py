from contextlib import closing


def clean_lines(path):
    with open(path, encoding="utf-8") as source:
        for line in source:
            stripped = line.strip()
            if stripped:
                yield stripped


def first_line(path):
    with closing(clean_lines(path)) as lines:
        return next(lines, None)
