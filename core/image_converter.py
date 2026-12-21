from pathlib import Path

from PIL import Image

IMAGE_EXTS = {"png", "jpg", "jpeg", "webp", "bmp", "tiff", "ico"}

def convert_image(input_path: Path, output_path: Path, target_ext: str) -> None:
    ext = target_ext.lower().lstrip(".")
    format_map = {
        "jpg": "JPEG",
        "jpeg": "JPEG",
        "png": "PNG",
        "webp": "WEBP",
        "bmp": "BMP",
        "tiff": "TIFF",
        "ico": "ICO",
        "pdf": "PDF",
    }
    if ext not in format_map:
        raise ValueError(f"Unsupported image target format: {ext}")

    with Image.open(input_path) as img:
        fmt = format_map[ext]
        if fmt in ("JPEG", "PDF", "BMP"):
            if img.mode in ("RGBA", "LA", "P"):
                background = Image.new("RGB", img.size, (255, 255, 255))
                rgba = img.convert("RGBA")
                background.paste(rgba, mask=rgba.split()[3])
                img = background
            else:
                img = img.convert("RGB")

        if fmt == "PDF":
            img.save(output_path, format="PDF", resolution=100.0)
        elif fmt == "ICO":
            img = img.convert("RGBA")
            img.save(output_path, format="ICO", sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
        elif fmt in ("JPEG", "WEBP"):
            img.save(output_path, format=fmt, quality=95)
        else:
            img.save(output_path, format=fmt)