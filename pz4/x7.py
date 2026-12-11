import os
import tempfile
from contextlib import contextmanager
from pathlib import Path


@contextmanager
def draft_report(path):
    path = Path(path)
    with tempfile.TemporaryDirectory(dir=path.parent) as temp_dir:
        draft_path = Path(temp_dir) / "draft.txt"
        with open(draft_path, "w", encoding="utf-8") as file:
            yield file
        os.replace(draft_path, path)
