from pathlib import Path

from PIL import Image


def convert_image(input_path: Path, output_path: Path, target_ext: str) -> None:
    ext = target_ext.lower().lstrip(".")
    format_map = {"jpg": "JPEG", "jpeg": "JPEG", "png": "PNG", "webp": "WEBP"}
    if ext not in format_map:
        raise ValueError(f"Unsupported image target format: {ext}")

    with Image.open(input_path) as img:
        if format_map[ext] == "JPEG" and img.mode in ("RGBA", "LA", "P"):
            background = Image.new("RGB", img.size, (255, 255, 255))
            rgba = img.convert("RGBA")
            background.paste(rgba, mask=rgba.split()[3])
            img = background
        elif format_map[ext] == "JPEG":
            img = img.convert("RGB")

        img.save(output_path, format=format_map[ext], quality=95)