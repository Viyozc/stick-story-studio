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


def sky():
    rng = random.Random(37)
    c.set_source(
        grad(-840, 2210, "020410", "0b1633", blend("24516a", "e57b52", warm), "070e20")
    )
    c.paint()
    glow(270, 930, 910, "ffb553", warm * 0.78)
    for _ in range(210):
        x, y = rng.uniform(-450, 1350), rng.uniform(-600, 1100)
        dot(x, y, rng.uniform(0.6, 2.4), white, 0.35 + 0.2 * sin(t + x))
    for i in range(2):
        x = -490
        while x < 1420:
            w = rng.randrange(69, 138)
            y = rng.randrange(480, 1020) + i * 130
            col = blend(["102743", "08182f"][i], ["743f47", "321e32"][i], warm)
            shape([(x, y), (x + w, y), (x + w, 1280), (x, 1280)], col)
            shape([(x + w * 0.4, y), (x + w * 0.4, y - 73)], col, 4)
            for u in range(x + 11, x + w - 6, 21):
                for v in range(y + 17, 1190, 35):
                    if rng.random() < 0.29:
                        shape(
                            [(u, v), (u, v + 10)],
                            "ffcd82" if rng.random() < 0.28 else "64c0dc",
                            6,
                            0.4,
                        )
            x += w + 4
    c.set_source(grad(1070, 1630, "132f46", "080f20", "030613"))
    c.rectangle(-550, 1070, 2100, 1600)
    c.fill()
    for i in range(-12, 13):
        shape([(450 + i * 85, 1070), (450 + i * 265, 2290)], "60b5ce", 1, 0.19)
    for i in range(11):
        shape([(-550, 1070 + i * i * 15), (1490, 1070 + i * i * 15)], "60b5ce", 1, 0.22)


def phone(x, y, pulse, off, k):
    c.save()
    c.translate(x, y)
    c.rotate(0.044 * sin(t * 3 + k) + 0.06 * pulse * sin(48 * t))
    glow(0, 0, 392, cyan, 0.31 * (1 - off))
    box(-109, -202, 218, 404, 36, "678ca5")
    box(-105, -198, 210, 396, 33, "050917")
    box(
        -96,
        -188,
        192,
        376,
        26,
        grad(-188, 188, blend("165682", "091123", off), blend("0b2141", "050a16", off)),
    )
    box(-33, -180, 66, 15, 9, "020717")
    if off < 0.95:
        c.push_group()
        for j in range(3):
            y0 = -145 + (j * 103 + t * 55) % 309
            if y0 > 109:
                continue
            box(-80, y0, 160, 46, 11, "235379")
            dot(-59, y0 + 21, 10, "5cadca")
            for v, w in [(15, 86), (28, 51)]:
                shape([(-36, y0 + v), (-36 + w, y0 + v)], "8bc2d6", 5, 0.64)
        c.save()
        c.scale(1 + 0.2 * pulse, 1 + 0.2 * pulse)
        glow(0, 0, 153, red, 0.81)
        box(-71, -60, 142, 112, 28, red)
        shape([(-29, 46), (-29, 77), (7, 46)], red)
        c.move_to(0, 32)
        c.curve_to(-76, -20, -25, -58, 0, -26)
        c.curve_to(25, -58, 76, -20, 0, 32)
        color(white)
        c.fill()
        c.restore()
        shape([(-29, 175), (29, 175)], white, 5)
        c.pop_group_to_source()
        c.paint_with_alpha(1 - off)
    c.restore()


def bird(x, y, fly):
    c.save()
    c.translate(x, y)
    glow(0, -20, 144, "ffb222", 0.71)
    a = sin(31 * t) * fly
    shape([(-9, -14), (-49, -26), (-33, -7), (-12, -4)], "ffac25")
    shape([(18, -31), (38, -25), (18, -20)], "ff7834")
    dot(13, -27, 14, "fff2a6")
    dot(17, -30, 3, ink)
    c.save()
    c.translate(-3, -15)
    c.scale(1.32, 0.87)
    dot(0, 0, 18, "ffd55c")
    c.restore()
    shape([(3, -12), (-38, -13 - 34 * a), (-25, -7 - 23 * a), (-9, -6)], "ff982a")
    c.restore()


