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


def lane(i):
    s = 1 / (1 + 0.128 * i)
    return s, 382 + 792 * s, 738 - 185 * s


def orb(i):
    return 202 + i * 245, 262 + 19 * cos(1.7 * t + i * 2)


def backdrop():
    rng = random.Random(122)
    c.set_source(grad(-180, 1820, "020611", "14243c", "0b1326", "02030b"))
    c.paint()
    glow(795, 558, 784, "446aa4", 0.34)
    for _ in range(290):
        x = rng.uniform(-140, 1100)
        y = rng.uniform(-90, 1700)
        dot(
            x + sin(y + t) * 4,
            y,
            rng.uniform(0.35, 1.6),
            "b3d7ff",
            0.27 + 0.23 * sin(t * 2 + x),
        )
    for k in range(3):
        p = [
            (
                x,
                451
                + 99 * k
                + sin(x * 0.01 + k) * 45
                + sin(x * 0.033 + 2 * k) * 18
                + rng.uniform(-8, 8),
            )
            for x in range(-160, 1200, 10)
        ]
        shape(
            p + [(1200, 1730), (-160, 1730)],
            grad(365 + 100 * k, 1100, ["203450", "142541", "0a142b"][k], "040917"),
        )
    glow(825, 1100, 465, "32558c", 0.32)
    x = 553
    y = 1207
    shape(
        [(-200, y), (x, y), (740, 483), (754, 1800), (-200, 1800)],
        grad(y, 1610, "101c31", "030710", "02040b"),
    )
    shape(
        [(x, y), (740, 483), (760, 1780), (531, 1800)],
        grad(480, 1610, "09101e", "030611", "010308"),
    )
    for j in range(85):
        xx = rng.uniform(-190, 550)
        d = rng.uniform(80, 610)
        shape([(xx, y), (xx + 19, y), (xx + 4, y + d)], "020512", 0, 0.47)
    for j in range(36):
        xx = rng.uniform(560, 730)
        yy = y - (xx - 553) * 3.85
        shape([(xx, yy), (xx + 6, yy), (xx - 8, yy + 520)], "2b3f62", 0, 0.11)
    shape(
        [(-200, 489), (740, 489), (553, 1207), (-200, 1207)],
        grad(489, 1207, "354762", "23334e", "142136"),
    )
    for i in range(33):
        s, yy, e = lane(i)
        shape([(-200, yy + 29 * s), (e, yy + 29 * s)], "adc4ed", 0.9, 0.115)
    shape([(-200, 1207), (553, 1207), (740, 489)], "b1d5ff", 2, 0.65)
    for k in range(150):
        x = rng.uniform(-150, 1060)
        y = (rng.random() * 1750 - t * rng.uniform(5, 27)) % 1750
        dot(x, y, rng.uniform(0.4, 1.9), "d4ebff", rng.uniform(0.12, 0.62))


def deity(i):
    x, y = orb(i)
    h = C[i]
    c.save()
    c.translate(x, y)
    glow(0, 0, 240, h, 0.36)
    for r in [99, 103]:
        color(h, 0.4)
        c.arc(0, 0, r, 0, 2 * pi)
        c.set_line_width(1.4)
        c.stroke()
    for j in range(0):
        c.save()
        c.rotate(j * pi / 20 + t * 0.16)
        shape([(0, 99), (0, 104 if j % 5 else 114)], h, 2, 0.6)
        c.restore()
    dot(0, 0, 88, h)
    dot(0, 0, 85, "081226")
    glow(0, -8, 105, h, 0.28)
    c.save()
    c.translate(0, -14)
    c.scale(1.88, 1.88)
    emblem(i, h)
    c.restore()
    c.select_font_face("Helvetica", 0, 1)
    c.set_font_size(19)
    label = names[i]
    c.move_to(-c.text_extents(label)[2] / 2, 57)
    color(white)
    c.show_text(label)
    c.restore()


