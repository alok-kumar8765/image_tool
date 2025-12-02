from PIL import Image, ImageEnhance
from rembg import remove
import io
import os
from .utils import logger


def load_image(path: str) -> Image.Image:
    """Load an image safely."""
    return Image.open(path).convert("RGBA")


def remove_background(input_path: str, output_path: str) -> None:
    """
    Removes background using rembg.
    """
    logger.info("Removing background...")
    with open(input_path, "rb") as f:
        result = remove(f.read())

    with open(output_path, "wb") as out:
        out.write(result)

    logger.info(f"Saved: {output_path}")


def add_background(input_path: str, output_path: str, color: str = "#FFFFFF") -> None:
    """
    Adds a solid background color.
    """
    img = load_image(input_path)
    bg = Image.new("RGB", img.size, color)
    bg.paste(img, mask=img.split()[-1])
    bg.save(output_path)
    logger.info(f"Saved: {output_path}")


def enhance_image(input_path: str, output_path: str,
                  sharpness: float = 1.0,
                  contrast: float = 1.0,
                  brightness: float = 1.0) -> None:
    """
    Enhances image quality.
    """
    img = load_image(input_path)

    img = ImageEnhance.Sharpness(img).enhance(sharpness)
    img = ImageEnhance.Contrast(img).enhance(contrast)
    img = ImageEnhance.Brightness(img).enhance(brightness)

    img.save(output_path)
    logger.info(f"Saved: {output_path}")


def resize_image(input_path: str, output_path: str,
                 width: int, height: int) -> None:
    """
    Resize image while preserving quality.
    """
    img = load_image(input_path)
    img = img.resize((width, height), Image.LANCZOS)
    img.save(output_path)
    logger.info(f"Saved: {output_path}")


def compress_image(input_path: str, output_path: str, target_kb: int) -> None:
    """
    Compress image WITHOUT losing quality significantly.
    """
    img = Image.open(input_path)

    quality = 95
    while True:
        img.save(output_path, optimize=True, quality=quality)
        size_kb = os.path.getsize(output_path) // 1024

        if size_kb <= target_kb or quality <= 10:
            break

        quality -= 5

    logger.info(f"Compressed to {size_kb}KB at quality={quality}")
