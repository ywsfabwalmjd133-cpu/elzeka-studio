"""Verify rendered MP4 specs (ffprobe) and integrated loudness (ffmpeg ebur128)."""
import json
import re
import subprocess
import sys


def main():
    if len(sys.argv) < 2:
        sys.exit("Usage: python verify_output.py <path-to-video.mp4>")

    video_path = sys.argv[1]
    probe = subprocess.run(
        [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration,size:stream=codec_name,width,height,r_frame_rate,codec_type",
            "-of", "json",
            video_path,
        ],
        capture_output=True, text=True, check=True,
    )
    info = json.loads(probe.stdout)
    print("=== ffprobe ===")
    print(json.dumps(info, indent=2))

    loud = subprocess.run(
        ["ffmpeg", "-i", video_path, "-af", "ebur128=framelog=quiet", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    match = re.findall(r"I:\s*(-?[\d.]+)\s*LUFS", loud.stderr)
    print("=== ebur128 ===")
    if match:
        print(f"Integrated loudness: {match[-1]} LUFS (target: ~ -14.0 LUFS)")
    else:
        print("Could not parse integrated loudness (video may have no audio stream).")


if __name__ == "__main__":
    main()