def coin(x, y, r, a):
    c.save()
    c.translate(x, y)
    c.scale(r / 14, r / 14)
    glow(0, 0, 50, "ffc23b", 0.73 * a)
    dot(0, 0, 14, "fff89a", a)
    dot(0, 0, 12, "ffa51c", a)
    dot(0, 0, 9, "ffcd45", a)
    c.select_font_face("Helvetica", 0, 1)
    c.set_font_size(18)
    color("834009", a)
    c.move_to(-5, 6)
    c.show_text("$")
    c.restore()


def figure(s, h, walk, ph, grab, fall, hero, bind, tilt):
    a = ph * 2 * pi
    v = sin(a)
    w = cos(a)
    hip = -52 - 2 * sin(2 * a) * walk
    neck = hip - 36
    nx = 4 + 4 * walk + tilt * 6
    hx = nx + 2
    hy = neck - 22 + tilt * 4
    skin = blend("d7dfea", "98afc9", 1 - s)
    if hero:
        skin = "fff1cd"

    def line(p, l, col):
        shape(p, "071023", l + 2.3)
        shape(p, col, l)

    for d in [-1, 1]:
        f = (ph + (0.5 if d > 0 else 0)) % 1
        fx = (
            16 - 64 * f if f < 0.5 else -16 + 32 * smooth(0.5, 1, f)
        ) * walk + 9 * d * (1 - walk)
        fy = -3 + min(0, 13 * sin(f * 2 * pi)) * walk
        if fall:
            fx += d * 15
            fy -= 12 + 10 * d * v
        r = hypot(fx, fy - hip)
        b = sqrt(max(0, 25**2 - 0.25 * r * r)) / r
        line(
            [
                (0, hip),
                (fx * 0.5 + (fy - hip) * b, (hip + fy) * 0.5 - fx * b),
                (fx, fy),
                (fx + 6, fy),
            ],
            4.8,
            blend(skin, ink, 0.23 if d < 0 else 0),
        )
    line([(0, hip), (nx, neck)], 5.8, skin)
    for d in [-1, 1]:
        ax = nx + d * (21 * w * walk + 9 * (1 - walk))
        ay = neck + 42 - abs(ax - nx) * 0.42
        if d == 1:
            ax = mix(ax, grab[0], grab[2])
            ay = mix(ay, grab[1], grab[2])
        if d < 0 and grab[2] > 0.01:
            ax = mix(ax, 24, grab[2])
            ay = mix(ay, -101, grab[2])
        if fall:
            ax = d * 39
            ay = neck + 21 * d * v - 11
        line(
            [(nx, neck + 4), ((nx + ax) / 2 - 8, (ay + neck) * 0.5 + 9), (ax, ay)],
            4,
            skin,
        )
    if hero:
        shape(
            [
                (nx, neck + 3),
                (nx - 21, neck + 12),
                (nx - 41, neck + 10 + sin(t * 6) * 5),
            ],
            "ff9f17",
            6,
        )
        shape([(nx - 7, neck + 4), (nx + 8, neck + 4)], "ffcc46", 8)
    dot(hx, hy, 16.4, ink)
    dot(hx, hy, 14.8, skin)
    for k in [3, 11]:
        shape([(hx + k, hy - 2), (hx + k, hy + 2)], ink, 2.7)
    if bind:
        shape([(hx - 16, hy - 2), (hx + 15, hy + 1)], "e52b46", 8, bind)
        shape([(hx - 16, hy - 2), (hx - 28, hy + 3 + 3 * v)], "e52b46", 4, bind)
        dot(hx - 3, hy - 15, 3.8, h, bind)


