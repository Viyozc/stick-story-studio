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


def lane(i):
    return 370 + 24 * i, 300 - 17 * i, 1100 - 150 * i + 8 * i * i, 1 - 0.09 * i


def world():
    rng = random.Random(63)
    c.set_source(
        grad(-100, 1690, "050c20", blend("244567", "e99975", day), "08142a", "020612")
    )
    c.paint()
    for _ in range(200):
        x, y = rng.randrange(-100, 1000), rng.randrange(800)
        dot(
            x,
            y,
            rng.uniform(0.4, 2),
            "d6faff",
            (0.45 + 0.27 * sin(t * 2 + x)) * (1 - day),
        )
    sy = 514 - 198 * day
    glow(755, sy, 500, "ffc17c", 0.17 + 0.53 * day)
    dot(755, sy, 71, "fff4cb")
    for k in range(4):
        p = [
            (
                x,
                390
                + 92 * k
                + sin(x * 0.012 + k) * 67
                + sin(x * 0.031 + k) * 18
                + rng.uniform(-7, 7),
            )
            for x in range(-150, 1500, 9)
        ]
        shape(
            p + [(1500, 1650), (-150, 1650)],
            grad(
                280 + k * 95,
                1050,
                blend(
                    ["294563", "213a57", "182d49", "0f213d"][k],
                    ["cb8271", "985967", "603f57", "332941"][k],
                    day,
                ),
                "060e21",
            ),
        )
    glow(570, 972, 425, "538ecd", 0.23)
    for side in (0, 1):
        edge = [
            (lane(i)[0] + side * lane(i)[1], lane(i)[2] + 44 * lane(i)[3])
            for i in range(7)
        ]
        x, y = edge[0]
        out = 1500 if side else -140
        shape(
            [(out, y)] + edge + [(edge[-1][0], 1750), (out, 1750)],
            grad(y, 1580, "172842", "050b17", "020611"),
        )
        shape(
            edge + [(edge[-1][0], 1730), (x, 1730)],
            grad(450, 1470, "14253b", "0b172c", "030714"),
        )
        for j in range(45):
            u = rng.uniform(min(out, x), max(out, x))
            v = rng.randrange(80, 600)
            shape([(u, y), (u + rng.uniform(3, 31), y), (u, y + v)], "020817", 0, 0.33)
        shape(
            [(out, y)] + edge + [(out, edge[-1][1])],
            grad(480, y, "203451", "344865", "21324d"),
        )
        for i, (xx, yy) in enumerate(edge):
            shape([(out, yy), (xx, yy)], "93badd", 1.4, 0.23)
        shape([(out, y)] + edge, "aecfec", 2, 0.67)
        if side:
            glow(815, 790, 490, "ffb764", day * 0.37)
    for j in range(95):
        x = rng.uniform(-80, 980) + 14 * sin(j + t)
        y = (rng.uniform(0, 1700) - t * rng.uniform(9, 40)) % 1700
        dot(x, y, rng.uniform(0.6, 2.6), "ffe6a5", rng.random() * 0.52)


def strip(i, j):
    x, g, y, s = lane(i)
    b = 8.2 + 0.53 * i + 0.68 * j
    u = smooth(b - 0.65, b, t)
    if not u:
        return
    a = x + g * j / 5
    z = a + g / 5
    w = 38 * s

    def floor(v):
        return y + 26 * s * sin(pi * (v - x) / g)

    p = [
        (a, floor(a) + w),
        (z, floor(z) + w),
        (z + 13, floor(z) - w),
        (a + 13, floor(a) - w),
    ]
    if u < 1:
        glow(a, y, 99, "ff6738", 0.6 * u)
        p = [(a + (xx - a) * u, yy - 36 * sin(pi * u)) for xx, yy in p]
    shape([(xx, yy + 7) for xx, yy in p], "671e32")
    shape(p, blend("ee3843", "ffb535", 0.27 + 0.32 * day + 0.09 * ((j + i) % 2)))
    shape(p[:2], "ffdb82", 3 * s)
    shape(p[1:3], "942336", 2 * s, 0.6)
    shape(p[2:4], "ffcc69", 2 * s)
    for xx, yy in p[:2]:
        dot(xx, yy, 3 * s, "fff1b0")


