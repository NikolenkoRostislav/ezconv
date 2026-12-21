import os
import subprocess


def run_subprocess(cmd: list[str], error_prefix: str = "Command failed") -> subprocess.CompletedProcess:
    creationflags = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        creationflags=creationflags,
        check=False,
    )
    if result.returncode != 0:
        detail = (result.stderr or result.stdout).strip()
        raise RuntimeError(f"{error_prefix}:\n{detail}")
    return result