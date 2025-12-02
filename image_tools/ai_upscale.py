"""
AI Upscaling Module.

This is a safe stub. Real-ESRGAN code is not included here.
User must install: pip install image_tools[ai]
"""

from .utils import logger


def upscale_ai(input_path: str, output_path: str, scale: int = 2) -> None:
    """
    AI Upscaling (placeholder for Real-ESRGAN integration).
    """
    logger.warning("AI Upscaling stub called. "
                   "Install 'image_tools[ai]' and add Real-ESRGAN code here.")

    # Safe fallback → basic upscale
    from PIL import Image
    img = Image.open(input_path)
    w, h = img.size
    img = img.resize((w * scale, h * scale))
    img.save(output_path)
