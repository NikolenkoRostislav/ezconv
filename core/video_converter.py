import subprocess
from pathlib import Path

AUDIO_CODECS = {
    "mp3": ["-vn", "-c:a", "libmp3lame", "-q:a", "2"],
    "ogg": ["-vn", "-c:a", "libvorbis", "-q:a", "5"],
    "wav": ["-vn", "-c:a", "pcm_s16le"],
}

def convert_video(input_path: Path, output_path: Path, target_ext: str) -> None:
    ext = target_ext.lower().lstrip(".")
    cmd = ["ffmpeg", "-y", "-i", str(input_path)]

    if ext in AUDIO_CODECS:
        cmd.extend(AUDIO_CODECS[ext])
    elif ext in {"mp4", "mov"}:
        cmd.extend(["-c", "copy", "-movflags", "+faststart"])
    else:
        raise ValueError(f"Unsupported video target format: {ext}")

    cmd.append(str(output_path))
    result = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise RuntimeError(f"FFmpeg video conversion failed:\n{result.stderr}")