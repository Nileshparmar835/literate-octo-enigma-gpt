from offline import isolate

isolate()
from pathlib import Path
import numpy as np, json, soundfile as sf, parselmouth as pm
from supertonic import TTS


def load():
    from prepare import prepare

    prepare()
    return TTS(
        model_dir="models",
        auto_download=False,
        intra_op_num_threads=3,
        inter_op_num_threads=1,
    )


def pitch(x, sr):
    p = pm.Sound(x.astype("float64"), sr).to_pitch_ac(
        time_step=0.01, pitch_floor=78, pitch_ceiling=340, voicing_threshold=0.53
    )
    v = p.selected_array["frequency"]
    z = v[(v > 0) & (p.selected_array["strength"] > 0.55)]
    return np.percentile(z, [10, 50, 90]) if len(z) > 6 else np.array([100, 120, 130])


def speak(tts, style, line, speed, seed, steps=10):
    np.random.seed(seed)
    wav, _ = tts.synthesize(
        text=line,
        lang="hi",
        voice_style=style,
        speed=speed,
        total_steps=steps,
        silence_duration=0.09,
    )
    x = wav.flatten().astype(float)
    sr = tts.sample_rate
    idx = np.flatnonzero(abs(x) > max(0.0006, abs(x).max() * 0.006))
    if len(idx) == 0:
        raise ValueError("Empty speech")
    x = x[max(0, idx[0] - int(0.036 * sr)) : idx[-1] + int(0.072 * sr)]
    return x / np.max(abs(x)) * 0.92


if __name__ == "__main__":
    tts = load()
    sr = tts.sample_rate
    root = Path("auditions")
    root.mkdir(exist_ok=True)
    stats = {}
    clips = []
    target = np.median([x["pitch_Hz"] for x in json.load(open("refs.json"))], axis=0)
    for j in range(1, 6):
        name = "M" + str(j)
        style = tts.get_voice_style(voice_name=name)
        xx = [
            speak(tts, style, line, 1.09, 66 + i, 8)
            for i, line in enumerate(
                [
                    "अरे, ये ऑटो पहले कैसे पहुँच गया?",
                    "नीचे दोनों ट्रेन के जाने का इंतज़ार कर रहे थे, और ऊपर से बंटी निकल गया।",
                ]
            )
        ]
        x = np.concatenate([xx[0], np.zeros(int(0.23 * sr)), xx[1]])
        f0 = pitch(x, sr)
        score = float(
            np.mean(abs(np.log(f0 / target)) * [0.55, 1.45, 1.3])
            + 0.15 * abs(np.log(len(x) / sr / 7.1))
        )
        stats[name] = dict(
            pitch_Hz=f0.round(2).tolist(),
            seconds=round(len(x) / sr, 2),
            distance=round(score, 5),
        )
        sf.write(root / (name + ".wav"), x, sr)
        clips.extend([x, np.zeros(int(0.67 * sr))])
        print(name, stats[name], flush=True)
    choice = min(stats, key=lambda n: stats[n]["distance"])
    Path("audition.json").write_text(
        json.dumps(dict(presets=stats, selected=choice), indent=2)
    )
    sf.write("Five-Voices.wav", np.concatenate(clips), sr)
