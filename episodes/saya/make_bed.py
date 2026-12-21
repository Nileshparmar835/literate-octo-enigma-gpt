"""Original sound bed for साया. Run from the checkout root: python episodes/saya/make_bed.py

One event list drives everything. Shot times come from cache/saya/shots.json, so the
sound follows the picture. The recurring sound of the film is the sparrow: a bright
two-note chirp in the morning world that is missing once the bird is found dead and
only returns in the last shot. A low tritone sits under the room at night.
"""

import json, wave
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt

sr = 44100
rng = np.random.default_rng(1218)
root = Path(__file__).resolve().parents[2]
shots = json.loads((root / "cache/saya/shots.json").read_text())
T = {s["scene"]: s["first"] / 30 for s in shots}
E = {s["scene"]: s["endExclusive"] / 30 for s in shots}
with wave.open(str(root / "episodes/saya/take-Voice.wav")) as w:
    D = w.getnframes() / w.getframerate()
N = round(D * sr)
out = np.zeros((N, 2))
tt = np.arange(N) / sr


def noise(n, lo, hi, order=3):
    x = rng.normal(size=n)
    sos = butter(order, [lo, hi], fs=sr, btype="bandpass", output="sos")
    y = sosfilt(sos, x)
    return y / (y.std() + 1e-9)


def put(t0, x, pan=0.0, g=1.0):
    i = round(t0 * sr)
    if i >= N or i + len(x) <= 0:
        return
    a = max(0, -i)
    x = x[a:][: N - max(i, 0)]
    i = max(i, 0)
    out[i : i + len(x), 0] += x * g * np.sqrt((1 - pan) / 2)
    out[i : i + len(x), 1] += x * g * np.sqrt((1 + pan) / 2)


def env_pts(pts):
    xs, ys = zip(*pts)
    return np.interp(tt, xs, ys)


def burst(dur, lo, hi, attack=0.005, decay=12, amp=1.0):
    n = int(dur * sr)
    u = np.arange(n) / sr
    return noise(n, lo, hi) * (1 - np.exp(-u / attack)) * np.exp(-decay * u) * amp


def swell(dur, lo, hi, peak=0.5, amp=1.0):
    n = int(dur * sr)
    u = np.linspace(0, 1, n)
    return noise(n, lo, hi) * np.sin(np.pi * u ** (1 / (2 * peak + 0.001) if peak < 0.5 else 1)) ** 2 * amp


def sweep(dur, f0, f1, amp=1.0, width=0.6, pan_to=None):
    n = int(dur * sr)
    u = np.linspace(0, 1, n)
    base = rng.normal(size=n)
    out_ = np.zeros(n)
    # crude moving band: crossfade a few fixed bands
    freqs = np.geomspace(f0, f1, 6)
    for k, f in enumerate(freqs):
        sos = butter(2, [f * (1 - width / 2), f * (1 + width / 2)], fs=sr, btype="bandpass", output="sos")
        band = sosfilt(sos, base)
        centre = k / 5
        out_ += band * np.exp(-((u - centre) ** 2) / 0.02)
    out_ /= out_.std() + 1e-9
    return out_ * np.sin(np.pi * u) ** 1.5 * amp


def tone(dur, f, amp=1.0, attack=0.05, release=0.5, vib=0.0, harm=(1.0, 0.3, 0.12)):
    n = int(dur * sr)
    u = np.arange(n) / sr
    ph = 2 * np.pi * f * u + vib * np.sin(2 * np.pi * 5 * u)
    x = sum(h * np.sin(ph * (k + 1)) for k, h in enumerate(harm))
    e = np.minimum(1, u / attack) * np.minimum(1, (dur - u) / release)
    return x * e * amp


def chirp(f0=3600, f1=4800, dur=0.09, amp=0.5, sweepdir=1):
    n = int(dur * sr)
    u = np.linspace(0, 1, n)
    f = f0 + (f1 - f0) * u ** (0.7 if sweepdir > 0 else 1.4)
    ph = 2 * np.pi * np.cumsum(f) / sr
    return (np.sin(ph) + 0.3 * np.sin(2 * ph)) * np.sin(np.pi * u) ** 1.2 * amp


