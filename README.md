# Whisper Transcriber

A simple CLI tool that transcribes audio files to text using [OpenAI Whisper](https://github.com/openai/whisper). Runs entirely on your machine — no API keys, no cloud, no cost.

## Prerequisites

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) (recommended) or pip
- [ffmpeg](https://ffmpeg.org/)

### Install ffmpeg

```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt install ffmpeg

# Windows (with Chocolatey)
choco install ffmpeg
```

## Installation

```bash
git clone https://github.com/mantejsingh/whisper-transcriber.git
cd whisper-transcriber
uv sync
```

## Usage

```bash
# Basic transcription (uses 'base' model)
uv run transcribe recording.m4a

# Use a larger model for better accuracy
uv run transcribe recording.m4a -m large

# Include timestamps
uv run transcribe recording.m4a --timestamps

# Specify output file
uv run transcribe recording.m4a -o meeting-notes.txt

# Specify language (skips auto-detection)
uv run transcribe recording.m4a --language en
```

### Options

| Flag | Description | Default |
|---|---|---|
| `-m`, `--model` | Model size: `tiny`, `base`, `small`, `medium`, `large` | `base` |
| `-o`, `--output` | Output file path | `<input_name>.txt` |
| `--language` | Language code (e.g. `en`, `es`, `fr`) | Auto-detect |
| `--timestamps` | Include `[HH:MM:SS]` timestamps | Off |

### Model Guide

| Model | Speed | Accuracy | VRAM |
|---|---|---|---|
| `tiny` | Fastest | Lower | ~1 GB |
| `base` | Fast | Good | ~1 GB |
| `small` | Moderate | Better | ~2 GB |
| `medium` | Slow | Great | ~5 GB |
| `large` | Slowest | Best | ~10 GB |

Start with `base` for quick results. Use `large` when accuracy matters.

### Supported Formats

`.mp3` `.wav` `.m4a` `.flac` `.ogg` `.webm` `.mp4` `.mpeg` `.mpga` `.oga` `.opus`

## License

[MIT](LICENSE)
