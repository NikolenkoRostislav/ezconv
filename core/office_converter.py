import os
import shutil
import subprocess
import tempfile
from pathlib import Path

DOC_EXTS = {"docx", "doc", "odt", "rtf", "txt"}
SHEET_EXTS = {"xlsx", "xls", "ods", "csv"}
SLIDE_EXTS = {"pptx", "ppt", "odp"}
DRAW_EXTS = {"odg"}

ALL_OFFICE_EXTS = DOC_EXTS | SHEET_EXTS | SLIDE_EXTS | DRAW_EXTS
OFFICE_TARGETS = ALL_OFFICE_EXTS | {"pdf"}


def _find_soffice() -> str:
    """Locate the LibreOffice headless executable on Linux or Windows."""
    for candidate in ("soffice", "libreoffice"):
        found = shutil.which(candidate)
        if found:
            return found

    if os.name == "nt":
        win_paths = [
            Path(r"C:\Program Files\LibreOffice\program\soffice.exe"),
            Path(r"C:\Program Files (x86)\LibreOffice\program\soffice.exe"),
        ]
        for path in win_paths:
            if path.exists():
                return str(path)

    raise FileNotFoundError(
        "LibreOffice (soffice) was not found. Please install LibreOffice and ensure it is in your PATH."
    )


def convert_office(input_path: Path, output_path: Path, target_ext: str) -> None:
    ext = target_ext.lower().lstrip(".")
    if ext not in OFFICE_TARGETS:
        raise ValueError(f"Unsupported office target format: {ext}")

    soffice = _find_soffice()

    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp_path = Path(tmp_dir)
        profile_uri = (tmp_path / "profile").as_uri()
        out_dir = tmp_path / "out"
        out_dir.mkdir()

        cmd = [
            soffice,
            f"-env:UserInstallation={profile_uri}",
            "--headless",
            "--convert-to",
            ext,
            "--outdir",
            str(out_dir),
            str(input_path),
        ]

        creationflags = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            creationflags=creationflags,
            check=False,
        )
        if result.returncode != 0:
            raise RuntimeError(f"LibreOffice conversion failed:\n{result.stderr or result.stdout}")

        produced = out_dir / f"{input_path.stem}.{ext}"
        if not produced.exists():
            raise RuntimeError(
                f"LibreOffice finished without creating expected file: {produced.name}\n"
                f"Output: {result.stdout}\nError: {result.stderr}"
            )

        shutil.move(str(produced), str(output_path))