def sparrow(t0, pan=0.0, g=1.0, droop=0.0):
    """Two bright notes, the last a little lower, like a house sparrow."""
    put(t0, chirp(3300 - 600 * droop, 4300 - 900 * droop, 0.085, 0.5), pan, g)
    put(t0 + 0.13, chirp(4300 - 900 * droop, 3000 - 600 * droop, 0.11, 0.42), pan, g)


def bird(t0, f=2600, pan=0.0, g=1.0):
    put(t0, chirp(f, f * 1.35, 0.14, 0.4), pan, g)
    put(t0 + 0.19, chirp(f * 1.35, f * 0.9, 0.12, 0.35), pan, g)


def thump(t0, f=58, amp=1.0, decay=14, pan=0.0):
    u = np.arange(int(0.6 * sr)) / sr
    x = np.sin(2 * np.pi * (f + 40 * np.exp(-60 * u)) * u) * np.exp(-decay * u)
    put(t0, x * amp, pan)


def knock(t0, f=170, amp=1.0, pan=0.0):
    u = np.arange(int(0.4 * sr)) / sr
    x = np.sin(2 * np.pi * f * u) * np.exp(-26 * u) + 0.5 * np.sin(2 * np.pi * f * 2.4 * u) * np.exp(-38 * u)
    k = burst(0.12, 400, 2600, 0.001, 45)
    x[: len(k)] += 0.5 * k
    put(t0, x * amp * 0.6, pan)


def step(t0, amp=0.5, pan=0.0):
    thump(t0, 95, amp * 0.5, 30, pan)
    put(t0, burst(0.12, 500, 2400, 0.001, 38, amp * 0.28), pan)


def heart(t0, t1, bpm0, bpm1, amp):
    t = t0
    while t < t1:
        k = (t - t0) / max(1e-6, t1 - t0)
        bpm = bpm0 + (bpm1 - bpm0) * k
        a = amp * (0.5 + 0.5 * np.sin(np.pi * min(1, (t - t0) / 1.0))) * min(1, (t1 - t) / 0.6 + 0.3)
        thump(t, 52, a, 22)
        thump(t + 0.27 * 60 / bpm * 1.9, 46, a * 0.7, 26)
        t += 60 / bpm


def crackle(t0, t1, rate, amp):
    t = t0
    while t < t1:
        t += rng.exponential(1 / rate)
        put(t, burst(rng.uniform(0.01, 0.03), 1200, 6500, 0.0008, rng.uniform(70, 200), amp * rng.uniform(0.3, 1)),
            rng.uniform(-0.3, 0.3))


def tick(t0, amp=0.5, pan=0.3):
    u = np.arange(int(0.05 * sr)) / sr
    x = np.sin(2 * np.pi * 1800 * u) * np.exp(-130 * u)
    k = burst(0.03, 2000, 8000, 0.0005, 150)
    x[: len(k)] += 0.4 * k
    put(t0, x * amp, pan)


# ---------------------------------------------------------------- beds
wind = noise(N, 160, 900)
air = noise(N, 40, 220, 2)
hiss = noise(N, 3000, 9000)
lfo = 0.6 + 0.4 * np.sin(2 * np.pi * 0.11 * tt + 1.0)

# night wind outside at the very start, then room air
w_env = env_pts([(0, 0.55), (3.6, 0.4), (5.7, 0.14), (7.6, 0.1), (13.9, 0.05), (24, 0.04), (24.4, 0.12), (32.3, 0.03),
                 (35.8, 0.04), (54.4, 0.05), (56.0, 0.5), (57.5, 0.22), (60.7, 0.08), (77.8, 0.16), (84.5, 0.14), (D, 0.0)])
