# Image Tools — Documentation

## 🚀 Overview
`image_tools` is a complete, production-ready Python package for:
- Background removal  
- Add background color/template  
- Resize + compress to target KB  
- Enhance quality  
- User-controlled dimensions  
- AI Upscaling (Real-ESRGAN)  
- Smart cropping  
- Auto color correction  
- FastAPI API server  
- CLI tool  
- Batch & cache support  

---

## 📦 Installation

### 1. Auto Installer (recommended)

```bash
bash install_image_tools.sh

```

---

## 2. Manual Installation

```
pip install pillow rembg numpy opencv-python
pip install fastapi uvicorn python-multipart
pip install torch torchvision realesrgan
```

---

## 🧪 Quick Example

```
from image_tools.processor import ImageProcessor

processor = ImageProcessor("input.jpg")
processor.remove_bg()
processor.smart_crop()
processor.auto_color_correct()
processor.compress(target_kb=80)
processor.save("output.jpg")
```

---
