"""Original procedural effects for the three knocks, at 44.1 kHz."""

from pathlib import Path
import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt

sr = 44100
rng = np.random.default_rng(835)
knocks = (6.04, 6.26, 7.05, 15.4, 15.61, 17.81, 29.68, 29.93, 30.74, 49.22, 49.44, 50.2)


def build():
    out = np.zeros((round(61.5 * sr), 2))

    def air(t, low, high):
        a = sosfilt(
            butter(3, [low, high], fs=sr, btype="bandpass", output="sos"),
            rng.normal(size=len(t)),
        )
        return a / a.std()

    def play(start, x, pan=0):
        i = round(start * sr)
        x = x[: len(out) - i]
        out[i : i + len(x)] += x[:, None] * np.sqrt([1 - pan, 1 + pan])

    t = np.arange(len(out)) / sr
    env = np.interp(
        t,
        [
            0,
            2,
            5.7,
            6,
            7.5,
            12,
            19,
            26,
            29.5,
            31,
            34,
            39,
            39.4,
            41,
            43,
            52,
            55,
            56,
            58,
            61.5,
        ],
        [
            0,
            0.7,
            0.85,
            0.1,
            0.65,
            0.25,
            1,
            0.65,
            0.03,
            0.02,
            0.7,
            1,
            0,
            0.05,
            0.55,
            0.75,
            0,
            0,
            0.55,
            0,
        ],
    )
    for side in [-1, 1]:
        play(0, env * (air(t, 440, 6700) * 0.012 + air(t, 60, 270) * 0.012), side)
    for hz in (73.42, 110, 146.83, 148.1, 220):
        play(0, env * 0.029 * np.sin(2 * np.pi * hz * t + 0.34 * np.sin(t * 2)))
    for start, hz in [
        (0, 440),
        (2, 329.63),
        (11, 293.66),
        (13, 440),
        (45.9, 440),
        (47.4, 329.63),
        (51.8, 293.66),
        (57.2, 293.66),
        (58.4, 369.99),
        (59.6, 440),
    ]:
        u = np.arange(4 * sr) / sr
        play(
            start,
            0.115
            * (1 - np.exp(-23 * u))
            * np.exp(-1.18 * u)
            * (np.sin(6.283 * hz * u) + 0.22 * np.sin(12.58 * hz * u)),
        )
    for i, k in enumerate(knocks):
        u = np.arange(sr) / sr
        hz = 156 if i // 3 == 2 else 205
        x = (1 - np.exp(-1300 * u)) * (
            0.5 * np.sin(6.283 * hz * u) * np.exp(-21 * u)
            + 0.29 * np.sin(10.44 * hz * u) * np.exp(-33 * u)
            + 0.23 * air(u, 290, 2000) * np.exp(-54 * u)
        )
        for lag, g in [(0, 1), (0.078, 0.19), (0.147, 0.09)]:
            play(
                k + lag,
                x * g * (0.42 if i >= 9 else 0.85),
                -0.44 if i // 3 == 2 else 0.38,
            )
    for k in (18.54, 33.94):
        u = np.arange(sr) / sr
        play(
            k,
            0.079
            * np.sin(np.pi * u) ** 2
            * np.sin(6.283 * (308 * u - 50 * u * u) + 3 * np.sin(44 * u))
            + 0.08 * air(u, 120, 950) * np.exp(-11 * u),
        )
    for k in (
        24.79,
        34.72,
        35.1,
        35.65,
        37.22,
        37.6,
        37.93,
        38.22,
        38.48,
        39.57,
        39.78,
        40.05,
    ):
        u = np.arange(2 * sr) / sr
        heavy = k > 39
        play(
            k,
            (0.15 if heavy else 0.095)
            * np.exp(-(2.9 if heavy else 17) * u)
            * (air(u, 48, 182) + 0.63 * air(u, 290, 2900)),
            rng.uniform(-0.6, 0.6),
        )
    Path("../cache").mkdir(exist_ok=True)
    sf.write(
        "../cache/Dastak-bed.wav",
        out / max(1, np.abs(out).max() * 1.05),
        sr,
        subtype="PCM_24",
    )


if __name__ == "__main__":
    build()
