import json, subprocess as sp, sys
from pathlib import Path
import soundfile as sf
import numpy as np
from measure import stats


def video_hash(path):
    return sp.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            str(path),
            "-map",
            "0:v:0",
            "-c",
            "copy",
            "-f",
            "hash",
            "-hash",
            "sha256",
            "-",
        ],
        text=True,
    ).strip()


def verify(name):
    path = Path(name + "-Voice.wav")
    x, sr = sf.read(path)
    log = json.loads(Path(name + "-Takes.json").read_text())
    assert all(
        r["start"] < r["end"] <= len(x) / sr
        and (not i or r["start"] >= log[i - 1]["end"])
        for i, r in enumerate(log)
    )
    checks = []
    for r in log:
        sample = x[round(r["start"] * sr) : round(r["end"] * sr)]
        assert np.max(abs(sample)) < 1 and np.mean(sample**2) > 0.0001
        checks.append(round(float(10 * np.log10(np.mean(sample**2))), 1))
    result = {
        "voice": stats(path),
        "cue_count": len(log),
        "rms_per_cue": checks,
        "max_tempo": max(a["tempo"] for a in log),
    }
    if Path(name + "-Hindi.mp4").exists():
        src = Path(sys.argv[2])
        dst = Path(name + "-Hindi.mp4")
        assert video_hash(src) == video_hash(dst)
        sp.run(
            ["ffmpeg", "-v", "error", "-xerror", "-i", str(dst), "-f", "null", "-"],
            check=True,
        )
        details = json.loads(
            sp.check_output(
                [
                    "ffprobe",
                    "-v",
                    "error",
                    "-show_entries",
                    "stream=duration,nb_frames,codec_name,channels,width,height",
                    "-of",
                    "json",
                    str(dst),
                ]
            )
        )
        result["streams"] = details["streams"]
        result["video_hash"] = video_hash(dst)
        assert all(
            abs(float(z["duration"]) - len(x) / sr) < 0.06 for z in result["streams"]
        )
    Path(name + "-QA.json").write_text(json.dumps(result, indent=2))
    print(result)


if __name__ == "__main__":
    verify(sys.argv[1])
