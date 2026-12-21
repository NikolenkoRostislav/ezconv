from core.dispatcher import (
    AUDIO_EXTS,
    IMAGE_EXTS,
    OFFICE_NON_DRAW,
    PDF_CONVERTIBLE_EXTS,
    VIDEO_EXTS,
)


def _globs(exts: set[str]) -> tuple[str, ...]:
    return tuple(f"*.{ext}" for ext in sorted(exts))


TAB_CONFIGS = {
    "Video": {
        "input_exts": _globs(VIDEO_EXTS),
        "target_formats": sorted(VIDEO_EXTS | AUDIO_EXTS | {"gif"}),
        "default_target": "mp4",
        "file_label": "Video Files",
    },
    "Audio": {
        "input_exts": _globs(AUDIO_EXTS),
        "target_formats": sorted(AUDIO_EXTS),
        "default_target": "mp3",
        "file_label": "Audio Files",
    },
    "Image": {
        "input_exts": _globs(IMAGE_EXTS),
        "target_formats": sorted(IMAGE_EXTS),
        "default_target": "png",
        "file_label": "Image Files",
    },
    "Office": {
        "input_exts": _globs(OFFICE_NON_DRAW),
        "target_formats": ["pdf", *sorted(OFFICE_NON_DRAW)],
        "default_target": "pdf",
        "file_label": "Office Files",
    },
    "To PDF": {
        "input_exts": _globs(PDF_CONVERTIBLE_EXTS),
        "target_formats": ["pdf"],
        "default_target": "pdf",
        "file_label": "PDF-Convertible Files",
    },
}