put(0, wind * w_env * lfo * 0.07, -0.4)
put(0, np.roll(wind, 9000) * w_env * lfo * 0.07, 0.4)
put(0, air * env_pts([(0, 0.2), (5.7, 0.35), (60.7, 0.45), (64.7, 0.2), (D, 0.15)]) * 0.04, 0)

# tritone under the night room: D2 and Ab2
dr = env_pts([(13.9, 0), (14.8, 0.18), (18, 0.45), (21, 0.3), (24.3, 0.05), (24.4, 0), (40.0, 0), (41.5, 0.25),
              (44.3, 0.5), (47.6, 0.75), (54.4, 0.75), (54.5, 0), (D, 0)])
put(0, (np.sin(2 * np.pi * 73.42 * tt + 0.3 * np.sin(tt * 1.7)) + 0.8 * np.sin(2 * np.pi * 103.83 * tt)) * dr * 0.05, 0)
# thin shimmer on the apparition
sh = env_pts([(16.4, 0), (17.5, 0.5), (20, 0.8), (21, 0), (44.3, 0), (46, 0.8), (47.6, 0.5), (54.4, 0.5), (54.5, 0), (D, 0)])
put(0, np.sin(2 * np.pi * (2093 + 60 * np.sin(tt * 0.9)) * tt) * sh * (0.5 + 0.5 * np.sin(2 * np.pi * 3.1 * tt)) * 0.012, 0.3)

# ------------------------------------------------------------- events
# 0 exterior night
put(1.0, tone(0.5, 400, 0.04, 0.05, 0.3, 4, (1, 0.2)), -0.5)
put(1.55, tone(0.7, 340, 0.04, 0.05, 0.5, 4, (1, 0.2)), -0.5)

# stairs, door and chores
for k in range(6):
    step(T["stairs"] + 0.12 + k * 0.33, 0.55 - 0.03 * k, -0.3 + 0.1 * k)
put(T["enter"] + 0.02, sweep(0.7, 200, 520, 0.9, 0.35) * 0.1, -0.5)
put(T["enter"] + 0.12, tone(0.6, 165, 0.05, 0.1, 0.3, 30, (1, 0.5, 0.3)), -0.5)
for k in range(3):
    step(T["enter"] + 0.55 + k * 0.4, 0.4, -0.5 + 0.2 * k)
put(T["window_close"] + 0.25, sweep(1.2, 700, 1800, 0.8, 0.3) * 0.045, 0.6)
thump(T["window_close"] + 1.3, 80, 0.45, 28, 0.6)
knock(T["window_close"] + 1.38, 900, 0.18, 0.6)
knock(T["window_close"] + 1.5, 1300, 0.12, 0.6)
for k, dt in enumerate((0.2, 0.55, 0.95)):
    put(T["vent_stuff"] + dt, burst(0.25, 600, 3500, 0.03, 9, 0.18), 0.55)
thump(T["vent_stuff"] + 1.3, 70, 0.25, 26, 0.55)
put(T["hang_coat"] + 0.25, sweep(0.35, 500, 4000, 0.9, 0.5) * 0.12, -0.1)
knock(T["hang_coat"] + 1.15, 260, 0.5, -0.1)
put(T["hang_coat"] + 1.25, burst(0.5, 300, 2000, 0.05, 7, 0.1), -0.1)
put(T["brazier_light"] + 0.15, burst(0.4, 2000, 7500, 0.12, 5, 0.22), -0.2)
put(T["brazier_light"] + 0.55, swell(0.55, 100, 1600, 0.3, 0.26), -0.2)
crackle(T["brazier_light"] + 0.6, 64.7, 9, 0.07)

# the room at night
heart(T["eyes_open"] - 0.4, 24.3, 62, 100, 0.32)
put(T["eyes_open"] + 0.75, swell(0.7, 700, 2600, 0.4, 1.0) * 0.07, 0)
put(T["corner_reveal"] + 0.9, sweep(1.0, 120, 260, 0.9, 0.5) * 0.09, -0.6)
for k in range(5):
    put(T["tall_shape"] + 0.1 + k * 1.2 / 1.0, swell(0.95, 260, 900, 0.5, 1.0) * 0.07 * (0.5 + 0.5 * (-1) ** k), -0.55)
