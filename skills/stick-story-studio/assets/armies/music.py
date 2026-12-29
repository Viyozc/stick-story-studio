import numpy as np
import wave
from scipy.signal import butter, sosfilt, fftconvolve

R = 48000
np.random.seed(32)
a = np.zeros((42 * R, 2))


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


def metal(at, v):
    noise(at, 0.26, 2400, 9500, v * 0.9, 0, True)
    noise(at, 0.31, 140, 1900, v * 0.7, 0, True)
    for j, f in enumerate([926, 1370, 2093, 3114, 4680, 6957]):
        t = np.arange(int(R * 1.39)) / R
        put(
            at,
            v
            * 0.46
            * np.sin(2 * np.pi * t * (f + np.sin(t * 9) * 2))
            * np.exp(-t * (4 + j)),
            0.55 * np.sin(j),
        )


def gong(at, v):
    t = np.arange(4 * R) / R
    for j, f in enumerate([107, 162, 234, 305, 419, 516, 673, 731, 1012, 1245]):
        put(
            at,
            v
            * 0.32
            * np.sin(2 * np.pi * t * (f + 3 * np.exp(-t * 3) + np.sin(7 * t) * 0.34))
            * np.exp(-t * (0.8 + 0.29 * j)),
            0.55 * np.sin(j),
        )
    noise(at, 0.38, 290, 4480, v * 0.55, 0, True)


def taiko(at, v):
    t = np.arange(R) / R
    put(
        at,
        v
        * (
            np.sin(2 * np.pi * (65 * t + 2.8 * (1 - np.exp(-t * 49))))
            + 0.33 * np.sin(2 * np.pi * 109 * t)
        )
        * np.exp(-t * 8),
    )
    noise(at, 0.18, 110, 910, v * 0.54, 0, True)
    noise(at, 0.087, 1250, 4530, v * 0.16, 0, True)


rng = np.random.default_rng(991)
for at in [
    0,
    3,
    6,
    9.07,
    12,
    15.5,
    18,
    21.87,
    24,
    26.82,
    30,
    31.05,
    32.22,
    33.31,
    34.39,
    37.42,
    39,
]:
    boom(at, 0.163)
for at in [0, 9.07, 18, 26.82, 34.39, 37.42]:
    gong(at, 0.093)
for i, m in enumerate([38, 34, 38, 36, 31, 34, 38, 41, 34, 33, 38, 33, 38, 38]):
    at = i * 3
    for j, p in enumerate([0, 7, 12, 19]):
        note(at + j * 0.06, m + p, 3.95, 0.047 if j < 2 else 0.022, 1, (-1) ** j * 0.4)
    for j in range(8):
        a0 = at + 0.375 * j
        if 29.8 < a0 < 35 or a0 > 40.7:
            continue
        note(a0, m + [12, 12, 19, 24, 19, 12, 19, 24][j], 0.91, 0.042)
        taiko(a0, 0.127 if j % 2 == 0 else 0.073)
        if 4.5 < a0 < 30 and j in (2, 5, 7):
            taiko(a0 + 0.1875, 0.055)
for j, m in enumerate(
    [
        62,
        65,
        67,
        69,
        72,
        74,
        72,
        69,
        67,
        65,
        62,
        60,
        62,
        65,
        69,
        74,
        77,
        74,
        72,
        69,
        67,
        65,
        62,
        60,
        57,
        60,
        62,
        65,
        69,
        72,
        74,
        77,
        79,
        77,
        74,
        72,
        69,
        65,
        62,
        57,
    ]
):
    at = j * 0.75
    note(at, m, 1.69, 0.024, 1, -0.24)
    note(at, m + 12, 1.05, 0.028, 0, 0.24)
for i, m in enumerate([62, 69, 72, 74, 77, 81, 86]):
    note(36 + i * 0.51, m, 3.7, 0.043, 1)
    note(36 + i * 0.51, m + 12, 2, 0.04)
for at in [9.07, 19.37, 20.62, 21.87, 31.05, 32.22, 33.31, 34.39]:
    noise(at - 0.24, 0.25, 310, 1703, 0.059)
    metal(at, 0.109)
    taiko(at, 0.18)
for at in [5.51, 11.73, 17.5, 23.6, 29.66, 34.13, 35.61, 37.1]:
    noise(at, 0.66, 90, 670, 0.067)
for i in range(96):
    at = 6 + i * 0.12
    for delta in [0, 0.044]:
        noise(at + delta, 0.15, 104, 460, 0.052, np.sin(at) * 0.62, True)
        noise(at + delta, 0.09, 700, 1750, 0.015, 0, True)
for i in range(47):
    at = 12.64 + i * 0.063
    noise(at, 0.38, 1800, 6200, 0.011, -0.59)
    noise(at + 0.31, 0.43, 420, 1700, 0.017, 0.64)
    noise(at + 1.29, 0.14, 160, 1270, 0.048, 0.58, True)
for i in range(36):
    metal(26.76 + rng.uniform(0, 3.15), 0.021)
noise(0, 42, 80, 290, 0.021)
noise(23, 9, 190, 1080, 0.031)
noise(37.43, 4.48, 110, 460, 0.029)
for j in range(2):
    t = np.arange(2 * R) / R
    h = np.random.randn(len(t)) * np.exp(-t * 2.7) * (t > 0.04)
    a[:, j] += fftconvolve(a[:, j], h / np.linalg.norm(h))[: len(a)] * 0.38
a *= np.minimum(1, np.arange(len(a))[::-1] / (R * 1.3))[:, None]
a = np.tanh(a * 1.63)
with wave.open("score.wav", "wb") as f:
    f.setparams((2, 2, R, 0, "NONE", ""))
    f.writeframes((a * 31100).astype("<i2").tobytes())
