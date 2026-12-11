from pathlib import PurePosixPath


def sidecars(path: str) -> tuple[str, str]:
    source = PurePosixPath(path)
    text_path = source.with_suffix(".txt")
    flora_path = source.with_name(f"{source.stem}_flora.json")
    return text_path.as_posix(), flora_path.as_posix()