def person(i, j, hero=False):
    s, y, edge = lane(i)
    first = i == 0 and j == 0 and not hero
    k = (i + 1) % 3
    h = C[k]
    lead = 100 + 17 * sin(i * 3.7)
    n = int((edge / s - lead + 12) / 82) + 1
    if i == 0:
        n = 5
    end = 14.9 + 3.6 * s + 0.4 * sin(i * 2.17)
    start = 6.2 + 0.27 * sin(i * 1.62)
    speed = (lead + 82 * (n - 1)) / (end - start)
    begin = lead + 82 * j + (7 * sin(i * 22 + j * 71) if i else 0)
    dt = max(0, t - start)
    x = edge - s * begin + dt * speed * s
    fo = begin / speed + start
    u = t - (0.24 if first else 2.25 + 0.038 * i + 0.081 * j + 0.17 * sin(i * 2.9 + j))
    rush = 0 if first else 1 - smooth(-0.7, 0.45, u)
    x -= s * 32 * rush
    if not first:
        jostle = smooth(-0.4, 0.3, u) - smooth(0.3, 0.94, u)
        x += s * (7 + 4 * sin(j * 12 + i)) * jostle
        y -= s * (5 + 9 * abs(sin(i + j))) * jostle
    walk = S(start - 0.14, start + 0.19) + (
        0 if first else smooth(-0.76, -0.42, u) - smooth(0.2, 0.5, u)
    )
    q = max(0, t - fo)
    if q > 2.35:
        return
    if q:
        x = edge + (94 + 19 * sin(i * 1.2 + j)) * q * (0.5 + 0.5 * s)
        y += s * 34 * q + 445 * q * q
        if y > 1760:
            return
        walk = 1
    ph = (x / (64 * s) + i * 0.33 + q * 1.21) % 1
    if hero and u > 0.36:
        u = 0.36 + max(0, u - 1.08)
    grab = smooth(0.35, 0.83, u) - smooth(1.45, 1.96, u)
    plug = smooth(0.83, 1.41, u)
    bind = smooth(1.4, 1.84, u)
    tilt = (S(21.9, 22.55) - S(23, 23.49)) if hero else 0
    gx = mix(37, 2, plug)
    gy = mix(-116, -124, plug) - 11 * sin(pi * plug)
    if q == 0 and u > -0.65:
        a, b = orb(k)
        top = b + 70
        startline = smooth(-0.65, 0.36, u)
        tx = x + s * (gx + walk * 4 + tilt * 5)
        ty = y + s * (gy - 3 * sin(4 * pi * ph) * walk)
        ex = mix(a, tx, startline)
        ey = mix(top, ty, startline)
        power = 1 if first or hero else 0.16 + 0.2 * s
        shape([(a, top), (ex, ey)], h, 1.9 if hero or first else 0.88, power * 0.84)
        if hero or first or (i % 5 == 0 and j % 4 == 0):
            p = (t * 0.88 + 0.13 * j) % 1
            dot(mix(a, ex, p), mix(top, ey, p), 2.4 * s, h, 0.9)
        dot(ex, ey, 4 * s, h, 0.96)
        if u < 2.8:
            m = smooth(1.37, 2.19, u)
            if first or (i < 4 and (j + i) % 2 == 0):
                coin(
                    mix(ex + 10 * s, x + 33 * s, m),
                    mix(ey - 18 * s, y - 85 * s, m),
                    12 * s,
                    1 - smooth(2.24, 2.76, u),
                )
            elif j % 2 == 0:
                dot(ex + 7 * s, ey - 8 * s, 6 * s, "ffcb58", 1 - smooth(1.6, 2.32, u))
    if q == 0:
        c.save()
        c.translate(x, y + 1)
        c.scale(s, s * 0.14)
        dot(0, 0, 25, "020713", 0.68)
        c.restore()
    c.save()
    c.translate(x, y - 59 * s)
    c.scale(s, s)
    if q:
        c.rotate((1 if (i + j) % 2 else -1) * q**1.23 * (3.2 + 0.4 * sin(j)))
    c.translate(0, 59)
    figure(
        s,
        h,
        walk,
        ph,
        (
            mix(gx, 33, smooth(1.4, 2.19, u)) if first else gx,
            mix(gy, -85, smooth(1.4, 2.19, u)) if first else gy,
            smooth(0.35, 0.83, u) - smooth(2.37, 2.8, u) if first else grab,
        ),
        q,
        hero,
        bind,
        tilt,
    )
    c.restore()


