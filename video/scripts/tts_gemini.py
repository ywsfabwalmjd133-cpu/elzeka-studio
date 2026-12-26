"""Generate Egyptian Arabic voiceover with Gemini TTS (Orus) and normalize to -14 LUFS."""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path


def build_script_text(content_path: Path) -> str:
    data = json.loads(content_path.read_text(encoding="utf-8"))
    if isinstance(data, dict) and "script" in data:
        return str(data["script"]).strip()
    if isinstance(data, dict) and "scenes" in data:
        parts = [str(s.get("voiceover", "")).strip() for s in data["scenes"]]
        return " ".join(p for p in parts if p)
    raise ValueError("content JSON must contain 'script' or 'scenes[].voiceover'")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--content", required=True, help="Episode JSON path")
    parser.add_argument("--out", default="out/voiceover.wav", help="Output WAV path")
    parser.add_argument("--voice", default="Orus", help="Gemini TTS voice name")
    parser.add_argument("--model", default="gemini-2.5-flash-preview-tts", help="Gemini TTS model")
    parser.add_argument("--lufs", type=float, default=-14.0, help="Target loudness (LUFS)")
    args = parser.parse_args()

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        sys.exit("Error: GEMINI_API_KEY is not set in the environment.")

    text = build_script_text(Path(args.content))
    if not text:
        sys.exit("Error: Empty voiceover text.")

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    raw_path = out_path.with_suffix(".raw.wav")

    from google import genai
    from google.genai import types

    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model=args.model,
        contents=f"اقرأ النص التالي بالعامية المصرية الطبيعية بإيقاع حيوي وواضح لفيديو يوتيوب شورتس:\n{text}",
        config=types.GenerateContentConfig(
            response_modalities=["AUDIO"],
            speech_config=types.SpeechConfig(
                voice_config=types.VoiceConfig(
                    prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name=args.voice)
                )
            ),
        ),
    )

    audio_bytes = None
    for cand in response.candidates or []:
        for part in cand.content.parts or []:
            if getattr(part, "inline_data", None) and part.inline_data.data:
                audio_bytes = part.inline_data.data
                break

    if not audio_bytes:
        sys.exit("Error: No audio bytes returned by Gemini TTS.")

    raw_path.write_bytes(audio_bytes)

    cmd = [
        "ffmpeg", "-y",
        "-i", str(raw_path),
        "-af", f"loudnorm=I={args.lufs}:TP=-1.5:LRA=11",
        "-ar", "48000", "-ac", "1",
        str(out_path),
    ]
    subprocess.run(cmd, check=True)
    raw_path.unlink(missing_ok=True)
    print(f"[tts_gemini] Saved normalized voiceover ({args.lufs} LUFS) -> {out_path}")


if __name__ == "__main__":
    main()
