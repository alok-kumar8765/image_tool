
---

# ✅ **3. REAL-ESRGAN UPSCALING — FULL INTEGRATION**  
This module dynamically loads Real-ESRGAN if installed.  
Handles GPU/CPU fallback + detailed errors.

---

## **📄 File: `image_tools/ai_upscale.py`**  
**Purpose:** AI-based upscaling using Real-ESRGAN (2× & 4×).  
**Summary:** Lazy model loading + GPU auto-detect.

```python
"""
ai_upscale.py – Real-ESRGAN integration.
Handles AI upscaling with GPU/CPU fallback.
"""

import os
import torch
import cv2
import numpy as np
from PIL import Image

class AIUpscaler:
    """Wrapper for Real-ESRGAN upscaling (2× or 4×)."""

    def __init__(self, model_path="image_tools/models/RealESRGAN_x4.pth"):
        self.model_path = model_path
        self.model = None
        self.device = "cuda" if torch.cuda.is_available() else "cpu"

    def load_model(self):
        """Lazy-load Real-ESRGAN model only when needed."""
        if self.model is not None:
            return

        if not os.path.exists(self.model_path):
            raise FileNotFoundError("Model file not found. Run install_image_tools.sh")

        from realesrgan import RealESRGANer

        self.model = RealESRGANer(
            model_path=self.model_path,
            scale=4,
            tile=0,
            tile_pad=10,
            pre_pad=0,
            device=torch.device(self.device)
        )

    def upscale(self, image: Image.Image, scale=4) -> Image.Image:
        """Perform super-resolution."""
        self.load_model()

        img_np = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
        
        try:
            output, _ = self.model.enhance(img_np, outscale=scale)
        except Exception as e:
            raise RuntimeError(f"AI Upscaling failed: {str(e)}")

        output_rgb = cv2.cvtColor(output, cv2.COLOR_BGR2RGB)
        return Image.fromarray(output_rgb)
