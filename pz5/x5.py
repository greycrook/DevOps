import os
from pathlib import Path


def choose_dir(cli: str | None, base: Path) -> tuple[Path, str]:
    if cli is not None and cli.strip():
        value = cli.strip()
        source = "cli"
    else:
        environment_value = os.environ.get("FLORA_DIR", "")
        if environment_value.strip():
            value = environment_value.strip()
            source = "env"
        else:
            value = "beds"
            source = "default"

    selected = Path(value)
    if not selected.is_absolute():
        selected = base / selected

    return selected.resolve(strict=False), source
