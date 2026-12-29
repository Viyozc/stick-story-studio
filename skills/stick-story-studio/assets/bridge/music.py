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


noise(0, 22, 120, 510, 0.013)
for i, ch in enumerate(
    [
        [38, 45, 53, 57, 64],
        [34, 41, 50, 57, 60],
        [36, 43, 52, 55, 62],
        [33, 45, 52, 57, 60],
        [34, 46, 53, 57, 62],
        [36, 43, 52, 60, 67],
        [41, 48, 53, 57, 65],
        [41, 48, 55, 60, 69],
    ]
):
    at = i * 2.75
    for j, m in enumerate(ch):
        note(at + 0.05 * j, m, 4, 0.05 if j < 2 else 0.023, 1, (j - 2) * 0.27)
    note(at, ch[0], 3, 0.118)
    for j in range(4 if i < 3 else 8):
        note(
            at + j * 0.34375,
            ch[[1, 2, 3, 4, 2, 3, 4, 3][j]],
            2.35,
            0.049,
            -0.0,
            (-1) ** j * 0.4,
        )
for i, m in enumerate([69, 67, 65, 64, 62, 0, 65, 69, 72, 74, 76, 0, 72, 69, 67, 65]):
    if m:
        note(11 + i * 0.6875, m, 2.4, 0.072, 0, 0.22)
for i in range(7):
    noise(2.57 + i * 0.63, 0.69, 850, 5800, 0.023, -0.27)
    for j in range(5):
        at = 8.2 + 0.53 * i + 0.68 * j
        noise(at - 0.4, 0.47, 440, 2300, 0.011, 0.2)
        noise(at, 0.14, 120, 670, 0.052, 0.25, True)
        note(
            at,
            [72, 76, 79, 81, 84][j] + (12 if i % 2 else 0),
            1.6,
            0.032 / (1 + 0.28 * i),
            0,
            0.31,
        )
for i in range(51):
    at = i / 2.28
    if 3 < at < 11.8 or at > 19.5:
        continue
    for j in range(4):
        noise(
            at + np.random.rand() * 0.085,
            0.17,
            85,
            390,
            0.042,
            np.random.uniform(-0.8, 0.8),
            True,
        )
        noise(at + np.random.rand() * 0.092, 0.13, 900, 2900, 0.009, 0, True)
for at in [0, 1.3, 2, 3.5, 4.6, 5.2, 7.1, 10.8, 15.7]:
    noise(at, 1.2, 140, 840, 0.023, 0.43)
for j in range(2):
    t = np.arange(2 * R) / R
    h = np.random.randn(len(t)) * np.exp(-t * 3) * (t > 0.04)
    a[:, j] += fftconvolve(a[:, j], h / np.linalg.norm(h))[: len(a)] * 0.32
a *= np.minimum(1, np.arange(len(a))[::-1] / (R * 1.45))[:, None]
a = np.tanh(a * 1.65)
with wave.open("score.wav", "wb") as f:
    f.setparams((2, 2, R, 0, "NONE", ""))
    f.writeframes((a * 31100).astype("<i2").tobytes())
