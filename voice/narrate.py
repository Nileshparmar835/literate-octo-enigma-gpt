"""Generate isolated Hindi narration, optional scored mix and muxed video."""

import argparse, os, sys, json, subprocess as sp, hashlib
from pathlib import Path
import numpy as np, soundfile as sf, scipy.signal as sig
from scipy.ndimage import uniform_filter1d, maximum_filter1d
from performance import plan
from audition import load, speak, pitch

# speed, starting/middle/ending pitch shifts in semitones, relative gain
moods = {
    "question": (1.07, [0, 0.6, 1.25], 0.65),
    "story": (1.1, [0, 0.08, -0.28], 0),
    "bright": (1.11, [0.65, 0.8, -0.3], 0.25),
    "fast": (1.16, [0.3, 1, -0.4], 0.35),
    "tease": (1.09, [0.15, 1.1, 0.35], 0.45),
    "low": (0.97, [-0.45, -0.65, -1.2], -0.95),
    "setup": (1.03, [0.2, -0.2, 0.42], -0.3),
    "tense": (1, [-0.28, -0.55, -0.78], -0.65),
    "shock": (1.13, [0.55, 1.25, -0.28], 0.68),
    "reveal": (1.14, [0.35, 0.52, -0.1], 0.02),
    "warm": (1, [0.1, 0.18, 0.7], -0.25),
    "punch": (1.06, [0.75, 0.6, -0.63], 0.5),
}


horror_moods = {
    "grief": (0.956, [-0.5, -0.15, -1.05], -0.45),
    "dread": (0.966, [0.0, -0.58, -1.32], -0.32),
    "memory": (1.0, [0.03, 0.46, -0.35], -0.15),
    "hush": (0.936, [-0.48, -0.72, -1.35], -1.55),
    "panic": (1.126, [0.19, 1.15, -0.12], 0.7),
    "stunned": (0.94, [0.24, -0.45, -1.54], -0.5),
    "relief": (0.958, [-0.18, 0.51, -0.78], -0.16),
}
moods.update(horror_moods)


def process(x, sr, speed, steps):
    # Smooth pitch movement using voiced pulses only. Keep fricatives untouched.
    import parselmouth as pm
    from parselmouth.praat import call

    snd = pm.Sound(x, sr)
    m = call(snd, "To Manipulation", 0.01, 72, 370)
    tier = call(m, "Extract pitch tier")
    n = call(tier, "Get number of points")
    if n > 1:
        new = call("Create PitchTier", "curve", 0, len(x) / sr)
        for i in range(1, n + 1):
            t = call(tier, "Get time from index", i)
            hz = call(tier, "Get value at index", i)
            q = np.interp(t * sr / len(x), [0, 0.58, 1], steps)
            call(new, "Add point", t, hz * 2 ** (q / 12))
        call([new, m], "Replace pitch tier")
        x = call(m, "Get resynthesis (overlap-add)").values[0]
    if speed > 1.001:
        cmd = f"ffmpeg -v error -f f32le -ar {sr} -ac 1 -i - -af atempo={speed:.6f} -f f32le -"
        x = np.frombuffer(
            sp.check_output(cmd.split(), input=x.astype("<f4").tobytes()), "<f4"
        ).copy()
    return x


