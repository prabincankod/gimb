# Nepali-English Speech Transcriber

A lightweight tool for transcribing Nepali and English speech to English text using [whisper.cpp](https://github.com/ggerganov/whisper.cpp) - a high-performance C++ implementation of OpenAI's Whisper model.

## Features

- **Bilingual Support**: Transcribes both Nepali and English speech
- **Automatic Translation**: Nepali speech is automatically translated to English text
- **Local Processing**: Runs entirely on your machine - no cloud API needed
- **Real-time Recording**: Record audio directly from your microphone
- **File Transcription**: Transcribe existing audio files (mp3, wav, flac, ogg)
- **CPU Optimized**: Works on CPU with Metal GPU support on macOS

## Prerequisites

- macOS (tested on Apple Silicon M2)
- Python 3.7+
- Homebrew
- C++ compiler (Xcode command line tools)
- PortAudio (for microphone access)

## Installation

### 1. Clone this repository

```bash
git clone https://github.com/yourusername/nepali-english-transcriber.git
cd nepali-english-transcriber
```

### 2. Run the setup script

```bash
chmod +x setup.sh
./setup.sh
```

This will:
- Clone and build whisper.cpp
- Download the medium multilingual model (~1GB)
- Create a Python virtual environment
- Install required Python packages

### 3. Manual setup (alternative)

If you prefer manual setup:

```bash
# Clone whisper.cpp
git clone https://github.com/ggerganov/whisper.cpp.git
cd whisper.cpp && make

# Download model
bash models/download-ggml-model.sh medium

# Create virtual environment
cd ..
python3 -m venv whisper_env
source whisper_env/bin/activate
brew install portaudio
pip install pyaudio
```

## Usage

### Transcribe an existing audio file

```bash
source whisper_env/bin/activate
python3 transcribe.py /path/to/audio.mp3
```

### Record and transcribe (5 seconds default)

```bash
source whisper_env/bin/activate
python3 transcribe.py
```

### Record with custom duration

```bash
source whisper_env/bin/activate
python3 transcribe.py --duration 10
```

### Direct whisper.cpp usage

```bash
cd whisper.cpp
./build/bin/whisper-cli -m models/ggml-medium.bin \
  -f /path/to/audio.mp3 \
  --translate -nt --no-gpu
```

## How It Works

1. **Recording**: Uses PyAudio to capture audio from your microphone at 16kHz
2. **Transcription**: whisper.cpp processes the audio using the medium multilingual model
3. **Translation**: The `--translate` flag automatically translates Nepali to English
4. **Output**: Transcribed text is printed to stdout

## Model Information

The medium multilingual model supports 99 languages including:
- Nepali (ne)
- English (en)
- And many others

Model size: ~1GB
Required memory: ~1.5GB

## Supported Audio Formats

- WAV
- MP3
- FLAC
- OGG

## Troubleshooting

### PortAudio error
```bash
brew install portaudio
```

### GPU-related crashes
Add `--no-gpu` flag to use CPU only:
```bash
cd whisper.cpp && ./build/bin/whisper-cli -m models/ggml-medium.bin --no-gpu ...
```

### Model loading errors
Delete and re-download the model:
```bash
rm whisper.cpp/models/ggml-medium.bin
cd whisper.cpp && bash models/download-ggml-model.sh medium
```

## Performance

On Apple M2:
- Model load time: ~1 second
- Transcription speed: ~5-6x realtime
- Memory usage: ~1.5GB

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- [whisper.cpp](https://github.com/ggerganov/whisper.cpp) by Georgi Gerganov
- [OpenAI Whisper](https://github.com/openai/whisper) for the original model
