import subprocess
from pathlib import Path

CODEC_ARGS = {
    "mp3": ["-c:a", "libmp3lame", "-q:a", "2"],
    "ogg": ["-c:a", "libvorbis", "-q:a", "5"],
    "wav": ["-c:a", "pcm_s16le"],
}

def convert_audio(input_path: Path, output_path: Path, target_ext: str) -> None:
    ext = target_ext.lower().lstrip(".")
    if ext not in CODEC_ARGS:
        raise ValueError(f"Unsupported audio target format: {ext}")

    cmd = ["ffmpeg", "-y", "-i", str(input_path), *CODEC_ARGS[ext], str(output_path)]
    result = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise RuntimeError(f"FFmpeg audio conversion failed:\n{result.stderr}")