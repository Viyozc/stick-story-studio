import numpy as np
import wave
from scipy.signal import butter, sosfilt, fftconvolve

R = 48000
np.random.seed(32)
a = np.zeros((22 * R, 2))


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


def signal(at, f, p):
    for j in range(3):
        t = np.arange(int(R * 0.39)) / R
        put(
            at + 0.081 * j,
            0.034
            * np.sin(2 * np.pi * f * (j + 1) * t)
            * np.exp(-12 * t)
            * np.minimum(1, 900 * t),
            p,
        )


def horn(at, m, d, v, pan):
    t = np.arange(int(d * R)) / R
    f = 440 * 2 ** ((m - 69) / 12)
    angle = 2 * np.pi * f * (t - 0.004 * np.sin(3 * t))
    x = sum(np.sin(angle * j) * j ** (-1.13) for j in range(1, 12))
    put(at, v * x * np.minimum(1, t * 6) * np.minimum(1, (d - t) * 1.8), pan)


noise(0, 22, 34, 194, 0.044)
noise(0, 22, 440, 1640, 0.01)
for at in (0, 2.92, 5.07, 7.24, 10.54, 12.7, 14.77, 17.07, 19.65, 21.21):
    boom(at, 0.22 if at in [0, 5.07, 14.77, 17.07, 21.21] else 0.145)
for i, m in enumerate([38, 37, 34, 33, 38, 41, 40, 37, 34, 33, 26]):
    at = i * 2
    note(at, m, 3, 0.057, 1, -0.33)
    note(at, m + 7, 2.7, 0.039, 1, 0.34)
    if i in [0, 1, 3, 6, 8, 9, 10]:
        horn(at, m, 2.41, 0.059, -0.3)
        horn(at + 0.05, m + 12, 2.25, 0.029, 0.39)
    for j in range(4):
        note(at + j * 0.5, m + [12, 19, 24, 19][j], 0.67, 0.038, 0, (-1) ** j * 0.58)
for i, at in enumerate(
    [0.22, 1.73, 3.23, 5.08, 7.14, 8.63, 10.18, 13.71, 15.72, 16.24, 16.76, 18.5, 19.41]
):
    signal(at, [439, 587, 659][i % 3], [-0.67, 0, 0.67][i % 3])
rng = np.random.default_rng(13)
at = 0.11
j = 0
while at < 21.8:
    for k in range(7):
        start = at + rng.uniform(0, 0.091)
        pan = rng.uniform(-0.91, 0.91)
        noise(start, 0.2, 72, 400, 0.033, pan, True)
        noise(start, 0.11, 760, 3600, 0.012, pan, True)
    if j % 2 == 0:
        noise(at, 0.35, 39, 115, 0.058)
    at += 0.5 / (1.38 if at < 10 else 1.85 if at < 17 else 2.31)
    j += 1
for i in range(32):
    at = rng.uniform(0.1, 21.1)
    noise(at, 0.87, 240, 890, 0.019 if 6 < at < 12 else 0.009, rng.uniform(-0.96, 0.96))
for at in [4.42, 6.69, 10.52, 13.63, 16.18, 18.34, 20.05]:
    noise(at, 1.65, 130, 960, 0.039)
for j in range(2):
    t = np.arange(2 * R) / R
    h = np.random.randn(len(t)) * np.exp(-t * 2.5) * (t > 0.04)
    a[:, j] += fftconvolve(a[:, j], h / np.linalg.norm(h))[: len(a)] * 0.34
a *= np.minimum(1, np.arange(len(a))[::-1] / (R * 0.36))[:, None]
a = np.tanh(a * 1.88)
with wave.open("score.wav", "wb") as f:
    f.setparams((2, 2, R, 0, "NONE", ""))
    f.writeframes((a * 30800).astype("<i2").tobytes())
