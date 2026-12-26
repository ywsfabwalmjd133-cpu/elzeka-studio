"""Extract beat timestamps and onset peaks with librosa to sync zooms, cuts, and SFX."""
import argparse
import json
from pathlib import Path
import librosa
import soundfile as sf


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--audio", required=True, help="Input WAV/MP3 path")
    parser.add_argument("--out", default="out/beats.json", help="Output beats JSON path")
    args = parser.parse_args()

    audio_path = Path(args.audio)
    y, sr = librosa.load(str(audio_path), sr=None, mono=True)
    duration = float(sf.info(str(audio_path)).duration)

    tempo, beat_frames = librosa.beat.beat_track(y=y, sr=sr)
    beat_times = librosa.frames_to_time(beat_frames, sr=sr).tolist()

    onset_frames = librosa.onset.onset_detect(y=y, sr=sr, backtrack=True)
    onset_times = librosa.frames_to_time(onset_frames, sr=sr).tolist()

    payload = {
        "source_audio": str(audio_path),
        "sample_rate": int(sr),
        "duration_sec": round(duration, 3),
        "bpm": round(float(tempo[0] if hasattr(tempo, "__len__") else tempo), 2),
        "beats_sec": [round(float(t), 3) for t in beat_times],
        "onsets_sec": [round(float(t), 3) for t in onset_times],
    }

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"[analyze_beats] {payload['bpm']} BPM | {len(beat_times)} beats | {len(onset_times)} onsets -> {out_path}")


if __name__ == "__main__":
    main()
