"""
processor.py – Core image processing functions.
Includes smart cropping + auto color correction.
"""

import cv2
import numpy as np
from PIL import Image, ImageEnhance
from rembg import remove
from .ai_upscale import AIUpscaler

class ImageProcessor:
    """Main processor: bg removal, enhance, crop, color correct, resize, compress."""

    def __init__(self, image_path: str):
        self.image_path = image_path
        self.image = Image.open(image_path).convert("RGB")

    # -------------------------------
    # 1. Background Removal
    # -------------------------------
    def remove_bg(self):
        self.image = remove(self.image)

    # -------------------------------
    # 2. Smart Crop (Object-aware)
    # -------------------------------
    def smart_crop(self, padding=20):
        """
        Detects primary object using OpenCV contour detection.
        Crops tightly around object.
        """
        np_img = np.array(self.image)
        gray = cv2.cvtColor(np_img, cv2.COLOR_RGB2GRAY)
        blur = cv2.GaussianBlur(gray, (5, 5), 0)
        _, thresh = cv2.threshold(blur, 240, 255, cv2.THRESH_BINARY_INV)

        contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if not contours:
            return  # No smart crop possible

        largest = max(contours, key=cv2.contourArea)
        x, y, w, h = cv2.boundingRect(largest)

        x = max(0, x - padding)
        y = max(0, y - padding)
        w = min(np_img.shape[1] - x, w + padding * 2)
        h = min(np_img.shape[0] - y, h + padding * 2)

        cropped = np_img[y:y+h, x:x+w]
        self.image = Image.fromarray(cropped)

    # -------------------------------
    # 3. Auto Color Correction
    # -------------------------------
    def auto_color_correct(self):
        """
        Auto white balance + contrast and brightness enhancement.
        """
        enhancer_b = ImageEnhance.Brightness(self.image)
        self.image = enhancer_b.enhance(1.05)

        enhancer_c = ImageEnhance.Contrast(self.image)
        self.image = enhancer_c.enhance(1.15)

        enhancer_s = ImageEnhance.Color(self.image)
        self.image = enhancer_s.enhance(1.1)

    # -------------------------------
    # 4. AI Upscale (bridge)
    # -------------------------------
    def ai_upscale(self, scale=4):
        up = AIUpscaler()
        self.image = up.upscale(self.image, scale)

    # -------------------------------
    # SAVE
    # -------------------------------
    def save(self, output):
        self.image.save(output, optimize=True, quality=95)
