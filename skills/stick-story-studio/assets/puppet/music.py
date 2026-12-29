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


def tone(at, f, g, d, v, pan=0, decay=6):
    t = np.arange(int(R * d)) / R
    put(
        at,
        v
        * np.sin(2 * np.pi * (f * t + (g - f) * t * t / (2 * d)))
        * np.exp(-t * decay)
        * np.minimum(1, t * 230)
        * np.minimum(1, (d - t) * 100),
        pan,
    )


def ping(at, v):
    for j, f in enumerate([987.77, 1479.98]):
        tone(at + j * 0.113, f, f, 0.87, v, 0, 6)
        tone(at + j * 0.113, f * 2.01, f * 2, 0.5, v * 0.23, 0, 12)


noise(0, 21.9, 80, 360, 0.009)
for j, at in enumerate(
    [0.35, 1.85, 3.35, 4.85, 6.35, 7.85, 9.35, 10.85, 17.6, 19.1, 20.6]
):
    ping(at, 0.125 if j == 8 else 0.055 if j % 2 else 0.088)
    if j == 8:
        continue
    m = [35, 35, 31, 30, 35, 35, 31, 30, 35, 35, 30][j]
    note(at, m, 1.83, 0.112)
    note(at, m + 12, 1.88, 0.037, 1)
    note(at, m + 19, 1.8, 0.024, 1)
    for k in range(4):
        v = at + k * 0.375
        noise(v, 0.11, 2400, 7200, 0.029, (-1) ** k * 0.52, True)
        tone(v, 159, 37, 0.28, 0.115 if k % 2 == 0 else 0.046, 0, 14)
        if k % 2 == 0:
            noise(v + 0.08, 0.27, 520, 1540, 0.024, (-1) ** j * 0.35)
        if j in (2, 3, 4, 5, 9, 10):
            note(v, m + [24, 31, 36, 27][k], 0.52, 0.042)
for at in [3, 7.9, 11.7, 18.4, 19.5]:
    noise(at, 0.94, 150, 780, 0.044)
for at in (8.55, 9.12, 10.3, 13.3, 15.1, 16.2, 17.85):
    tone(at, 2140, 3510, 0.13, 0.032, -0.38, 8)
    tone(at + 0.138, 3100, 1750, 0.18, 0.026, -0.41, 8)
for i in range(3):
    noise(12.16 + i * 0.039, 0.19, 440, 5700, 0.092, (-1) ** i * 0.6, True)
    tone(12.16 + i * 0.039, 1100, 163, 0.24, 0.09, 0, 15)
for i, m in enumerate([43, 50, 59, 62, 69, 71, 74, 78]):
    note(12.3 + i * 0.36, m, 3.3, 0.076 if i < 5 else 0.042, 0, (i - 4) * 0.13)
    if i < 4:
        note(12.25 + i * 0.15, m + 12, 4.6, 0.037, 1)
for i in range(4):
    noise(17.67 + i * 0.112, 0.135, 690, 4200, 0.027, -0.52)
tone(18.96, 175, 32, 0.62, 0.32, 0, 5)
noise(18.98, 0.16, 750, 6700, 0.095, 0, True)
for j in range(2):
    t = np.arange(2 * R) / R
    h = np.random.randn(len(t)) * np.exp(-t * 3) * (t > 0.04)
    a[:, j] += fftconvolve(a[:, j], h / np.linalg.norm(h))[: len(a)] * 0.28
a *= np.minimum(1, np.arange(len(a))[::-1] / (R * 0.28))[:, None]
a = np.tanh(a * 2.6)
with wave.open("score.wav", "wb") as f:
    f.setparams((2, 2, R, 0, "NONE", ""))
    f.writeframes((a * 31400).astype("<i2").tobytes())