def actor(x, y, scale, k):
    c.save()
    c.translate(x, y)
    c.scale(scale, scale)
    main = k == 0
    u = t + 0.14 * k
    free = (S(12.15, 12.46) - S(18.8, 19.18)) if main else 0
    look = (S(9.2, 10.4) - S(17.5, 18)) if main else 0
    off = (S(12.2, 12.6) - S(17.6, 17.72)) if main else 0
    pulse = sum(
        exp(-max(0, u - a) * 6)
        for a in [0.35, 1.85, 3.35, 4.85, 6.35, 7.85, 9.35, 10.85, 17.6, 19.1, 20.6]
        if u >= a
    )
    p = sin((u - 0.33) * pi / 1.5)
    w = sin(u * pi * 2 / 1.5)
    drag = (1 - free) * (1 - look * 0.78)
    px = 73 * p * drag
    py = -768 + 24 * w - 385 * off - 44 * pulse
    c.save()
    c.scale(1, 0.18)
    glow(0, 0, 307, "50e8ff" if not free else "ffb942", 0.52)
    dot(0, 2, 118, "050818", 0.76)
    c.restore()
    hip = 29 * p * drag
    hy = -161 - 19 * free + 27 * drag * (1 + w) * 0.5
    nx = hip + 33 * p * drag - 13 * look
    ny = hy - 120
    hx = nx + 12 * p * drag - 11 * look
    h = ny - 69 + 14 * drag
    arms = []
    for d in [-1, 1]:
        ax = nx + d * (145 + 23 * cos(u * 4.19) * drag)
        ay = ny + 38 + drag * (92 * d * p - 45 * pulse)
        if main:
            if d < 0:
                ax = mix(ax, -162, look)
                ay = mix(ay, -266 + 4 * sin(3 * t), look)
            if d > 0:
                ay = mix(ay, -123, free)
                ax = mix(ax, 87, free)
            strain = S(11.25, 12.17) - S(12.17, 12.58)
            if d > 0:
                ax += 32 * strain
                ay += 49 * strain
        arms.append((ax, ay))
    ends = [arms[0], (hx, h - 54), arms[1]]
    for i, (ex, ey) in enumerate(ends):
        sx = px + (i - 1) * 84
        sy = py + 187
        r = (S(12.17, 12.64) - S(17.83, 18.99)) if main else 0
        if r < 1:
            line = [
                (mix(sx, ex, f) + r * 32 * sin(12 * f + 19 * t), mix(sy, ey, f))
                for f in [j * (1 - r) / 18 for j in range(19)]
            ]
            shape(line, red, 12, 0.16)
            shape(line, "ff5777", 3.2)
            for j in range(2):
                f = ((t * 1.24 + j * 0.5) % 1) * (1 - r)
                dot(
                    mix(sx, ex, f) + r * 32 * sin(12 * f + 19 * t),
                    mix(sy, ey, f),
                    4,
                    "ffc7be",
                )
        if main:
            for at in [12.17, 18.98]:
                f = (t - at) / 0.54
                if 0 < f < 1:
                    for j in range(11):
                        angle = j * 2.4
                        dot(
                            ex + cos(angle) * 88 * f,
                            ey + sin(angle) * 88 * f + 42 * f * f,
                            5 * (1 - f),
                            "ffb256",
                        )
    phone(px, py, pulse, off, k)

    def stroke(points, width, col):
        shape(points, ink, width + 8)
        shape(points, col, width)

    col = blend("c1eaff", "fff2c1", look)
    for d in [-1, 1]:
        foot = d * (76 - 27 * free)
        lift = 39 * max(0, d * p - 0.2) * drag
        stroke(
            [
                (hip, hy),
                (foot * 0.76 + d * (28 - 24 * free + lift * 0.8), hy * 0.49 - lift),
                (foot, -10 - lift),
                (foot + 21 * d, -10 - lift),
            ],
            19,
            col,
        )
    stroke([(hip, hy), (nx, ny)], 26, col)
    for d, (ax, ay) in zip([-1, 1], arms):
        dx = ax - nx
        dy = ay - ny
        dist = hypot(dx, dy)
        b = sqrt(max(0, 98**2 - dist**2 / 4)) / dist
        if d > 0:
            b *= 1 - free
        stroke(
            [
                (nx, ny),
                ((nx + ax) / 2 - d * dy * b, (ny + ay) / 2 + d * dx * b),
                (ax, ay),
            ],
            17,
            col,
        )
        dot(ax, ay, 13, col)
        if free < 0.8:
            dot(ax, ay, 10, red)
            glow(ax, ay, 47, red, 0.73)
    if main:
        shape(
            [(nx, ny + 6), (nx + 51, ny + 23), (nx + 97, ny + 12 + 7 * sin(5 * t))],
            "ff912b",
            17,
        )
        shape([(nx - 15, ny + 6), (nx + 17, ny + 6)], "ffce41", 23)
    dot(hx, h, 62, ink)
    dot(hx, h, 56, col)
    for d in [-1, 1]:
        a = hx + 14 * d - 19 * look + 6 * p * drag
        b = h + 6 * look - 8 * (1 - look)
        blink = 1 - S(15.4, 15.53) + S(15.71, 15.86)
        shape([(a, b - 6 * blink), (a, b + 7 * blink)], ink, 10)
        if look < 0.5:
            dot(a, b, 3, red)
    if main and 7.7 < t < 18.8:
        f = S(7.7, 10.21)
        g = S(17.62, 18.8)
        ax, ay = arms[0]
        bird(
            mix(-810, ax, f) - 536 * g,
            ay - 12 - (1 - f) * 253 - 69 * sin(pi * f * 2) - 318 * g,
            min(1, 5 * (1 - f + g)),
        )
    c.restore()


def frame(n):
    global c, t, warm
    t = n / 30
    warm = S(9, 14) - S(17.6, 19)
    surf = ca.ImageSurface(ca.FORMAT_RGB24, 1080, 1920)
    c = ca.Context(surf)
    c.scale(1.2, 1.2)
    c.set_line_cap(ca.LINE_CAP_ROUND)
    c.set_line_join(ca.LINE_JOIN_ROUND)
    far = S(3, 6.5) - S(8, 10.7) + S(19.25, 21.95)
    close = S(12, 14.6) - S(17.6, 18.98)
    z = 1.21 - 0.65 * far + 0.68 * close
    c.translate(450, 800)
    c.scale(z, z)
    c.translate(-450 + 58 * close, -750 - 231 * close)
    sky()
    for d in [-2, 2, -1, 1]:
        if abs(d) == 2 and far < 0.4:
            continue
        actor(450 + d * 364, 1165 - abs(d) * 16, 0.74 - 0.055 * abs(d), d)
    actor(450, 1250, 1, 0)
    return surf
