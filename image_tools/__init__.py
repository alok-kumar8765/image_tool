"""
image_tools package initialization.
Exposes high-level functions for quick usage.
"""

from .processor import (
    remove_background,
    add_background,
    enhance_image,
    resize_image,
    compress_image,
)

from .ai_upscale import upscale_ai
