"""Generate an episode-local performance and optional scored mix from authored cues."""

import argparse, json, re, shutil, subprocess, sys, wave
from pathlib import Path
from voice.performance import plan


def prepare(slug, style, score):
    if not re.fullmatch("[a-z][a-z0-9_-]*", slug) or slug in ("ghanti", "lantern"):
        raise ValueError("Choose a new lower-case episode slug")
    folder = Path("episodes") / slug
    cuefile = folder / "cues.json"
    cues = plan(json.loads(cuefile.read_text(encoding="utf8")))
    prefix = Path("..") / folder / "take"
    args = [
        sys.executable,
        "narrate.py",
        str(Path("..") / cuefile),
        "--name",
        str(prefix),
        "--style",
        style,
        "--steps",
        "10",
    ]
    if score:
        args += ["--bed", str(Path("..") / folder / "bed.wav")]
    subprocess.run(args, cwd="voice", check=True)
    subprocess.run([sys.executable, "check.py", str(prefix)], cwd="voice", check=True)
    log = json.loads((folder / "take-Takes.json").read_text(encoding="utf8"))
    if len(log) != len(cues) or any(r["tempo"] > 1.16 for r in log):
        raise ValueError("Review take-Takes.json and give fast lines more time")
    shutil.copyfile(folder / "take-Takes.json", folder / "takes.json")
    if score:
        shutil.copyfile(folder / "take-Mix.wav", folder / "mix.wav")
    else:
        subprocess.run(
            [
                "ffmpeg",
                "-v",
                "error",
                "-y",
                "-i",
                str(folder / "take-Voice.wav"),
                "-ac",
                "2",
                "-ar",
                "44100",
                "-c:a",
                "pcm_s24le",
                str(folder / "mix.wav"),
            ],
            check=True,
        )
    print("Timing ready", folder)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("slug")
    p.add_argument(
        "--style", default="M1", choices=[s + str(i) for s in "MF" for i in range(1, 6)]
    )
    p.add_argument("--score", action="store_true")
    a = p.parse_args()
    prepare(a.slug, a.style, a.score)
