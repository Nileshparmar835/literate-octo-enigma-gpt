import numpy as np, json, wave
from scipy.signal import butter, sosfilt
from math import pi

np.random.seed(8)
sr = 44100
starts=np.cumsum([0]+[round(x["seconds"]*30) for x in json.load(open("episode.json"))])

cuts = starts / 30
length = cuts[-1]
print(length, cuts)
a = np.zeros((round(length * sr), 2))


def add(start, y, amp=0.1, pan=0):
    start = round(start * sr)
    if start >= len(a):
        return
    y = y[: len(a) - start]
    p = np.broadcast_to(pan, len(y)) if np.isscalar(pan) else pan[: len(y)]
    a[start : start + len(y), 0] += y * amp * np.sqrt(1 - p)
    a[start : start + len(y), 1] += y * amp * np.sqrt(1 + p)


def secs(d):
    return np.arange(round(sr * d)) / sr


def noise(t, f, h):
    y = sosfilt(
        butter(2, [f, h], fs=sr, btype="bandpass", output="sos"),
        np.random.randn(len(t)),
    )
    return y / np.std(y)


def note(at, n, d, amp, kind=0, pan=0):
    t = secs(d)
    f = 293.665 * 2 ** (n / 12)
    p = 2 * pi * f * t
    if kind == 0:
        y = sum(
            np.sin(p * k * (1 + 0.00012 * k)) * np.exp(-t * (4 + k * 1.3)) / k
            for k in range(1, 7)
        )
    elif kind == 1:
        p += 0.5 * np.sin(2 * pi * t * 5) - 1.6 * np.exp(-t * 49)
        y = (
            np.sin(p)
            + 0.17 * np.sin(2 * p)
            + 0.06 * np.sin(3 * p)
            + 0.013 * noise(t, 1800, 4900)
        ) * (1 - np.exp(-44 * t))
    else:
        y = (np.sin(p) + 0.25 * np.sin(p * 2)) * np.exp(-t * 4)
    y *= np.minimum(1, t * 400) * np.minimum(1, (d - t) * (18 if kind == 1 else 100))
    add(at, y, amp, pan)
    if kind != 2:
        for delay in range(1, 4):
            add(at + 0.17 * delay, y, amp * 0.29**delay, -pan)


