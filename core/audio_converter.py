from pathlib import Path

from core.utils import run_subprocess

AUDIO_CODECS = {
    "mp3": ["-c:a", "libmp3lame", "-q:a", "2"],
    "ogg": ["-c:a", "libvorbis", "-q:a", "5"],
    "wav": ["-c:a", "pcm_s16le"],
    "flac": ["-c:a", "flac"],
    "m4a": ["-c:a", "aac", "-b:a", "192k"],
    "aac": ["-c:a", "aac", "-b:a", "192k"],
    "opus": ["-c:a", "libopus", "-b:a", "128k"],
}

AUDIO_EXTS = set(AUDIO_CODECS.keys())


def convert_audio(input_path: Path, output_path: Path, target_ext: str) -> None:
    ext = target_ext.lower().lstrip(".")
    if ext not in AUDIO_CODECS:
        raise ValueError(f"Unsupported audio target format: {ext}")

    cmd = ["ffmpeg", "-y", "-i", str(input_path), *AUDIO_CODECS[ext], str(output_path)]
    run_subprocess(cmd, error_prefix="FFmpeg audio conversion failed")