def beat(a, b, c, d):
    return S(a, b) - S(c, d)


def tether(x, y, bright=1):
    ax, ay = orb(1)
    ay += 72
    shape([(ax, ay), (x, y)], C[1], 1.75, bright * 0.83)
    u = (t * 1.29) % 1
    dot(mix(ax, x, u), mix(ay, y, u), 2.4, "cafff9")
    dot(x, y, 4.2, C[1])
    glow(x, y, 17, C[1], 0.55)


def strand(x, y, d):
    for j in range(2):
        p = []
        for k in range(13):
            r = k / 12
            p.append(
                (
                    x - d * r * (44 - j * 12),
                    y + 3 + (8 + j * 6) * r + sin(8 * t - 5 * r) * 6 * r,
                )
            )
        shape(p, ["ee8212", "ffb927"][j], 5 - j)
    shape([(x - 7, y + 3), (x + 7, y + 3)], "ffce40", 8)


def pose(
    x, walk, lean, hero, fall=0, face=1, jump=0, crouch=0, look=0, arm=None, blind=0
):
    # local arm target relative to feet, with a blend amount
    ph = (x * face / 64 + fall * 1.36) % 1
    skin = "fff2d0" if hero else "d3e2f2"
    fy = 1174 + fall * 40 + 445 * fall**2
    if not fall:
        c.save()
        c.translate(x, 1175)
        c.scale(1, 0.14)
        dot(0, 0, 24 - jump * 0.18, ink, 0.74)
        c.restore()
    c.save()
    c.translate(x, fy - jump - 56)
    if fall:
        c.rotate(fall**1.28 * 3.64)
    c.translate(0, 56)
    hip = -52 + 10 * crouch - 2 * sin(4 * pi * ph) * walk
    nx = lean + face * 3
    ny = hip - sqrt(max(80, 36**2 - nx**2))
    hx = nx + face * 2 + lean * 0.27
    hy = ny - 21 + 5 * look

    def stroke(points, width, col=skin):
        shape(points, ink, width + 2.6)
        shape(points, col, width)

    for d in [-1, 1]:
        f = (ph + (0.5 if d > 0 else 0)) % 1
        ax = face * (
            (16 - 64 * f if f < 0.5 else -16 + 32 * smooth(0.5, 1, f)) * walk
            + d * (11 + 7 * crouch) * (1 - walk)
        )
        ay = -3 + min(0, 14 * sin(f * 2 * pi)) * walk
        if jump > 0:
            ay -= jump * 0.36
            ax += d * jump * 0.28
        if fall:
            ax += d * 14
            ay -= 10 + d * 9 * sin(11 * t)
        length = hypot(ax, ay - hip)
        q = face * sqrt(max(0, 25**2 - length**2 / 4)) / length
        stroke(
            [
                (0, hip),
                (ax / 2 + q * (ay - hip), (hip + ay) * 0.5 - q * ax),
                (ax, ay),
                (ax + face * 6, ay),
            ],
            4.9,
            blend(skin, ink, 0.16 if d < 0 else 0),
        )
    stroke([(0, hip), (nx, ny)], 6)
    hand = None
    for d in [-1, 1]:
        ax = nx + face * d * (23 * cos(ph * 2 * pi) * walk + 9 * (1 - walk))
        ay = ny + 42 - abs(ax - nx) * 0.45
        if arm and d == 1:
            ax = mix(ax, arm[0], arm[2])
            ay = mix(ay, arm[1], arm[2])
        if fall:
            ax = d * 39
            ay = ny - 12 + 22 * d * sin(t * 9)
        dx = ax - nx
        dy = ay - ny
        m = hypot(dx, dy)
        q = sqrt(max(0, 22**2 - 0.25 * m * m)) / max(1, m)
        elbow = ((nx + ax) * 0.5 - face * q * dy, (ny + ay) * 0.5 + face * q * dx)
        stroke([(nx, ny), elbow, (ax, ay)], 4.3)
        dot(ax, ay, 3.2, skin)
        if d == 1:
            hand = x + ax, fy - jump + ay
    if hero:
        strand(nx, ny, face)
    dot(hx, hy, 16.6, ink)
    dot(hx, hy, 15, skin)
    gaze = face
    if hero and 26 < t < 26.55:
        gaze = -1 + 2 * S(26, 26.3)
    for offset in [-4, 4]:
        ex = hx + gaze * 6 + offset
        ey = hy + 5 * look
        shape([(ex, ey - 1.9), (ex, ey + 1.9)], ink, 2.4)
    if blind:
        shape([(hx - 15, hy - 2), (hx + 14, hy + 1)], "eb2f48", 8, blind)
        shape(
            [(hx - 15, hy - 2), (hx - 27, hy + 3 + sin(8 * t) * 3)], "eb2f48", 4, blind
        )
    c.restore()
    return (x + hx, fy - jump + hy - 15), hand


