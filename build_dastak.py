"""Rebuild the illustrated horror demo, effects and Hindi narration."""

import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
voice = root / "voice"


def run(*args, cwd=root):
    subprocess.run(args, cwd=cwd, check=True)


if __name__ == "__main__":
    py = sys.executable
    run(py, "horror.py")
    run(py, "horror.py", "--render")
    run(py, "foley.py", cwd=voice)
    movie = "../cache/Dastak-picture.mp4"
    run(
        py,
        "narrate.py",
        "dastak.json",
        "--name",
        "Dastak",
        "--style",
        "M1",
        "--steps",
        "10",
        "--bed",
        "../cache/Dastak-bed.wav",
        "--video",
        movie,
        cwd=voice,
    )
    run(py, "check.py", "Dastak", movie, cwd=voice)
    run(
        "ffmpeg",
        "-v",
        "error",
        "-y",
        "-i",
        "Dastak-Mix.wav",
        "-b:a",
        "192k",
        "Dastak-Hindi.mp3",
        cwd=voice,
    )
