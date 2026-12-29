import cairocffi as ca
import random
from math import *

W, H = 900, 1600


def smooth(a, b, t):
    u = max(0, min(1, (t - a) / (b - a)))
    return u * u * (3 - 2 * u)


def mix(a, b, f):
    return a + (b - a) * f


def rgb(h):
    return tuple(int(h[i : i + 2], 16) / 255 for i in (0, 2, 4))


def blend(a, b, f):
    return tuple(
        mix(x, y, f)
        for x, y in zip(
            rgb(a) if type(a) == str else a, rgb(b) if type(b) == str else b
        )
    )


def color(h, a=1):
    c.set_source_rgba(*(rgb(h) if type(h) == str else h), a)


def shape(p, h, w=0, a=1):
    c.move_to(*p[0])
    for q in p[1:]:
        c.line_to(*q)
    if type(h) == ca.LinearGradient:
        c.set_source(h)
    else:
        color(h, a)
    if w:
        c.set_line_width(w)
        c.stroke()
    else:
        c.close_path()
        c.fill()


def dot(x, y, r, h, a=1):
    color(h, a)
    c.arc(x, y, r, 0, 2 * pi)
    c.fill()


def glow(x, y, r, h, a):
    g = ca.RadialGradient(x, y, 0, x, y, r)
    for p, f in [(0, 1), (0.23, 0.65), (0.55, 0.19), (1, 0)]:
        g.add_color_stop_rgba(p, *rgb(h), a * f)
    c.set_source(g)
    c.rectangle(x - r, y - r, 2 * r, 2 * r)
    c.fill()


def grad(y, z, *cols):
    g = ca.LinearGradient(0, y, 0, z)
    for i, h in enumerate(cols):
        g.add_color_stop_rgb(i / (len(cols) - 1), *(rgb(h) if type(h) == str else h))
    return g


ink = "071123"
white = "eeffff"
red = "ff3459"
cyan = "70faff"


def box(x, y, w, h, r, col):
    c.new_path()
    for i, (a, b) in enumerate(
        [(x + w - r, y + r), (x + w - r, y + h - r), (x + r, y + h - r), (x + r, y + r)]
    ):
        c.arc(a, b, r, (i - 1) * pi / 2, i * pi / 2)
    c.close_path()
    if type(col) == str:
        color(col)
    else:
        c.set_source(col)
    c.fill()


def S(a, b):
    return smooth(a, b, t)


C = ["ff8052", "41f7c6", "849aff"]
names = ["CLAUDE", "GPT", "GEMINI"]


