# Examples

## Example 1: Basic Transcription

```bash
source whisper_env/bin/activate
python3 transcribe.py test.mp3
```

Output:
```
Transcribing...

Hello my name is Praveen Sivadhi. I am currently working in the office.
```

## Example 2: Record and Transcribe Nepali Speech

```bash
source whisper_env/bin/activate
python3 transcribe.py --duration 8
```

Records 8 seconds of audio and transcribes Nepali speech to English text.

## Example 3: Using whisper.cpp Directly

```bash
cd whisper.cpp
./build/bin/whisper-cli -m models/ggml-medium.bin \
  -f ../test.mp3 \
  --translate -nt --no-gpu
```

## Supported Languages

The medium model supports 99 languages. Common ones include:

- Nepali (ne)
- English (en)
- Hindi (hi)
- Spanish (es)
- French (fr)
- German (de)
- Chinese (zh)
- Japanese (ja)
- Korean (ko)
