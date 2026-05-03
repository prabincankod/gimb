#!/bin/bash
set -e

echo "=== Nepali-English Transcriber Setup ==="
echo ""

# Check if brew is installed
if ! command -v brew &> /dev/null; then
    echo "Homebrew not found. Please install Homebrew first."
    echo "Visit: https://brew.sh"
    exit 1
fi

# Install portaudio
echo "[1/5] Installing portaudio..."
brew install portaudio

# Clone whisper.cpp if not exists
if [ ! -d "whisper.cpp" ]; then
    echo "[2/5] Cloning whisper.cpp..."
    git clone https://github.com/ggerganov/whisper.cpp.git
else
    echo "[2/5] whisper.cpp already exists, skipping..."
fi

# Build whisper.cpp
if [ ! -f "whisper.cpp/build/bin/whisper-cli" ]; then
    echo "[3/5] Building whisper.cpp (this may take a few minutes)..."
    cd whisper.cpp && make && cd ..
else
    echo "[3/5] whisper.cpp already built, skipping..."
fi

# Download model if not exists
if [ ! -f "whisper.cpp/models/ggml-medium.bin" ]; then
    echo "[4/5] Downloading medium model (~1GB, this will take several minutes)..."
    cd whisper.cpp && bash models/download-ggml-model.sh medium && cd ..
else
    echo "[4/5] Model already downloaded, skipping..."
fi

# Create virtual environment
if [ ! -d "whisper_env" ]; then
    echo "[5/5] Creating Python virtual environment..."
    python3 -m venv whisper_env
    source whisper_env/bin/activate
    pip install pyaudio
else
    echo "[5/5] Virtual environment already exists, skipping..."
fi

echo ""
echo "=== Setup Complete! ==="
echo ""
echo "To transcribe audio:"
echo "  source whisper_env/bin/activate"
echo "  python3 transcribe.py /path/to/audio.mp3"
echo ""
echo "To record and transcribe:"
echo "  source whisper_env/bin/activate"
echo "  python3 transcribe.py"
