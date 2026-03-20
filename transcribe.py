import argparse
import sys
from pathlib import Path

import whisper


SUPPORTED_FORMATS = {".mp3", ".wav", ".m4a", ".flac", ".ogg", ".webm", ".mp4", ".mpeg", ".mpga", ".oga", ".opus"}

MODEL_CHOICES = ["tiny", "base", "small", "medium", "large"]


def parse_args():
    parser = argparse.ArgumentParser(description="Transcribe audio files to text using OpenAI Whisper.")
    parser.add_argument("audio_file", type=str, help="Path to the audio file to transcribe.")
    parser.add_argument(
        "-m", "--model",
        type=str,
        default="base",
        choices=MODEL_CHOICES,
        help="Whisper model size (default: base). Larger models are more accurate but slower.",
    )
    parser.add_argument(
        "-o", "--output",
        type=str,
        default=None,
        help="Output .txt file path. Defaults to same name as input with .txt extension.",
    )
    parser.add_argument(
        "--language",
        type=str,
        default=None,
        help="Language code (e.g. 'en'). Auto-detected if not specified.",
    )
    parser.add_argument(
        "--timestamps",
        action="store_true",
        help="Include timestamps in the output.",
    )
    return parser.parse_args()


def format_timestamp(seconds: float) -> str:
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    return f"[{hours:02d}:{minutes:02d}:{secs:02d}]"


def transcribe(audio_path: Path, model_name: str, language: str | None) -> dict:
    print(f"Loading Whisper '{model_name}' model...")
    model = whisper.load_model(model_name)

    print(f"Transcribing: {audio_path.name}")
    result = model.transcribe(str(audio_path), language=language)
    return result


def write_output(result: dict, output_path: Path, include_timestamps: bool):
    with open(output_path, "w", encoding="utf-8") as f:
        if include_timestamps:
            for segment in result["segments"]:
                start = format_timestamp(segment["start"])
                text = segment["text"].strip()
                f.write(f"{start} {text}\n")
        else:
            f.write(result["text"].strip())
            f.write("\n")


def main():
    args = parse_args()

    audio_path = Path(args.audio_file)
    if not audio_path.exists():
        print(f"Error: File not found: {audio_path}")
        sys.exit(1)

    if audio_path.suffix.lower() not in SUPPORTED_FORMATS:
        print(f"Error: Unsupported format '{audio_path.suffix}'. Supported: {', '.join(sorted(SUPPORTED_FORMATS))}")
        sys.exit(1)

    if args.output:
        output_path = Path(args.output)
    else:
        output_path = audio_path.with_suffix(".txt")

    result = transcribe(audio_path, args.model, args.language)

    detected_lang = result.get("language", "unknown")
    print(f"Detected language: {detected_lang}")

    write_output(result, output_path, args.timestamps)
    print(f"Transcription saved to: {output_path}")


if __name__ == "__main__":
    main()
