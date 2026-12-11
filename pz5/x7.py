import os
import subprocess


def run_label(
    cmd: list[str],
    label: str,
    timeout: float = 2,
) -> str:
    child_environment = os.environ.copy()
    child_environment["FLORA_LABEL"] = label

    result = subprocess.run(
        cmd,
        shell=False,
        env=child_environment,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=timeout,
        check=True,
    )

    return result.stdout.strip()