put(T["fear_face"] + 0.35, burst(0.45, 500, 2800, 0.02, 8, 0.15), 0.4)
put(T["headache"], np.sin(2 * np.pi * 4100 * np.arange(int(2.0 * sr)) / sr) * np.sin(np.linspace(0, np.pi, int(2.0 * sr))) * 0.03, 0)
for k in range(3):
    put(T["flame_dim"] + 0.55 + k * 0.38, burst(0.2, 400, 2400, 0.03, 14, 0.09), 0.5)

# morning world: birds, then the hush
bird(T["morning_door"] + 0.4, 2300, 0.7, 0.35)
bird(T["morning_door"] + 1.5, 2900, -0.6, 0.3)
put(T["legend"] + 0.1, swell(1.9, 500, 2400, 0.5, 1.0) * 0.07 * (0.6 + 0.4 * np.sin(np.linspace(0, 20, int(1.9 * sr)))), -0.3)
put(T["legend"] + 0.1, tone(2.0, 220, 0.015, 0.4, 0.9, 6, (1, 0.5, 0.25)), 0.3)
sparrow(T["chhotu_sad"] + 0.2, 0.7, 0.25, 0.0)
thump(T["sparrow_close"] + 0.9, 56, 0.35, 12)
put(T["sparrow_close"] + 0.4, tone(1.4, 55, 0.02, 0.3, 0.6), 0)

# the lamp that cannot breathe
for k, dt in enumerate((0.3, 0.9, 1.25, 1.8)):
    put(T["flame_gutter"] + dt, burst(0.22, 300, 2200, 0.03, 12, 0.1 + 0.02 * k), 0.5)
for k in range(2):
    put(T["flame_gutter"] + 0.1 + 1.2 * k, swell(1.0, 250, 900, 0.5, 1.0) * 0.06, 0)
heart(T["heavy_eyes"] - 0.1, T["third_night"], 62, 56, 0.34)
for k in range(5):
    tick(T["third_night"] + 0.1 + k * 1.0, 0.32 if k % 2 == 0 else 0.22, 0.35)
for k in range(3):
    put(T["third_night"] + 0.3 + k * 0.5, burst(0.14, 2200, 6500, 0.004, 25, 0.12), 0.1)
thump(T["resolve"] + 1.0, 68, 0.38, 9)
tick(T["resolve"] + 0.1, 0.2, 0.35)
tick(T["resolve"] + 1.1, 0.2, 0.35)

# the thing comes closer; the floor turns
heart(T["approach"] - 0.05, T["smash"], 96, 156, 0.46)
put(T["approach"], sweep(1.7, 260, 3200, 0.9, 0.5) * 0.05, -0.3)
for k, dt in enumerate((0.15, 0.85)):
    put(T["dizzy_face"] + dt, sweep(0.9, 300, 2400, 0.9, 0.5) * 0.06, -0.8 + 1.6 * k)
put(T["dizzy_face"], np.sin(2 * np.pi * 3500 * np.arange(int(1.5 * sr)) / sr) * np.sin(np.linspace(0, np.pi, int(1.5 * sr))) * 0.03, 0)

# crawling, the high latch, the lota
for k in range(2):
    put(T["crawl"] + 0.1 + k * 0.9, burst(0.55, 250, 1600, 0.12, 4.5, 0.2), 0.3 - 0.35 * k)
    put(T["crawl"] + 0.45 + k * 0.9, swell(0.45, 500, 1900, 0.5, 1.0) * 0.07, -0.2)
