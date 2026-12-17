"""Original hotel lobby ambience, telephone and impact for the short audition."""

import soundfile as sf, numpy as np
from scipy.signal import butter, sosfilt

x, sr = sf.read("Kamra-Zero-Voice.wav")
t = np.arange(len(x)) / sr
rng = np.random.default_rng(49)


def band(x, l, h):
    return sosfilt(butter(2, [l, h], fs=sr, btype="band", output="sos"), x)


def env(a, b, w=0.1):
    return np.minimum(1, np.maximum(0, np.minimum(t - a, b - t) / w))


phone = env(5.25, 9.5)
x = x * (1 - phone) + phone * (0.27 * x + band(x, 330, 3600) * 1.08)
room = band(rng.normal(size=len(t)), 110, 560) * 0.014
for j in [49, 49.6, 98, 148]:
    room += 0.008 * np.sin(2 * np.pi * j * t + 0.26 * np.sin(3 * t))
for a in (2.29, 2.64):
    u = t - a
    room += (
        env(a, a + 0.32, 0.028)
        * (0.031 * np.sin(u * 2 * np.pi * 445) + 0.044 * np.sin(u * 2 * np.pi * 510))
        * (0.77 + 0.23 * np.sin(131 * u))
    )
for a in (3.05, 9.52, 9.72, 10.08, 15.52):
    u = np.maximum(0, t - a)
    vol = 0.17 if a == 15.52 else 0.085
    room += (
        (t >= a)
        * vol
        * (
            np.sin(2 * np.pi * u * (63 + 88 * np.exp(-29 * u)))
            + 0.55 * np.sin(2 * np.pi * 333 * u) * np.exp(-55 * u)
        )
        * np.exp(-(3 if a > 15 else 16) * u)
    )
echo = band(x, 260, 3200)
channels = []
for pan in [-1, 1]:
    v = x + room
    for k, delay in enumerate([0.057, 0.109, 0.168, 0.246, 0.342]):
        n = int(sr * (delay + 0.004 * pan * (k % 3)))
        v[n:] += echo[:-n] * (0.064 * 0.69**k)
    channels.append(v * env(0, 16.79, 0.12))
a = np.stack(channels, axis=1)
sf.write("Kamra-Zero-Teaser.wav", a * 0.90 / np.max(abs(a)), sr)
