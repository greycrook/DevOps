import os
import stat
from pathlib import Path


def largest(root: str) -> tuple[str, int] | None:
    root_path = Path(root)
    root_stat = root_path.stat()
    if not stat.S_ISDIR(root_stat.st_mode):
        raise NotADirectoryError(root)

    best: tuple[str, int] | None = None

    def raise_walk_error(error: OSError) -> None:
        raise error

    for current, dirs, files in os.walk(
        root_path,
        topdown=True,
        followlinks=False,
        onerror=raise_walk_error,
    ):
        dirs[:] = [
            name
            for name in dirs
            if name != "nursery"
            and not (Path(current) / name).is_symlink()
        ]

        for name in files:
            if Path(name).suffix.lower() != ".leaf":
                continue

            file_path = Path(current) / name
            file_stat = file_path.stat(follow_symlinks=False)

            if not stat.S_ISREG(file_stat.st_mode):
                continue

            relative = file_path.relative_to(root_path).as_posix()
            candidate = (relative, file_stat.st_size)

            if (
                best is None
                or candidate[1] > best[1]
                or (candidate[1] == best[1] and candidate[0] < best[0])
            ):
                best = candidate

    return best
