import numpy as np
import wave
from scipy.signal import butter, sosfilt, fftconvolve

R = 48000
np.random.seed(32)
a = np.zeros((36 * R, 2))


def put(at, x, pan=0):
    i = round(at * R)
    n = min(len(x), len(a) - i)
    if n > 0:
        a[i : i + n] += x[:n, None] * np.sqrt([1 - pan, 1 + pan])


def note(at, m, d, v, kind=0, pan=0):
    t = np.arange(int(d * R)) / R
    f = 440 * 2 ** ((m - 69) / 12)
    ph = 2 * np.pi * f * t
    if kind == 0:
        x = sum(
            b * np.sin(ph * k * (1 + 0.00013 * k * k)) * np.exp(-t * 0.61 * k)
            for k, b in enumerate([0, 1, 0.48, 0.16, 0.11, 0.045])
        )
        x *= 1 - np.exp(-t * 180)
    else:
        ph += 0.0025 * f * np.sin(t * 29) * np.minimum(1, t)
        x = sum(
            (np.sin(ph * k) + 0.45 * np.sin(ph * k * 1.003)) * (0.66 ** (k - 1))
            for k in range(1, 8)
        )
        x *= np.minimum(1, t / 0.65) * np.minimum(1, (d - t) / 1.15)
    put(at, x * v * np.minimum(1, (d - t) * 6), pan)


def noise(at, d, lo, hi, v, pan=0, hit=False):
    t = np.arange(round(R * d)) / R
    x = sosfilt(
        butter(3, [lo, hi], btype="bandpass", fs=R, output="sos"),
        np.random.randn(len(t)),
    )
    put(
        at,
        v * x / np.std(x) * (np.exp(-t * 26) if hit else np.sin(t * np.pi / d) ** 2),
        pan,
    )


def boom(at, v):
    t = np.arange(2 * R) / R
    put(
        at,
        v * np.sin(2 * np.pi * (39 * t + 5 * (1 - np.exp(-28 * t)))) * np.exp(-3.7 * t),
    )
    noise(at, 0.26, 54, 310, v * 0.51, 0, True)
    noise(at, 0.58, 190, 1200, v * 0.11)


def chime(at, v, p=0):
    for j, m in enumerate([83, 90, 95]):
        note(at + j * 0.09, m, 1.28, v / (1 + j * 0.4), 0, p)


def wind(at, d, v):
    noise(at, d, 84, 353, v)
    noise(at, d, 610, 1820, v * 0.25, 0.44)


noise(0, 36, 55, 234, 0.009)
chime(0.6, 0.068)
chime(1.66, 0.094)
chime(23.44, 0.036)
chime(28.2, 0.039)
chime(34.34, 0.068)
for at in [1.62, 28.2]:
    noise(at, 0.16, 1310, 4200, 0.056, 0, True)
    note(at, 33, 1.4, 0.083)
for i in range(17):
    chime(2.88 + i * 0.164, 0.016, -0.65 + i * 0.07)
for i, m in enumerate([38, 34, 31, 33, 38, 36, 34, 31, 33, 26]):
    at = i * 2.1
    for k, p in enumerate([0, 7, 12, 15 if i not in (3, 8) else 16]):
        note(at + 0.09 * k, m + p, 3.4, 0.067 if k == 0 else 0.031, 1, (k - 1) * 0.26)
    if i < 9:
        for j in range(4):
            note(
                at + j * 0.525,
                m + [12, 19, 24, 19][j],
                1.76,
                0.057 if i < 4 else 0.039,
                0,
                0.25 * np.sin(j),
            )
for at, m in [
    (0, 74),
    (1.1, 76),
    (2.1, 77),
    (3.46, 69),
    (4.2, 70),
    (6.3, 69),
    (8.4, 65),
    (9.45, 64),
    (10.5, 62),
    (12.6, 65),
    (13.65, 64),
    (14.7, 62),
    (16.8, 61),
    (18.9, 62),
]:
    note(at, m, 2.8, 0.035, 1, -0.25)
for at in [6.23, 8.4, 10.5, 14.68, 16.79, 18.9]:
    boom(at, 0.139)
rng = np.random.default_rng(9)
for j in range(30):
    at = 6.22 + 0.397 * j
    for k in range(max(1, int(9 * min(1, (18.4 - at) / 5)))):
        hit = at + rng.random() * 0.14
        noise(hit, 0.17, 63, 385, 0.03, rng.uniform(-0.9, 0.9), True)
        noise(hit, 0.18, 650, 3200, 0.009, 0, True)
for i in range(27):
    wind(7.44 + i * 0.41, 1.26, 0.022)

for hit in [
    15.47,
    15.73,
    16.01,
    16.28,
    16.56,
    16.81,
    17.06,
    17.33,
    17.62,
    17.94,
    18.35,
    19.98,
    20.38,
    20.74,
    21.08,
    21.46,
    21.81,
    22.86,
    23.18,
    24.98,
    25.34,
    25.69,
    26.64,
    26.88,
    27.12,
    27.72,
    29.16,
    29.68,
    30.21,
]:
    noise(hit, 0.18, 87, 368, 0.049, 0, True)
    noise(hit, 0.14, 1200, 3500, 0.016, 0, True)
noise(18.36, 0.21, 300, 1400, 0.065, 0, True)
noise(19.87, 0.22, 780, 3800, 0.073, 0.18, True)
wind(20.94, 1.6, 0.052)
wind(24, 0.51, 0.016)
wind(25.35, 1.7, 0.013)
wind(27.08, 0.61, 0.026)
noise(27.4, 0.14, 450, 2100, 0.043, 0, True)
note(27.42, 76, 0.68, 0.046)
wind(30.55, 1.45, 0.059)
note(30.64, 26, 3.17, 0.064, 1)
note(31.01, 33, 2.86, 0.029, 1, 0.35)
for j in range(2):
    t = np.arange(2 * R) / R
    h = np.random.randn(len(t)) * np.exp(-t * 2.7) * (t > 0.04)
    a[:, j] += fftconvolve(a[:, j], h / np.linalg.norm(h))[: len(a)] * 0.38
a *= np.minimum(1, np.arange(len(a))[::-1] / (R * 0.64))[:, None]
a = np.tanh(a * 1.86)
with wave.open("score.wav", "wb") as f:
    f.setparams((2, 2, R, 0, "NONE", ""))
    f.writeframes((a * 30800).astype("<i2").tobytes())
