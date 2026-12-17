from pathlib import Path
import numpy as np, subprocess as sp, json, sys
import parselmouth as pm


def stats(file):
    buf = sp.check_output(
        [
            "ffmpeg",
            "-nostdin",
            "-v",
            "error",
            "-i",
            str(file),
            "-ac",
            "1",
            "-ar",
            "16000",
            "-f",
            "f32le",
            "-",
        ]
    )
    x = np.frombuffer(buf, "<f4").astype(float)
    snd = pm.Sound(x, 16000)
    p = snd.to_pitch_ac(
        time_step=0.01, pitch_floor=78, pitch_ceiling=340, voicing_threshold=0.53
    )
    f = p.selected_array["frequency"]
    strength = p.selected_array["strength"]
    f[strength < 0.55] = 0
    env = np.sqrt((x[: len(x) // 160 * 160].reshape(-1, 160) ** 2).mean(1))
    v = f[(f > 0) & (env[: len(f)] > np.percentile(env, 85) * 0.2)]
    e = 20 * np.log10(env + 1e-7)
    cuts = np.diff(np.where(e > np.percentile(e, 90) - 18)[0])
    return {
        "file": file.name,
        "seconds": round(len(x) / 16000, 2),
        "pitch_Hz": np.percentile(v, [10, 50, 90]).round(1).tolist(),
        "voiced_fraction": round(len(v) / len(f), 3),
        "pauses_per_min": round(np.sum(cuts >= 16) * 60 / (len(x) / 16000), 1),
        "rms_db": round(float(10 * np.log10(np.mean(x * x))), 2),
    }


if __name__ == "__main__":
    files = [Path(x) for x in sys.argv[1:]] or sorted(Path("../ref6").glob("r*/*.mp4"))
    results = []
    for x in files:
        row = stats(x)
        results.append(row)
        print(row, flush=True)
    Path("refs.json" if len(sys.argv) == 1 else "results.json").write_text(
        json.dumps(results, indent=2, ensure_ascii=False)
    )