def smooth(x, sr):
    x = sig.sosfilt(sig.butter(2, 74, "high", fs=sr, output="sos"), x)
    x += 0.12 * sig.sosfilt(
        sig.butter(2, [1600, 4600], "bandpass", fs=sr, output="sos"), x
    )
    rms = np.sqrt(np.maximum(1e-8, uniform_filter1d(x * x, int(sr * 0.072))))
    x = x * (0.12 / np.maximum(0.047, rms)) ** 0.46
    x *= 0.149 / np.sqrt(np.mean(x * x) + 1e-12)
    x = np.tanh(1.15 * x)
    edge = min(len(x) // 4, int(sr * 0.009))
    x[:edge] *= np.linspace(0, 1, edge)
    x[-edge:] *= np.linspace(1, 0, edge)
    return x


def st(t):
    ms = round(t * 1000)
    return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("script", type=Path)
    p.add_argument("--style")
    p.add_argument("--bed")
    p.add_argument("--video")
    p.add_argument("--name")
    p.add_argument("--length", type=float)
    p.add_argument("--steps", type=int, default=12)
    a = p.parse_args()
    label = a.name or a.script.stem
    name = a.style or json.loads(Path("audition.json").read_text())["selected"]
    cues = json.loads(a.script.read_text(encoding="utf8"))
    cues = plan(cues)
    duration = a.length or (cues[-1][1] + 0.18)
    rate = 44100
    bed = None
    if a.bed:
        bed, rs = sf.read(a.bed, always_2d=True)
        if rs != rate:
            bed = sig.resample_poly(bed, rate, rs, axis=0)
        duration = len(bed) / rate
    if a.video:
        seconds = float(
            sp.check_output(
                [
                    "ffprobe",
                    "-v",
                    "error",
                    "-show_entries",
                    "format=duration",
                    "-of",
                    "csv=p=0",
                    a.video,
                ]
            )
        )
        if abs(duration - seconds) > 0.05:
            raise ValueError("Video and audio lengths differ")
    assert all(
        0 <= r[0] < r[1] <= duration
        and r[3] in moods
        and (not i or cues[i - 1][1] <= r[0])
        for i, r in enumerate(cues)
    )
    voice = np.zeros(round(rate * duration))
    cache = Path("takes")
    cache.mkdir(exist_ok=True)
    tts = load()
    sr = tts.sample_rate
    style = tts.get_voice_style(voice_name=name)
    log = []
    srt = []
    for i, (start, stop, line, mood) in enumerate(cues):
        speed, curve, db = moods[mood]
        slot = stop - start

        def take(speed, seed):
            key = hashlib.sha256(
                str((name, line, round(speed, 4), seed, a.steps)).encode()
            ).hexdigest()[:20]
            path = cache / (key + ".npy")
            if not path.exists():
                np.save(path, speak(tts, style, line, speed, seed, a.steps))
            return np.load(path)

        x = take(speed, 160 + i)
        ratio = len(x) / sr / slot
        if ratio > 1.055 or ratio < 0.78:
            speed = round(float(np.clip(speed * ratio / 0.95, 0.93, 1.26)), 4)
            x = take(speed, 160 + i)
        scale = max(1, len(x) / sr / slot * 1.017)
        if scale > 1.16:
            print("Review fast cue", i, line, scale, flush=True)
        if (
            name == "M1"
            and mood not in horror_moods
            and mood not in ("low", "tense", "warm")
        ):
            med = pitch(x, sr)[1]
            lift = float(np.clip(12 * np.log2(151 / med), 0, 1.15))
            curve = [val + lift for val in curve]
        x = process(x, sr, scale, curve)
        x = smooth(x, sr) * 10 ** (db / 20)
        y = sig.resample_poly(x, rate, sr)
        offset = round(start * rate)
        limit = round(stop * rate)
        if len(y) + offset > limit + int(0.05 * rate):
            raise ValueError(f"Overrun at {i}")
        y = y[: limit - offset]
        y[-220:] *= np.linspace(1, 0, 220)
        voice[offset : offset + len(y)] = y
        end = (offset + len(y)) / rate
        log.append(
            dict(
                id=i,
                start=start,
                end=round(end, 3),
                line=line,
                mood=mood,
                tts_speed=speed,
                tempo=round(scale, 3),
                pitch=pitch(x, sr).round(1).tolist(),
            )
        )
        srt.append(f"{i+1}\n{st(start)} --> {st(end)}\n{line}\n\n")
        print(
            name,
            i,
            round(end - start, 2),
            round(slot, 2),
            round(scale, 3),
            line,
            flush=True,
        )
    Path(label + "-Takes.json").write_text(
        json.dumps(log, ensure_ascii=False, indent=2)
    )
    Path(label + "-Hindi.srt").write_text("".join(srt), encoding="utf8")
    out = label + "-Voice.wav"
    sf.write(out, voice, rate, subtype="PCM_24")
    if bed is not None:
        gate = np.clip(maximum_filter1d(abs(voice), int(rate * 0.25)) * 6, 0, 1)
        duck = uniform_filter1d(gate, int(rate * 0.18))
        gain = 10 ** ((-5.5 - 7.9 * duck) / 20)
        mix = bed * gain[:, None] + voice[:, None]
        mix = mix / np.maximum(1, np.max(abs(mix)) / 0.91)
        out = label + "-Mix.wav"
        sf.write(out, mix, rate, subtype="PCM_24")
    if a.video:
        sp.run(
            [
                "ffmpeg",
                "-v",
                "error",
                "-y",
                "-i",
                a.video,
                "-i",
                out,
                "-map",
                "0:v:0",
                "-map",
                "1:a:0",
                "-c:v",
                "copy",
                "-c:a",
                "aac",
                "-b:a",
                "192k",
                "-movflags",
                "+faststart",
                label + "-Hindi.mp4",
            ],
            check=True,
        )


if __name__ == "__main__":
    main()