def leads():
    # the last follower and the failed rescue
    pull = beat(18.24, 18.64, 19.82, 20.06)
    vx = 125 + 340 * max(0, min(1, (t - 6.2) / 12.3)) - 16 * pull + 88 * S(19.85, 21.03)
    joint = vx - 39 - 4 * pull
    if t < 22.35:
        fall = max(0, t - 21.03)
        if t < 6.2:
            person(0, 4)
        else:
            x = vx + 105 * fall
            anchored, hand = pose(
                x,
                1 - pull * 0.82,
                5 + 5 * pull,
                False,
                fall,
                arm=(joint - vx, -75, beat(17.94, 18.36, 19.86, 20.13)),
                blind=1,
            )
            if not fall:
                tether(*anchored, 0.62)
    # yellow scarf runs forward and braces his feet
    if t < 20.38:
        x = mix(40 + 335 * S(15.1, 18.72), vx - 81, S(17.2, 18.34)) - 7 * S(
            19.82, 20.07
        )
        run = beat(15.1, 15.45, 18.1, 18.49)
        lean = 12 * run - 9 * pull - 14 * beat(19.83, 20.04, 20.2, 20.55)
        pose(
            x,
            run,
            lean,
            True,
            crouch=pull * 0.77 + 0.7 * S(19.89, 20.28),
            arm=(joint - x, -75, beat(18, 18.34, 19.86, 20.09)),
        )
        if 18.36 < t < 19.85:
            dot(joint, 1099, 4, "fff0ce")
        return
    if t > 31.95:
        return
    # look down, recoil, push away the offer, walk off, then look back
    x = (
        417
        + 104 * S(20.38, 21.94)
        - 62 * S(22.65, 23.26)
        - 21 * S(24, 24.39)
        - 100 * S(24.7, 25.93)
        + 124 * S(26.49, 27.67)
        + 91 * max(0, min(1, (t - 29.01) / 1.52))
    )
    walk = (
        beat(20.48, 20.82, 21.66, 22)
        + beat(22.67, 22.84, 23.05, 23.32)
        + beat(24.7, 24.92, 25.69, 25.95)
        + beat(26.5, 26.71, 27.48, 27.88)
        + S(28.95, 29.21)
    )
    face = -1 if 24.62 < t < 26.35 else 1
    peer = beat(21.7, 22.1, 22.55, 23.17)
    shake = beat(23.34, 23.5, 23.98, 24.16) * sin(t * 21)
    lean = (
        19 * peer
        + 4 * shake
        - 9 * beat(23.74, 24, 24.34, 24.67)
        + 5 * beat(26.48, 26.8, 27.3, 27.78)
    )
    crouch = (
        0.62 * (1 - S(20.38, 20.77))
        + 0.45 * peer
        + 0.78 * beat(26.93, 27.09, 27.1, 27.27)
        + 0.61 * beat(27.55, 27.77, 27.81, 28.05)
    )
    jump = max(0, 1 - ((t - 27.4) / 0.32) ** 2) * 43
    fall = max(0, t - 30.53)
    if fall:
        x = 553 + 104 * fall
    # the hand pushes the plug back, then catches it on the rebound
    push = beat(23.72, 23.97, 24.23, 24.58)
    grab = beat(26.91, 27.4, 28.23, 28.79)
    attach = S(27.45, 28.19)
    hx = 36 + 20 * S(23.99, 24.23)
    hy = -104
    if t > 26:
        hx = mix(44, 5, attach) + 10 * sin(pi * attach)
        hy = mix(-121, -124, attach) - 15 * sin(pi * attach)
    top, hand = pose(
        x,
        walk,
        lean,
        True,
        fall,
        face,
        jump,
        crouch,
        peer
        - 0.62 * beat(23.19, 23.55, 23.7, 23.94)
        - 0.8 * beat(26.2, 26.4, 27.5, 28.01),
        (hx, hy, push + grab),
        S(28.17, 28.54),
    )
    if t >= 22.85 and not fall:
        drop = S(22.85, 23.49)
        ascend = S(25.26, 27.44)
        ex = 495 + 53 * S(24, 24.4) - 46 * ascend
        ey = mix(336, 1070, drop) - 60 * ascend - 12 * sin(pi * S(24, 24.68))
        if 23.9 < t < 24.45:
            press = beat(23.9, 23.97, 24.22, 24.45)
            ex = mix(ex, hand[0], press)
            ey = mix(ey, hand[1], press)
        if t > 27.19:
            ex = mix(ex, hand[0], S(27.19, 27.4))
            ey = mix(ey, hand[1], S(27.19, 27.4))
        if t >= 28.17:
            ex, ey = top
        tether(ex, ey)
        if t < 28.97:
            coin(ex + 5, ey - 19 - 30 * S(28.19, 28.85), 14, 1 - S(28.25, 28.93))