def bg():
    rng = random.Random(94)
    c.set_source(grad(-300, 1850, "030510", "101835", "3e263d", "100b1d", "03030d"))
    c.paint()
    for i in range(3):
        x = 150 + i * 300
        glow(x, 303, 412, C[i], 0.26)
        for j in range(22):
            u = x + rng.uniform(-148, 148)
            shape([(u, -100), (u, 484)], C[i], rng.choice([1, 2, 5]), 0.07)
            v = (rng.random() * 720 + t * 82) % 720 - 100
            shape([(u, v), (u, v + 19)], C[i], 2, 0.38)
    for j in range(100):
        x = rng.randrange(-170, 1070)
        y = rng.randrange(367, 561)
        w = rng.randint(10, 44)
        shape([(x, y), (x + w, y), (x + w, 750), (x, 750)], "090f20")
        shape([(x, y), (x, y - 27)], "090f20", 2)
        dot(x, y - 27, 1.7, "ff654d", 0.85)
        for k in range(4):
            shape(
                [(x + 4, y + 10 + 14 * k), (x + w * 0.6, y + 10 + 14 * k)],
                C[min(2, max(0, x // 300))],
                2,
                0.31,
            )
    glow(450, 579, 615, "ff6645", 0.31)


def emblem(i, h):
    if i == 0:
        for j in range(13):
            c.rotate(2 * pi / 13)
            shape([(0, 0), (0, 23 + j % 3 * 3)], h, 5)
    elif i == 1:
        for j in range(6):
            c.rotate(pi / 3)
            shape([(0, -10), (13, -18), (24, -12), (24, 2), (9, 11)], h, 4)
    else:
        c.move_to(0, -30)
        for j in range(4):
            c.curve_to(4, -10, 10, -4, 30, 0)
            c.rotate(pi / 2)
        color(h)
        c.fill()


def face(i):
    h = C[i]
    x = 150 + i * 300
    y = 253 + 11 * sin(t * 1.8 + i * 2)
    c.save()
    c.translate(x, y)
    glow(0, 0, 217, h, 0.38)
    for radius in [135, 141]:
        color(h, 0.45)
        c.arc(0, 1, radius, 0, 2 * pi)
        c.set_line_width(1.6)
        c.stroke()
    for j in range(36):
        c.save()
        c.rotate(j * pi / 18 + t * 0.18)
        shape([(0, 136), (0, 139 if j % 3 else 148)], h, 2, 0.7)
        c.restore()
    for d in [-1, 1]:
        box(108 * d - 16, -33, 32, 78, 12, h)
        box(109 * d - 13, -29, 26, 70, 10, "0a1322")
        shape([(114 * d, 0), (114 * d, 28)], h, 5)
        shape([(65 * d, 70), (106 * d, 102), (121 * d, 163)], ink, 35)
        shape([(65 * d, 70), (106 * d, 102), (121 * d, 163)], h, 3)
    box(-112, -105, 224, 208, 65, h)
    box(-109, -102, 218, 202, 63, grad(-115, 80, h, "25364e", "0b1422"))
    box(-98, -91, 196, 176, 55, grad(-91, 75, "172438", "060b1a"))
    c.save()
    c.translate(0, -52)
    emblem(i, h)
    c.restore()
    blink = 1 - 0.94 * exp(-(((t % 4.8 - 2.1 - i * 0.14) / 0.086) ** 2))
    for d in [-1, 1]:
        glow(d * 43, 5, 55, h, 0.59)
        c.save()
        c.translate(d * 43, 6)
        c.scale(1, blink)
        shape([(-20 * d, 7), (19 * d, -6)], h, 14)
        shape([(-19 * d, 6), (18 * d, -6)], white, 4)
        c.restore()
    c.select_font_face("Helvetica", 0, 1)
    c.set_font_size(25)
    label = names[i]
    ext = c.text_extents(label)
    c.move_to(-ext[2] / 2, 63)
    color(h)
    c.show_text(label)
    c.restore()


def rig(i):
    h = C[i]
    x = 150 + i * 300
    y = 431 + 20 * sin(t * 3.5 + i * 2) + 9 * sin(t * 7 + i)
    theta = 0.14 * sin(t * 3.5 + i)
    c.save()
    c.translate(x, y)
    c.rotate(theta)
    shape([(-128, 0), (128, 0)], ink, 19)
    shape([(-128, 0), (128, 0)], h, 7)
    for d in [-1, 1]:
        c.save()
        c.translate(97 * d, -15)
        box(-32, -33, 64, 40, 11, "273348")
        for j in range(3):
            v = (j - 1) * 20
            shape([(v, -21), (v - 5 * d, 0), (v, 17)], ink, 21)
            shape([(v, -21), (v - 5 * d, 0), (v, 17)], h, 13)
            dot(v - 5 * d, 0, 4, "213244")
        c.restore()
    for j in range(6):
        dot((j - 2.5) * 47, 0, 6, white)
        glow((j - 2.5) * 47, 0, 26, h, 0.8)
    c.restore()
    return x, y, theta


def lip(x):
    return 1100 + 26 * sin(x * 0.008) + 0.052 * (x - 450) + 6 * sin(x * 0.042)


def ground():
    rng = random.Random(466)
    c.set_source(grad(496, 1150, "343044", "132337", "0a1323"))
    c.rectangle(-200, 528, 1300, 640)
    c.fill()
    for i in range(3):
        glow(150 + i * 300, 551, 208, C[i], 0.3)
    for x in range(-240, 1200, 48):
        shape([(450 + (x - 450) * 0.74, 528), (x, 1150)], "83b3d2", 1, 0.28)
    for j in range(46):
        y = 460 + 640 / (1 + 0.115 * j)
        shape([(-200, y), (1100, y)], "85abc1", 1, 0.19)
    p = [(x, lip(x) + rng.randint(-4, 4)) for x in range(-200, 1150, 8)]
    shape(
        p + [(1150, 2000), (-200, 2000)],
        grad(1040, 1730, "782d2b", "160e1c", "080819", "250916"),
    )
    for j in range(150):
        x = rng.randrange(-190, 1110)
        y = lip(x) + 6
        w = rng.randrange(4, 43)
        l = rng.randrange(80, 570)
        shape(
            [(x, y), (x + w, y + 16), (x + w * 0.72, y + l * 0.61), (x, y + l)],
            rng.choice(["0a0b17", "070b18", "39151f"]),
            0,
            0.67,
        )
        if j % 4 == 0:
            shape([(x, y), (x, y + l * 0.44)], "ff541b", 2, 0.4)
    shape(p, "ff4919", 13, 0.26)
    shape(p, "ff9552", 3)
    glow(440, 1705, 640, "ff3c0b", 0.51)
    for j in range(134):
        x = rng.uniform(-120, 1050)
        y = 1660 - (rng.random() * 730 + t * rng.uniform(29, 114)) % 730
        dot(x + 15 * sin(t + j), y, rng.uniform(0.6, 2.5), "ff9c4e", 0.7)


cache = {}


def sprite(i, phase, fall, mode):
    global c
    key = i, phase, fall, mode
    if key in cache:
        return cache[key]
    old = c
    surf = ca.ImageSurface(ca.FORMAT_ARGB32, 176, 256)
    c = ca.Context(surf)
    c.scale(2, 2)
    c.translate(44, 118)
    c.set_line_cap(ca.LINE_CAP_ROUND)
    c.set_line_join(ca.LINE_JOIN_ROUND)
    h = C[i]
    a = phase * pi / 12
    b = sin(a)
    v = cos(a)
    hip = -43 + 3 * abs(b)
    neck = hip - 33
    hy = neck - 16

    def limb(p, w=5):
        shape(p, "030919", w + 3.1)
        shape(p, "cee1ec", w)

    if not fall:
        c.save()
        c.scale(1, 0.22)
        dot(0, 0, 21, "040712", 0.87)
        c.restore()
    for d in [-1, 1]:
        f = d * b
        z = d * v
        foot = -3 - 14 * max(0, z) - 5 * (1 + f)
        if fall:
            foot = -10 - 15 * (1 + f)
        limb(
            [
                (0, hip),
                (d * (11 + 6 * f), hip * 0.53 - 10 * max(0, z)),
                (d * (10 + 6 * z), foot),
                (d * (16 + 6 * z), foot),
            ]
        )
        ax = d * (22 + 6 * f)
        ay = neck + 24 + 19 * f
        if fall:
            ax = d * (28 + 6 * z)
            ay = neck - 18 + 29 * f
        limb([(0, neck + 4), (d * 14, neck + 18 + 9 * f), (ax, ay)])
        dot(ax, ay, 3.8, h)
    limb([(0, hip), (0, neck)], 7)
    dot(0, hy, 15.6, ink)
    dot(0, hy, 13.7, "ebf5ff")
    shape([(-12, hy + 2), (12, hy + 2)], ink, 10)
    shape([(-10, hy + 2), (10, hy + 2)], h, 5)
    if mode:
        shape([(-6, neck + 1), (-19, neck + 6), (-27, neck + 3 + 5 * v)], "ffbb36", 5)
    c = old
    cache[key] = surf
    return surf


def stamp(x, y, s, i, phase, fall, angle, mode):
    c.save()
    c.translate(x, y - 51 * s)
    c.scale(s * 0.5, s * 0.5)
    c.rotate(angle)
    c.set_source_surface(sprite(i, phase, fall, mode), -88, -134)
    c.get_source().set_filter(ca.FILTER_BILINEAR)
    c.rectangle(-88, -134, 176, 256)
    c.fill()
    c.restore()


def crowd(rigs):
    time = t * 1.38 + max(t - 10, 0) * 0.47 + max(t - 17, 0) * 0.46
    links = []
    drops = []
    for j in range(54, -6, -1):
        for k in range(-6, 24):
            i = min(2, max(0, k // 6))
            h = C[i]
            f = (time + 0.285 * sin(4.3 * k) + k * 0.119) % 1
            r = j - f
            idx = j + int(time + 0.285 * sin(4.3 * k) + k * 0.119)
            seed = sin(k * 69.73 + idx * 42.78)
            s = 1 / (1 + 0.115 * max(0, r))
            x = (
                450
                + (k - 8.5) * 48 * (0.81 + 0.19 * s)
                + seed * 5
                + (-1 if idx % 2 else 1) * 10 * smooth(1, 9, r)
            )
            y = 488 + (lip(x) - 488) * s
            if abs(x - cx) > 465 / zoom + 60:
                continue
            phase = round((time * 0.82 + 0.15 * seed + k * 0.22) * 24) % 24
            mode = k == 9 and idx % 8 == 0
            if r < 0:
                q = -r
                y += s * (64 * q + 128 * q * q)
                if y > cy + 850 / zoom + 180:
                    continue
                x += q * (19 * seed + (k - 8.5) * 2.4)
                drops.append(
                    (
                        y,
                        x,
                        1 + 0.19 * q,
                        i,
                        phase,
                        (1 if seed > 0 else -1) * (q**1.36) * (1.8 + abs(seed)),
                        mode,
                    )
                )
            else:
                stamp(x, y, s, i, phase, False, 0, mode)
                if 0 <= k < 18 and j in (1, 4, 10, 21, 39):
                    links.append((k, x, y - 102 * s, s, i, j, r))
    for k, x, y, s, i, j, r in links:
        u, v, angle = rigs[i]
        d = (k % 6 - 2.5) * 47
        u += d * cos(angle)
        v += d * sin(angle)
        alpha = (0.68 if j == 1 else 0.31) * min(1, r * 4, (j - r) * 4)
        shape([(u, v), (x, y)], C[i], 2.3, alpha)
        if j == 1:
            shape([(u, v), (x, y)], C[i], 6, 0.11 * alpha)
            shape([(u, v), (mix(u, x, 0.32), mix(v, y, 0.32))], C[i], 2.8, 0.87)
        q = (t * 1.16 + k * 0.27 + j * 0.08) % 1
        dot(mix(u, x, q), mix(v, y, q), 2, C[i], alpha * 3)
        shape(
            [(x, y - 39 * s), (x, y + 4 * s)],
            C[i],
            1.6,
            0.8 * min(1, r * 4, (j - r) * 4),
        )
    for y, x, s, i, p, a, m in sorted(drops):
        stamp(x, y, s, i, p, True, a, m)


def frame(n):
    global t, c, zoom, cx, cy
    t = n / 30
    surf = ca.ImageSurface(ca.FORMAT_RGB24, 1080, 1920)
    c = ca.Context(surf)
    c.scale(1.2, 1.2)
    c.set_line_cap(ca.LINE_CAP_ROUND)
    c.set_line_join(ca.LINE_JOIN_ROUND)
    zoom = (
        1.055
        - 0.095 * S(0, 4)
        + 1.14 * (S(5, 8) - S(11, 14.7))
        + 0.56 * (S(15, 17) - S(17, 20.8))
        - 0.08 * S(18, 22)
    )
    cx = 450 - 161 * S(5, 8) + 328 * S(8, 11.3) - 167 * S(11.3, 14.8)
    cy = (
        770
        + 88 * S(0, 4)
        + 235 * S(5, 8)
        - 292 * S(11, 14.5)
        - 218 * S(15, 17)
        + 285 * S(17, 21)
    )
    c.translate(450, 800)
    c.scale(zoom, zoom)
    c.translate(-cx, -cy)
    bg()
    ground()
    for i in range(3):
        face(i)
    crowd([rig(i) for i in range(3)])
    return surf