def person(i, j):
    edge, g, y, s = lane(i)
    stop = 2.7 + i * 0.51
    speed = 94 * s
    hero = i == 0 and j == 0
    dt = t - stop
    move = max(0, t - 11.75 - i * 0.51) * (1 + 0.112 * i)
    run = move**2 / 0.8 if move < 0.4 else move - 0.2
    if j < 0:
        run = max(dt, 0)
    if j >= 0:
        run = min(run, (g / s + 85 + 72 * (4 - j) + 95 * j) / 94)
    x = edge + s * (-42 - 95 * j) + speed * (min(dt, 0) + run)
    fall = (x - edge) / speed if j < 0 else 0
    if j < 0 and fall > 0:
        x = edge + speed * fall * (0.63 + 0.12 * (i % 3))
        y += s * 530 * fall**2
    if x < -180 or x > 1360 or fall > 2:
        return
    y += 26 * s * sin(pi * min(1, max(0, (x - edge) / g)))
    wake = 2.48 + 0.63 * i + 0.51 * j if j >= 0 else 99
    u = t - wake
    lit = smooth(0.27, 0.63, u)
    turn = smooth(0.88, 1.42, u) * (1 - smooth(2.06, 2.55, u))
    reach = smooth(-0.23, 0.27, u) * (1 - smooth(0.64, 1.25, u))
    phase = (min(dt, 0) + run) * 1.14 + 0.5 + (j % 2) * 0.5
    walk = 1 - smooth(-0.15, 0.24, dt) + smooth(0, 0.32, move)
    if j < 0:
        walk = 1
    else:
        end = (g / s + 85 + 72 * (4 - j) + 95 * j) / 94 + 0.2
        walk *= 1 - smooth(end - 0.13, end + 0.16, move)
        turn += smooth(end + 0.1, end + 0.64, move)
    if fall <= 0:
        c.save()
        c.translate(x, y + 3)
        c.scale(s, s * 0.14)
        dot(0, 0, 42, "020817", 0.56)
        c.restore()
    if lit:
        glow(x, y - 107 * s, 130 * s, "ffb64b", lit * (0.42 if hero else 0.23))
    c.save()
    c.translate(x, y - 80 * s)
    c.scale(s, s)
    if fall > 0:
        c.rotate(fall * (3.6 + 0.36 * (i % 4)))
    c.translate(0, 80)
    lean = (
        10 * (1 - lit) + 5 * walk - 10 * turn - 13 * sin(pi * smooth(-0.25, 0.48, dt))
    )
    hip = (
        -71
        - 3 * (1 - walk)
        - 4 * sin(phase * 4 * pi) * walk
        + 8 * sin(pi * smooth(-0.2, 0.6, dt))
    )
    neck = hip - 55
    hx = lean + 4 - 9 * turn
    hy = neck - 27 + 5 * (1 - lit) + 3 * sin(t * 3 + i) * lit
    col = blend("9cacc5", "fff4c5", lit)
    dark = "091124"

    def limb(points, width, h):
        shape(points, dark, width + 4)
        shape(points, h, width)

    for k in [0, 1]:
        f = (phase + 0.5 * k) % 1
        fx = (
            20.6 - 82.46 * f if f < 0.5 else -20.6 + 41.2 * smooth(0.5, 1, f)
        ) * walk + (k * 2 - 1) * 13 * (1 - walk)
        fy = -4 - 18 * max(0, -sin(2 * pi * f)) * walk
        if fall > 0:
            fx += 30 * sin(9 * fall + k * pi)
            fy -= 15
        d = hypot(fx, fy - hip)
        q = sqrt(max(0, 36**2 - d * d / 4)) / d
        knee = (fx / 2 + (fy - hip) * q, (fy + hip) / 2 - fx * q)
        limb(
            [(0, hip), knee, (fx, fy), (fx + 9, fy)],
            8,
            blend(col, "13203c", 0.25 * (1 - k)),
        )
    limb([(0, hip), (lean, neck)], 11, col)
    for k in [0, 1]:
        swing = (2 * k - 1) * (31 * cos(phase * 2 * pi) * walk + 9 * (1 - walk))
        ax = lean + swing
        ay = neck + 58 - abs(swing) * 0.43
        if k:
            ax = mix(ax, hx + 13 + 28 * smooth(0.28, 0.75, u), reach)
            ay = mix(ay, hy + 5, reach)
            ax = mix(ax, -33 if move else -66, turn)
            ay = mix(ay, neck - 53 if move else neck - 9, turn)
        if move and k == 0:
            wave = smooth(end + 0.12, end + 0.7, move)
            ax = mix(ax, 32, wave)
            ay = mix(ay, neck - 53, wave)
        if fall > 0:
            ax = (2 * k - 1) * 51
            ay = neck - 20 + 20 * cos(fall * 12)
        limb(
            [
                (lean, neck + 6),
                (
                    (lean + ax) / 2
                    + ((15 if not k else -15) if move and ay < neck else -9),
                    (neck + ay) / 2 + 10,
                ),
                (ax, ay),
            ],
            7,
            col,
        )
    if hero:
        for k in [0, 1]:
            shape(
                [
                    (
                        lean - m,
                        neck + 7 + k * m * 0.18 + sin(m * 0.09 + t * 7) * m * 0.1,
                    )
                    for m in range(0, 72 - 15 * k, 4)
                ],
                "ffac25" if k else "ed7325",
                9,
            )
        shape([(lean - 10, neck + 4), (lean + 11, neck + 4)], "ffc843", 13)
    dot(hx, hy, 27, dark)
    dot(hx, hy, 24, blend("cdd9e5", "fff9dc", lit))
    if lit:
        for z in [-6, 6]:
            shape(
                [(hx + z + 9 - 18 * turn, hy - 1), (hx + z + 9 - 18 * turn, hy + 5)],
                dark,
                4,
            )
    if u < 0.48:
        shape([(hx - 25, hy - 3), (hx + 24, hy + 3)], "ed2946", 13)
        shape([(hx - 22, hy - 3), (hx - 40, hy + 4 * sin(9 * t + i))], "e62845", 7)
    c.restore()
    if u >= 0.48 and j >= 0:
        b = 8.2 + 0.53 * i + 0.68 * j
        f = smooth(wake + 0.48, b - 0.56, t)
        if f < 1:
            tx = edge + g * (j + 0.5) / 5
            ty = y + 26 * s * sin(pi * (j + 0.5) / 5)
            px = mix(x + (hx + 28) * s, tx, f)
            py = mix(y + hy * s, ty, f) - (185 + 45 * j) * sin(pi * f) * s
            glow(px, py, 60 * s, "ff5531", 0.35)
            shape(
                [
                    (
                        px + m * s,
                        py + sin(t * 6 + m * 0.09 + j) * 7 * s + sin(pi * f) * m * 0.55,
                    )
                    for m in range(-31, 32, 3)
                ],
                "ff4345",
                11 * s,
            )
            for k in range(5):
                dot(
                    px - s * (28 + 9 * k),
                    py + s * 13 * sin(t * 5 + k),
                    s * 2,
                    "ffbc62",
                    0.8,
                )


def frame(n):
    global c, t, day
    t = n / 30
    day = smooth(8, 20, t)
    surf = ca.ImageSurface(ca.FORMAT_RGB24, 1080, 1920)
    c = ca.Context(surf)
    c.scale(1.2, 1.2)
    c.set_line_cap(ca.LINE_CAP_ROUND)
    c.set_line_join(ca.LINE_JOIN_ROUND)
    z = (
        1
        + 0.54 * smooth(0, 3.2, t)
        - 0.54 * smooth(4, 10, t)
        + 0.29 * smooth(13, 20, t)
    )
    c.translate(450, 800)
    c.scale(z, z)
    c.translate(
        -450
        + 68 * (1 - smooth(0, 3, t))
        + 161 * smooth(0, 3, t)
        - 161 * smooth(4, 10, t)
        - 343 * smooth(13, 21, t),
        -800 - 121 * smooth(0, 3, t) + 121 * smooth(4, 10, t) - 55 * smooth(13, 20, t),
    )
    world()
    for i in reversed(range(7)):
        for j in range(5):
            strip(i, j)
        for j in range(-8, 5):
            person(i, j)
    return surf