beat = 0.48
seq = [0, 4, 7, 9, 12, 9, 7, 4, 2, 7, 9, 14, 12, 9, 7, 2]
mel = [
    [7, 9, 12, 14, 12, 9, 7, 4],
    [2, 4, 7, 9, 7, 4, 2, 0],
    [12, 14, 16, 19, 16, 14, 12, 9],
    [7, 4, 2, 4, 7, 2, 0, 0],
]
for i, s in enumerate(np.arange(0, length - 0.45, beat / 2)):
    if i % 2 == 0:
        note(s, [-12, -12, -17, -17, -15, -15, -17, -17][i // 2 % 8], 0.47, 0.094, 2)
    note(s, seq[i % 16] + (12 if i % 4 == 3 else 0), 0.53, 0.065, 0, (-1) ** i * 0.31)
    if i % 32 < 16 and i % 2 == 0:
        note(
            s,
            mel[i // 32 % 4][i % 16 // 2] + (12 if i < 32 else 0),
            0.43 if i % 8 != 6 else 0.33,
            0.058,
            1,
            0.12,
        )
    t = secs(0.31)
    phase = 2 * pi * (89 * t - 1.45 * np.exp(-t * 31))
    if i % 4 in [0, 3]:
        add(
            s,
            (np.sin(phase) + 0.32 * np.sin(phase * 2.03)) * np.exp(-15 * t),
            0.145 if i % 4 == 0 else 0.081,
        )
    if i % 4 == 2 or i % 8 == 5:
        add(
            s,
            (
                np.sin(t * 2 * pi * 308)
                + 0.52 * np.sin(t * 2 * pi * 466)
                + 0.47 * noise(t, 600, 3600)
            )
            * np.exp(-26 * t),
            0.081,
            -0.16,
        )
    add(s, noise(t, 6800, 12000) * np.exp(-t * 54), 0.015 if i % 2 else 0.009, 0.33)
# Shape the music around the mystery.
tt = secs(length)
a *= np.interp(
    tt,
    [0, 3, 18.7, 21, 26, 29, 30, 34, 41, 47, 49.5],
    [0.94, 1, 0.94, 0.52, 0.25, 0.34, 0.62, 1, 0.84, 1, 0.6],
)[:, None]
for i in [1, 4, 6, 8, 10, 14, 16, 18, 21, 24]:
    t = secs(0.46)
    add(
        cuts[i] - 0.22,
        noise(t, 273, 2144) * np.sin(pi * t / 0.46) ** 4,
        0.044,
        1.5 * t / 0.46 - 0.75,
    )
for l, h, fr, vol in [
    (2, 4, 66, 0.044),
    (4, 6, 92, 0.056),
    (6, 8, 51, 0.044),
    (8, 10, 72, 0.058),
    (10, 13, 79, 0.049),
    (16, 20, 68, 0.049),
    (20, 21, 85, 0.05),
    (21, 23, 62, 0.052),
]:
    t = secs(cuts[h] - cuts[l])
    u = t / t[-1]
    freq = fr * (1 + 0.35 * u + 0.1 * np.sin(u * 11))
    if l == 10:
        freq *= 1 - 0.6 * u
    p = np.cumsum(2 * pi * freq / sr)
    add(
        cuts[l],
        (sum(0.74**i * np.sin(p * i) for i in range(1, 7)) + 0.23 * noise(t, 85, 510))
        * np.sin(pi * u) ** 0.54,
        vol,
        0.75 * u - 0.42,
    )
for start in [4.66, 4.91, 16.11, 42.99, 43.25]:
    t = secs(0.178)
    add(
        start,
        (np.sin(t * 2571) + 0.75 * np.sin(t * 3254)) * np.sin(pi * t / 0.178) ** 0.4,
        0.061,
        0.14,
    )
for s in np.arange(20.6, 27.8, 0.68):
    t = secs(0.61)
    add(
        s,
        sum(np.sin(2 * pi * f * t) for f in [874, 1257, 1738]) * np.exp(-7 * t),
        0.038,
        -0.29,
    )
for start, d in [(25.36, 3.45), (32.52, 5.24)]:
    t = secs(d)
    add(
        start,
        (noise(t, 70, 580) + 0.35 * noise(t, 870, 3700)) * np.sin(pi * t / d) ** 0.84,
        0.055,
        0.82 * np.cos(t / d * pi),
    )
    for j in np.arange(0, d - 0.16, 0.245):
        b = secs(0.158)
        add(start + j, (noise(b, 145, 1440) + np.sin(781 * b)) * np.exp(-b * 38), 0.078)
    b = secs(1.59)
    add(
        start,
        sum(np.sin(2 * pi * (b * f - 7 * b * b)) for f in [274, 346, 416])
        * np.sin(pi * b / 1.59) ** 0.6,
        0.042,
    )
t = secs(0.77)
add(
    23.47,
    noise(t, 1500, 4800) * np.sin(pi * t / 0.77) * 0.57
    + np.sin(2 * pi * (1287 * t - 380 * t * t)) * np.sin(pi * t / 0.77),
    0.046,
)
for start in [2.8, 3.05, 3.46, 8.3, 8.72, 35.6, 36.12, 46, 46.44]:
    t = secs(0.246)
    add(
        start,
        np.sin(2 * pi * (1770 * t + 1440 * t * t) + 4 * np.sin(41 * t))
        * np.sin(pi * t / 0.246) ** 2,
        0.026,
        -0.33,
    )
for j, f in enumerate([0, 4, 7, 12, 16, 19, 24]):
    note(48.14 + j * 0.116, f, 0.7, 0.099, 0, j * 0.2 - 0.61)
a *= (
    np.clip(secs(length) * 18, 0, 1)[:, None]
    * np.clip((length - secs(length)) / 0.61, 0, 1)[:, None]
)
a = np.tanh(2.1 * a)
a *= 0.90 / abs(a).max()
with wave.open("mela.wav", "wb") as w:
    w.setparams((2, 2, sr, len(a), "NONE", "NONE"))
    w.writeframes((a * 32767).astype("<i2").tobytes())
