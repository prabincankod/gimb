#!/usr/bin/env python3
"""
Transcribe Nepali and English speech to English text using whisper.cpp

Usage:
    python3 transcribe.py [audio_file] [--duration N]

Examples:
    python3 transcribe.py                          # Record 5 seconds
    python3 transcribe.py --duration 10            # Record 10 seconds
    python3 transcribe.py audio.mp3                # Transcribe file
"""

import subprocess
import os
import sys
import argparse
import tempfile
import wave
import pyaudio

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
WHISPER_CPP_PATH = os.path.join(SCRIPT_DIR, "whisper.cpp")
MODEL_PATH = os.path.join(WHISPER_CPP_PATH, "models", "ggml-medium.bin")
WHISPER_CLI = os.path.join(WHISPER_CPP_PATH, "build", "bin", "whisper-cli")


def record_audio(filename, duration=5, sample_rate=16000):
    """Record audio from microphone"""
    print(f"Recording for {duration} seconds...")

    p = pyaudio.PyAudio()
    stream = p.open(format=pyaudio.paInt16,
                    channels=1,
                    rate=sample_rate,
                    input=True,
                    frames_per_buffer=1024)

    frames = []
    for _ in range(0, int(sample_rate / 1024 * duration)):
        data = stream.read(1024, exception_on_overflow=False)
        frames.append(data)

    stream.stop_stream()
    stream.close()
    p.terminate()

    with wave.open(filename, 'wb') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(p.get_sample_size(pyaudio.paInt16))
        wf.setframerate(sample_rate)
        wf.writeframes(b''.join(frames))

    print(f"Saved to {filename}")


def transcribe_audio(audio_path):
    """Transcribe audio using whisper.cpp"""
    if not os.path.exists(WHISPER_CLI):
        print("Error: whisper-cli not found. Run setup.sh first.")
        sys.exit(1)

    if not os.path.exists(MODEL_PATH):
        print("Error: Model not found. Run setup.sh first.")
        sys.exit(1)

    cmd = [
        WHISPER_CLI,
        "-m", MODEL_PATH,
        "-f", audio_path,
        "--translate",
        "-nt",
        "--no-gpu"
    ]

    result = subprocess.run(cmd, capture_output=True, text=True, cwd=WHISPER_CPP_PATH)
    return result.stdout


def main():
    parser = argparse.ArgumentParser(description="Transcribe Nepali/English speech to English text")
    parser.add_argument("audio_file", nargs="?", help="Audio file to transcribe")
    parser.add_argument("-d", "--duration", type=int, default=5, help="Recording duration in seconds (default: 5)")
    args = parser.parse_args()

    if args.audio_file:
        # Transcribe existing file
        if not os.path.exists(args.audio_file):
            print(f"Error: File not found: {args.audio_file}")
            sys.exit(1)
        audio_path = args.audio_file
    else:
        # Record new audio
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
            temp_wav = tmp.name
        try:
            record_audio(temp_wav, args.duration)
            audio_path = temp_wav
        except KeyboardInterrupt:
            print("\nRecording cancelled.")
            os.unlink(temp_wav)
            sys.exit(0)
        except Exception as e:
            print(f"Error recording audio: {e}")
            if os.path.exists(temp_wav):
                os.unlink(temp_wav)
            sys.exit(1)

    print("\nTranscribing...")
    try:
        output = transcribe_audio(audio_path)
        print("\nTranscription:")
        print(output)
    finally:
        if not args.audio_file and os.path.exists(audio_path):
            os.unlink(audio_path)


if __name__ == "__main__":
    main()
