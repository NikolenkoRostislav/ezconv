from pathlib import Path

from core.audio_converter import AUDIO_EXTS, convert_audio
from core.image_converter import IMAGE_EXTS, convert_image
from core.office_converter import (
    ALL_OFFICE_EXTS,
    DOC_EXTS,
    DRAW_EXTS,
    SHEET_EXTS,
    SLIDE_EXTS,
    convert_office,
)
from core.video_converter import VIDEO_EXTS, convert_video

OFFICE_NON_DRAW = DOC_EXTS | SHEET_EXTS | SLIDE_EXTS
PDF_CONVERTIBLE_EXTS = ALL_OFFICE_EXTS | IMAGE_EXTS

def get_valid_targets(input_ext: str) -> list[str]:
    ext = input_ext.lower().lstrip(".")
    if ext in VIDEO_EXTS:
        return sorted((VIDEO_EXTS - {ext}) | AUDIO_EXTS | {"gif"})
    if ext in AUDIO_EXTS:
        return sorted(AUDIO_EXTS - {ext})
    if ext in IMAGE_EXTS:
        return sorted((IMAGE_EXTS - {ext}) | {"pdf"})
    if ext in DOC_EXTS:
        return sorted((DOC_EXTS - {ext}) | {"pdf"})
    if ext in SHEET_EXTS:
        return sorted((SHEET_EXTS - {ext}) | {"pdf"})
    if ext in SLIDE_EXTS:
        return sorted((SLIDE_EXTS - {ext}) | {"pdf"})
    if ext in DRAW_EXTS:
        return ["pdf"]
    return []


def convert_file(input_path: str | Path, target_ext: str, output_dir: str | Path | None = None) -> Path:
    src = Path(input_path)
    src_ext = src.suffix.lower().lstrip(".")
    dst_ext = target_ext.lower().lstrip(".")

    if dst_ext not in get_valid_targets(src_ext):
        raise ValueError(f"Cannot convert .{src_ext} to .{dst_ext}")

    out_folder = Path(output_dir) if output_dir else src.parent
    out_folder.mkdir(parents=True, exist_ok=True)
    dst = out_folder / f"{src.stem}.{dst_ext}"

    if dst.resolve() == src.resolve():
        dst = out_folder / f"{src.stem}_converted.{dst_ext}"

    if src_ext in VIDEO_EXTS:
        convert_video(src, dst, dst_ext)
    elif src_ext in AUDIO_EXTS:
        convert_audio(src, dst, dst_ext)
    elif src_ext in IMAGE_EXTS:
        convert_image(src, dst, dst_ext)
    elif src_ext in ALL_OFFICE_EXTS:
        convert_office(src, dst, dst_ext)

    return dst