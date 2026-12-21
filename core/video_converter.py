from pathlib import Path

from core.audio_converter import AUDIO_CODECS
from core.utils import run_subprocess

VIDEO_EXTS = {"mp4", "mov", "mkv", "avi", "webm", "flv"}


def convert_video(input_path: Path, output_path: Path, target_ext: str) -> None:
    ext = target_ext.lower().lstrip(".")
    cmd = ["ffmpeg", "-y", "-i", str(input_path)]

    if ext in AUDIO_CODECS:
        cmd.extend(["-vn", *AUDIO_CODECS[ext]])
    elif ext == "gif":
        cmd.extend([
            "-vf", "fps=12,scale=640:-1:flags=lanczos,split[s0][s1];[s0]palettegen[p];[s1][p]paletteuse",
        ])
    elif ext == "webm":
        cmd.extend(["-c:v", "libvpx-vp9", "-crf", "30", "-b:v", "0", "-c:a", "libopus"])
    elif ext in {"mp4", "mov"}:
        cmd.extend(["-c:v", "libx264", "-preset", "fast", "-crf", "22", "-c:a", "aac", "-movflags", "+faststart"])
    elif ext in VIDEO_EXTS:
        cmd.extend(["-c:v", "libx264", "-preset", "fast", "-crf", "22", "-c:a", "aac"])
    else:
        raise ValueError(f"Unsupported video target format: {ext}")

    cmd.append(str(output_path))
    run_subprocess(cmd, error_prefix="FFmpeg video conversion failed")