knock(T["latch_high"] + 0.5, 140, 0.4, -0.7)
knock(T["latch_high"] + 1.05, 150, 0.4, -0.7)
put(T["latch_high"] + 0.3, swell(0.5, 400, 1500, 0.5, 1.0) * 0.06, -0.5)
for f, g in ((1250, 0.18), (1870, 0.1), (2760, 0.06)):
    u = np.arange(int(0.9 * sr)) / sr
    put(T["lota_grab"] + 0.95, np.sin(2 * np.pi * f * u) * np.exp(-6 * u) * g, -0.2)
put(T["lota_grab"] + 0.95, burst(0.08, 1200, 5000, 0.001, 70, 0.14), -0.2)
put(T["throw"] + 0.1, burst(0.35, 300, 1800, 0.08, 7, 0.14), -0.5)
put(T["throw"] + 0.75, sweep(0.75, 500, 3000, 0.9, 0.5) * 0.11, 0.0)

# GLASS: the biggest sound in the film
ts = T["smash"] + 0.03
put(ts, burst(1.1, 1800, 9500, 0.0008, 4.6, 1.0), 0.6)
put(ts, burst(0.25, 200, 2200, 0.0008, 14, 0.8), 0.6)
for f, g in ((1180, 0.28), (1770, 0.16), (2540, 0.1)):
    u = np.arange(int(1.2 * sr)) / sr
    put(ts + 0.01, np.sin(2 * np.pi * f * u) * np.exp(-5 * u) * g, 0.4)
for k in range(24):
    dt = 0.08 + rng.exponential(0.16) * (1 + k / 8)
    f = rng.uniform(2400, 7600)
    u = np.arange(int(0.06 * sr)) / sr
    put(ts + dt, np.sin(2 * np.pi * f * u) * np.exp(-90 * u) * rng.uniform(0.1, 0.35), rng.uniform(-0.8, 0.9))
put(ts + 0.1, burst(0.6, 30, 160, 0.01, 6, 0.7), 0)

# the air rushes in
put(T["air_rush"] - 0.1, swell(1.9, 220, 3200, 0.28, 1.0) * 0.55, -0.2)
put(T["air_rush"] - 0.1, np.roll(swell(1.9, 220, 3200, 0.28, 1.0), 4000) * 0.55, 0.2)
put(T["air_rush"] + 0.15, swell(0.7, 120, 1500, 0.3, 1.0) * 0.18, 0.2)
fl = np.arange(int(1.2 * sr)) / sr
put(T["air_rush"] + 0.3, noise(len(fl), 200, 1600) * (0.5 + 0.5 * np.sin(2 * np.pi * 9 * fl)) * np.exp(-1.6 * fl) * 0.18, -0.3)

# the coat comes down
knock(T["figure_falls"] + 0.45, 210, 0.35, -0.2)
put(T["figure_falls"] + 0.7, sweep(0.9, 1800, 400, 0.9, 0.5) * 0.09, -0.1)
thump(T["figure_falls"] + 1.55, 52, 0.9, 11, -0.1)
put(T["figure_falls"] + 1.55, burst(0.7, 120, 1200, 0.01, 6, 0.28), -0.1)
put(T["coat_on_floor"] + 0.3, burst(0.9, 600, 3000, 0.08, 4, 0.08), -0.2)

# relief and then the explanation
put(T["reveal_wide"] + 0.2, swell(1.0, 400, 1800, 0.35, 1.0) * 0.13, 0.4)
warm = env_pts([(60.7, 0), (62.5, 0.5), (66, 0.35), (67, 0), (D, 0)])
put(0, (np.sin(2 * np.pi * 110 * tt) + 0.6 * np.sin(2 * np.pi * 164.8 * tt) + 0.3 * np.sin(2 * np.pi * 220 * tt)) * warm * 0.03, 0)
bird(T["reveal_wide"] + 1.6, 3100, 0.6, 0.15)
put(T["compare"] + 0.2, sweep(1.1, 200, 2400, 0.9, 0.6) * 0.07, 0.0)
put(T["doctor_say"], noise(int(2.3 * sr), 90, 160, 2) * 0.05, 0)
knock(T["doctor_say"] + 1.2, 800, 0.08, 0.3)
gas = env_pts([(T["cutaway_a"], 0), (T["cutaway_a"] + 1.4, 1), (T["no_smell"], 0.4), (T["no_smell"] + 0.6, 0), (D, 0)])
put(0, hiss * gas * 0.06, 0)
for dt in (0.45, 1.25):
    put(T["no_smell"] + dt, swell(0.35, 900, 4200, 0.4, 1.0) * 0.12, 0.0)
