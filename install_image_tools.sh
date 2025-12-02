#!/bin/bash
# Auto-Installer for image_tools package
# Creates environment, installs dependencies, downloads Real-ESRGAN weights

echo "🔧 Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate

echo "📦 Installing core dependencies..."
pip install pillow rembg numpy opencv-python fastapi uvicorn python-multipart tqdm

echo "📦 Installing optional AI (Real-ESRGAN)..."
pip install torch torchvision realesrgan

echo "📁 Preparing model directory..."
mkdir -p image_tools/models

echo "⬇ Downloading Real-ESRGAN model weights..."
wget -O image_tools/models/RealESRGAN_x4.pth \
https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGAN_x4plus.pth

echo "✅ Installation complete!"