def frame(n):
    global c, t
    t = n / 30
    surf = ca.ImageSurface(ca.FORMAT_RGB24, 1080, 1920)
    c = ca.Context(surf)
    c.scale(1.2, 1.2)
    c.set_line_cap(ca.LINE_CAP_ROUND)
    c.set_line_join(ca.LINE_JOIN_ROUND)
    near = 1 - S(2.52, 6.6)
    sweep = beat(7.6, 10.1, 11.3, 14.3)
    last = beat(16.28, 18.58, 31.65, 33.31)
    z = 1 + 1.9 * near + 0.56 * sweep + 1.9 * last
    cx = (
        450
        - 35 * near
        + 96 * sweep
        + last
        * (
            -51
            + 101 * S(19.96, 21.88)
            - 36 * S(22.65, 23.55)
            - 65 * S(24.61, 26)
            + 50 * S(26.52, 27.67)
            + 103 * S(29, 30.5)
        )
    )
    cy = (
        800
        + 250 * near
        + 208 * sweep
        + last * (268 - 35 * beat(25.3, 27.25, 27.5, 28.7) + 34 * S(29.1, 30.46))
    )
    c.translate(450, 800)
    c.scale(z, z)
    c.translate(-cx, -cy)
    backdrop()
    if t < 20:
        for i in reversed(range(32)):
            s, y, e = lane(i)
            count = int((e / s - 100 - 17 * sin(i * 3.7) + 12) / 82) + 1 if i else 4
            if y - 140 * s > cy + 830 / z:
                continue
            for j in reversed(range(count)):
                person(i, j)
            if i in (18, 10, 5):
                shape([(-150, 489), (732, 489), (e, y), (-150, y)], "202e45", 0, 0.16)
    leads()
    if t > 33:
        f = S(33, 34.43)
        x = 447 + 25 * f * sin(4.6 * (t - 34.4))
        y = mix(331, 1051, f) + 6 * sin(t * 4)
        tether(x, y)
        coin(x, y, 22, 1)
    for i in range(3):
        deity(i)
    return surf