rg = env_pts([(T["blur_vision"], 0), (T["blur_vision"] + 1.0, 1), (T["blur_vision"] + 2.1, 0), (D, 0)])
put(0, np.sin(2 * np.pi * (3800 + 220 * np.sin(tt * 3)) * tt) * rg * 0.024, 0)
put(T["blur_vision"], tone(2.2, 160, 0.03, 0.5, 0.8, 12, (1, 0.5)), 0)

# the mine: drips, a canary that goes quiet
put(T["mine_cage"], noise(int(2.2 * sr), 35, 130, 2) * 0.12, 0)
for dt, f in ((0.25, 1250), (0.95, 1480), (1.6, 1120)):
    u = np.arange(int(0.5 * sr)) / sr
    for r, g in ((0, 1), (0.21, 0.4), (0.43, 0.18)):
        put(T["mine_cage"] + dt + r, np.sin(2 * np.pi * f * u) * np.exp(-24 * u) * 0.12 * g, 0.3)
for k, (dt, g, dr_) in enumerate(((0.2, 0.5, 0.0), (0.55, 0.4, 0.3), (1.0, 0.28, 0.7))):
    sparrow(T["mine_cage"] + dt, 0.55, g, dr_)

# the dead sparrow: silence, and one wind
put(T["sparrow_link"], noise(int(2 * sr), 300, 900) * np.linspace(0.02, 0.07, int(2 * sr)) * 0.5, 0.2)

# window open: air, people, and finally the bird
bw = env_pts([(T["window_open"], 0), (T["window_open"] + 0.8, 1), (T["final_wide"] + 1.5, 0.7), (T["final_ext"], 0.5), (D, 0)])
put(0, wind * bw * 0.05, 0.3)
put(T["window_open"] + 0.2, tone(3.0, 110, 0.025, 0.8, 1.4, 5, (1, 0.5, 0.2)), 0)
put(T["window_open"] + 0.2, tone(3.0, 164.81, 0.018, 1.0, 1.4, 5, (1, 0.4)), 0)
bird(T["window_open"] + 1.2, 2500, -0.5, 0.22)
bird(T["aunt_peg"] + 0.6, 3000, 0.6, 0.25)
bird(T["final_wide"] + 0.5, 2700, -0.4, 0.3)
sparrow(T["final_wide"] + 1.7, 0.5, 0.4)
sparrow(T["final_ext"] + 0.2, 0.0, 0.85)
sparrow(T["final_ext"] + 0.75, 0.1, 0.75)
sparrow(T["final_ext"] + 1.25, -0.1, 0.65)
put(0, (np.sin(2 * np.pi * 220 * tt) + 0.5 * np.sin(2 * np.pi * 277.18 * tt) + 0.4 * np.sin(2 * np.pi * 329.63 * tt))
    * env_pts([(T["final_wide"], 0), (T["final_wide"] + 1.0, 0.5), (D - 0.8, 0.3), (D, 0)]) * 0.012, 0)

# delivery: peak 0.95, fade the last half second, exact length
fade = np.clip((D - tt) / 0.5, 0, 1)
out *= fade[:, None]
out = np.tanh(out * 7.0 / np.abs(out).max()) / np.tanh(7.0) * 0.95
sf.write(root / "episodes/saya/bed.wav", out, sr, subtype="PCM_24")
print("bed", len(out) / sr, "s; peak", np.abs(out).max().round(3), "rms dB", round(20 * np.log10(np.sqrt((out**2).mean())), 1))
