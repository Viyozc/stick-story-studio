import os


def display_font():
    candidates = [
        os.environ.get("STICK_FONT"),
        "/System/Library/Fonts/Supplemental/Songti.ttc",
        "/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
        "C:/Windows/Fonts/msyh.ttc",
    ]
    for file in candidates:
        if file and os.path.isfile(file):
            return file
    raise RuntimeError("Set STICK_FONT to a local CJK font or install fonts-noto-cjk.")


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


from PIL import Image, ImageDraw, ImageFont
import io
import functools


def S(a, b):
    return smooth(a, b, t)


def B(a, b, d, e):
    return S(a, b) - S(d, e)


def L(h, w, *p, a=1):
    shape(p, h, w, a)


def ell(x, y, w, h, col, a=1):
    c.save()
    c.translate(x, y)
    c.scale(w, h)
    dot(0, 0, 1, col, a)
    c.restore()


ink = "130f1a"
gold = "ffd68a"
ivory = "fff0cf"
names = ["DEEPSEEK", "GLM", "GEMINI", "GPT", "CLAUDE"]
H = ["49bcff", "e1a3ff", "ffdb56", "36ffd1", "ff6244"]
D = ["134b97", "7533a4", "b76a08", "007662", "b11d18"]


@functools.lru_cache(None)
def glyph(s, size, h):
    f = ImageFont.truetype(display_font(), size * 2, index=0)
    box = f.getbbox(s)
    a = Image.new("RGBA", (box[2] - box[0] + 10, box[3] - box[1] + 10))
    ImageDraw.Draw(a).text((5 - box[0], 5 - box[1]), s, font=f, fill="#" + h)
    buf = io.BytesIO()
    a.save(buf, format="PNG")
    buf.seek(0)
    return ca.ImageSurface.create_from_png(buf)


ENGLISH = {
    "五 军 争 霸": "FIVE ARMIES",
    "谁能夺下天下第一旗": "Who will claim the banner?",
    "长枪突阵": "The Lancers Charge",
    "刀骑破枪阵": "Cavalry Breaks the Line",
    "万箭齐发": "A Storm of Arrows",
    "弓骑破盾阵": "The Shield Wall Falls",
    "快剑截羽": "Steel Meets Arrows",
    "玄甲突围": "The Breakthrough",
    "决战虎牢关": "Battle of Hulao Pass",
    "刀剑争锋": "Blade Against Blade",
    "一招定胜负": "The Decisive Blow",
    "一 统 五 军": "ONE VICTOR",
    "赤旗登关": "The Red Banner Rises",
}
CHINESE = os.getenv("STICK_LANG", "en").lower().startswith("zh")


def label(x, y, s, size, h=ivory, a=1):
    if not CHINESE:
        s = ENGLISH.get(s, s)
    if s.isascii():
        c.select_font_face("Helvetica", 0, 1)
        c.set_font_size(size)
        ext = c.text_extents(s)
        if ext[2] > 700:
            c.set_font_size(size * 700 / ext[2])
            ext = c.text_extents(s)
        c.move_to(x - ext[2] / 2 - ext[0], y - ext[3] / 2 - ext[1])
        color(h, a)
        c.show_text(s)
        return
    p = glyph(s, size, h)
    c.save()
    c.translate(x, y)
    c.scale(0.5, 0.5)
    c.set_source_surface(p, -p.get_width() / 2, -p.get_height() / 2)
    c.paint_with_alpha(a)
    c.restore()


def title(x, y, s, size, a=1):
    label(x + 2, y + 4, s, size, ink, a * 0.88)
    label(x, y, s, size, ivory, a)


def flag(x, y, i, z=1, side=1, words=True, tilt=0):
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    c.scale(z, z)
    L(ink, 9, (0, 0), (0, 392))
    L("c29356", 3, (-2, 0), (-2, 384))
    shape([(-9, 0), (0, -31), (9, 0)], gold)
    dot(0, 2, 6, ink)

    def p(u, v):
        return side * u, 11 + v + (sin(u * 0.039 - 6 * t + i) * 9 + v * 0.03) * u / 140

    for k in [0, 1]:
        v = 11 + k * 178
        L(D[i], 7, *[p(u, v + sin(u * 0.055 - 8 * t) * 11) for u in range(0, 201, 10)])
    for off, col in [(0, D[i]), (6, gold), (9, D[i])]:
        shape(
            [p(u, off) for u in range(2, 151 - off, 4)]
            + [p(149 - off, 104)]
            + [p(u, 209 - off) for u in range(150 - off, 1, -4)],
            col,
        )
    c.save()
    c.translate(74 * side, 100)
    c.rotate(pi / 4)
    shape([(-40, -40), (40, -40), (40, 40), (-40, 40)], ink, 0, 0.47)
    L(gold, 2, (-40, -40), (40, -40), (40, 40), (-40, 40), (-40, -40))
    c.restore()
    if words:
        label(
            74 * side,
            100,
            ["深", "智", "星", "玄", "赤"][i]
            if CHINESE
            else ["I", "II", "III", "IV", "V"][i],
            52 if CHINESE else 36,
        )
        label(74 * side, 178, names[i], min(29, 182 / len(names[i])))
    c.restore()


def tower(x, y, z, h):
    c.save()
    c.translate(x, y)
    c.scale(z, z)
    shape([(-47, 0), (-36, -98), (36, -98), (47, 0)], h)
    for j in range(2):
        b = -46 - 51 * j
        w = 85 - 15 * j
        shape(
            [
                (-w, b - 22),
                (-w * 0.73, b - 14),
                (-24, b - 41),
                (0, b - 55),
                (24, b - 41),
                (0.73 * w, b - 14),
                (w, b - 22),
                (w - 12, b),
                (12 - w, b),
            ],
            h,
        )
        for u in range(-3, 4):
            L("ef9f57", 3, (u * 9, b + 6), (u * 9, b + 15))
    for d in [-1, 1]:
        L(h, 3, (d * 29, -119), (d * 42, -167))
    c.restore()


def landscape():
    rng = random.Random(718)
    c.set_source(grad(-210, 980, "181628", "75333e", "f28049", "ffdda2", "8a5248"))
    c.paint()
    glow(570, 416, 530, "ff9e35", 0.76)
    dot(570, 416, 119, "fff0b0")
    for j in range(64):
        x = rng.randrange(-290, 1110) + t % 6 * 8
        y = rng.randrange(130, 640)
        ell(x, y, rng.randrange(40, 253), rng.randrange(1, 12), "481c32", 0.13)
    for k, col in enumerate(["ae5a45", "7d3e40", "492738", "271c2a"]):
        p = []
        for x in range(-320, 1310, 6):
            y = (
                516
                + k * 83
                - abs(x - 455) * 0.218
                + sin(x * 0.011 + k * 3) * 50
                + sin(x * 0.04 + k) * 18
                + sin(x * 0.098) * 6
                + rng.uniform(-6, 6)
            )
            p.append((x, y))
        shape(
            p + [(1310, 1660), (-330, 1660)],
            grad(433 + 76 * k, 808 + 76 * k, col, "b96542"),
        )
        for j in range(12):
            ell(
                rng.randrange(-90, 1080),
                rng.randrange(538, 683) + k * 65,
                228,
                11,
                "ffb279",
                0.09,
            )
    for j in range(21):
        x = j * 58 - 125
        shape([(x, 705), (x + 59, 705), (x + 59, 814), (x, 814)], "352031")
        for w in range(4):
            L("352031", 9, (x + w * 15, 701), (x + w * 15, 707))
        if j % 5 == 0:
            tower(x, 711, 0.69, "30202a")
    tower(450, 720, 1.32, "281b26")
    for x in [114, 743, 975]:
        for j in range(13):
            ell(
                x + j * 6 + sin(t + j) * 14,
                701 - j * 22,
                21 + j * 4,
                37,
                "2c1523",
                0.13,
            )
        glow(x, 702, 117, "ff631a", 0.65)
    c.set_source(grad(743, 1550, "ac6946", "68352c", "2b1922", "100c18"))
    c.rectangle(-300, 743, 1660, 1400)
    c.fill()
    for j in range(246):
        x = rng.randrange(-240, 1150)
        y = rng.randrange(764, 1800)
        ell(x, y, rng.randrange(5, 61), rng.uniform(0.4, 3), "f7b46f", 0.087)


def air():
    rng = random.Random(237)
    for j in range(112):
        x = (rng.random() * 1500 + 57 * t) % 1500 - 260
        y = (rng.random() * 1840 - 65 * t) % 1840 - 120
        L(
            "ffbe55",
            rng.uniform(0.8, 3),
            (x, y),
            (x + 2, y - 4),
            a=rng.uniform(0.16, 0.81),
        )


def army(x, y, i, rows, cols, scale=1, d=1, step=0):
    # Instanced distant infantry on a receding grid
    rng = random.Random(i * 442 + rows)
    for r in reversed(range(rows)):
        s = scale / (1 + r * 0.032)
        for j in range(cols):
            u = x + (j - cols / 2 + 0.53 + rng.uniform(-0.28, 0.28)) * 19 * s + step * s
            if u < -200 or u > 1100:
                continue
            v = y - s * (r * 12 + rng.random() * 6) + sin(t * 10 + j * 3 + r) * s
            if j % 11 == 4 and r % 7 == 2:
                flag(u, v - 81 * s, i, 0.214 * s, -d, False, 0.13 * d)
                continue
            L("251823", 1.65 * s, (u, v), (u + 10 * d * s, v - 45 * s))
            L(gold, 1.8 * s, (u + 10 * d * s, v - 45 * s), (u + 11 * d * s, v - 50 * s))
            L(ink, 9 * s, (u, v), (u, v - 12 * s))
            dot(u, v - 19 * s, 6 * s, ink)
            L(H[i], 3.3 * s, (u - 6 * s, v - 17 * s), (u + 4 * s, v - 18 * s))
            L(D[i], 4 * s, (u - 6 * s, v - 8 * s), (u + 5 * s, v - 11 * s))


def spark(x, y, q, k=1):
    if not 0 <= q < 0.55:
        return
    rng = random.Random(19)
    f = q / 0.55
    glow(x, y, 320 * k, "ff9422", (1 - f) ** 4)
    glow(x, y, 126 * k, "ffffba", (1 - f) ** 3)
    for j in range(46):
        a = rng.random() * 6.28
        r = rng.uniform(81, 324) * k
        u = cos(a) * r
        v = sin(a) * r
        L(
            rng.choice([ivory, "ff8917", gold]),
            rng.uniform(1, 5) * (1 - f),
            (x + u * f, y + v * f + 56 * f * f),
            (x + u * f * 0.81, y + v * f * 0.81 + 56 * f * f),
        )


def dust(x, y, k=1):
    for j in range(13):
        f = (j * 0.379 + t * 1.6) % 1
        ell(
            x + sin(j * 57) * k * (55 + f * 152),
            y - k * f * 67,
            (13 + 57 * f) * k,
            (18 + 39 * f) * k,
            "d69053",
            0.21 * (1 - f),
        )


def weapon(x, y, angle, i, size=1):
    c.save()
    c.translate(x, y)
    c.rotate(angle)
    c.scale(size, size)
    if i in (0, 4):
        L(ink, 9, (-104, 0), (134, 0))
        L("c78e56", 4, (-104, -2), (134, -2))
        if i == 0:
            shape([(126, -9), (191, 0), (126, 9)], ivory)
        else:
            shape(
                [(121, -7), (178, -20), (204, -34), (186, -7), (169, 4), (120, 8)],
                ivory,
            )
            shape([(121, -4), (178, -15), (152, 0), (121, 4)], "69849f")
        L(gold, 9, (119, -7), (119, 8))
        L(H[i], 5, (110, 0), (91, 12), (63, 15 + 6 * sin(24 * t)))
    else:
        L(ink, 10, (-30, 0), (10, 0))
        L(gold, 6, (9, -14), (9, 14))
        shape(
            [(11, -7), (123, -9), (153, -14 if i == 1 else 0), (122, 8), (11, 6)],
            "fff5cc",
        )
        shape([(12, 0), (142, -2), (117, 7), (12, 6)], "86a6b9")
        dot(-29, 0, 6, H[i])
    c.restore()


def fighter(
    x, y, i, d, z, phase, ang, lean=0, down=0, horse=False, bow=False, guard=False
):
    c.save()
    c.translate(x, y)
    c.scale(z * d, z)
    c.translate(0, -70 + 61 * sin(min(1.57, down)))
    c.rotate(-down)
    c.translate(0, 70)
    h = H[i]
    dark = D[i]
    s = sin(phase)

    def limb(w, *p):
        L(ink, w + 5, *p)
        L("eddbbe", w, *p)

    hip = -67 - abs(s) * 6
    if horse:
        hip = -5
    nx = lean + 7
    ny = hip - 54 + abs(lean) * 0.37
    for a in [-1, 1]:
        if horse:
            limb(
                9,
                (0, hip),
                (a * 9 + 24, hip + 35),
                (a * 6 + 4, hip + 72),
                (a * 6 + 19, hip + 72),
            )
        else:
            foot = a * (29 + 10 * s)
            limb(
                9,
                (0, hip),
                (foot * 0.6 + 12, hip * 0.49 - 6 * a * s),
                (foot, -5),
                (foot + 13, -5),
            )
    shape(
        [
            (nx, ny),
            (nx - 82, ny + 8 * sin(phase) - 4),
            (nx - 113, ny + 13),
            (nx - 74, ny + 14),
            (nx - 95, ny + 32),
            (0, hip + 6),
        ],
        dark,
    )
    L(h, 4, (nx, ny), (nx - 72, ny + sin(phase) * 7), (nx - 110, ny + 13))
    limb(12, (0, hip), (nx, ny))
    L(dark, 20, (nx * 0.56, ny + 24), (nx, ny + 6))
    L(h, 5, (-5, hip - 7), (11, hip - 7))
    hx = nx + 5
    hy = ny - 24
    dot(hx, hy, 24, ink)
    dot(hx, hy, 21, "fff1cd")
    for a in [4, 14]:
        L(ink, 3.4, (hx + a, hy), (hx + a, hy + 6))
    shape(
        [
            (hx - 26, hy),
            (hx - 20, hy - 21),
            (hx, hy - 32),
            (hx + 16, hy - 21),
            (hx + 26, hy - 7),
        ],
        ink,
    )
    L(h, 6, (hx - 23, hy - 3), (hx + 22, hy - 7))
    L(
        h,
        7,
        (hx, hy - 27),
        (hx - 7, hy - 44),
        (hx - 34, hy - 51 + 6 * s),
        (hx - 49, hy - 40 + 4 * s),
    )
    dot(hx, hy - 29, 5, gold)
    ax = nx + 47 * cos(0.43 * ang)
    ay = ny + 18 + 39 * sin(ang)
    if bow:
        ax = nx + 57
        ay = ny - 2
        limb(7, (nx, ny), (nx + 24, ny + 4), (ax, ay))
        limb(7, (nx, ny), (nx - 25, ny + 18), (ax - 56, ay))
        L(
            gold,
            6,
            (ax - 26, ay - 69),
            (ax, ay - 31),
            (ax + 5, ay),
            (ax, ay + 30),
            (ax - 26, ay + 69),
        )
        L(ivory, 2, (ax - 26, ay - 69), (ax - 56, ay), (ax - 26, ay + 69))
        L(ink, 4, (ax - 56, ay), (ax + 60, ay))
    else:
        limb(7, (nx, ny + 4), (nx + 9, ny + 33), (ax - 12, ay + 2))
        if down < 0.08 or i not in (0, 3):
            weapon(ax, ay, ang, i)
        limb(7, (nx, ny + 4), ((nx + ax) / 2 - 6, (ny + ay) / 2 + 16), (ax, ay))
        if guard:
            dot(nx + 10, ny + 37, 38, ink)
            dot(nx + 10, ny + 37, 34, gold)
            dot(nx + 10, ny + 37, 30, dark)
            dot(nx + 10, ny + 37, 12, gold)
    c.restore()


def mount(x, y, i, d, z, ang=-0.15, drop=0, bow=False):
    c.save()
    c.translate(x, y)
    c.scale(d * z, z)
    f = t * 13.8 + i * 1.2 + x * 0.002
    b = -111 + 7 * sin(f * 2)
    ell(0, 0, 118, 9, ink, 0.53)
    for k in range(4):
        a = k % 2
        front = k >= 2
        u = 59 if front else -67
        v = f + pi * a + front * 1.3
        hoof = u + 57 * sin(v)
        floor = -6 - 36 * max(0, cos(v))
        knee = u + (13 if front else -25) + 34 * sin(v + 0.6)
        col = ink if a else "37202a"
        L(col, 17, (u, b), (knee, b + 54), (hoof, floor))
        L(ink, 12, (hoof, floor), (hoof + 9, floor))
    L(
        ink,
        19,
        (-81, b - 10),
        (-117, b - 20),
        (-146, b + 8 * sin(f)),
        (-175, b + 23 + 12 * cos(f)),
    )
    ell(-3, b, 99, 39, "281724")
    ell(-55, b, 48, 43, "281724")
    shape(
        [
            (29, b + 3),
            (70, b - 86),
            (97, b - 101),
            (130, b - 99),
            (164, b - 54),
            (154, b - 40),
            (115, b - 52),
            (81, b + 21),
        ],
        "281724",
    )
    for j in range(7):
        shape(
            [
                (76 - j * 5, b - 86 + j * 10),
                (36 - j * 4, b - 78 + j * 10 + sin(f + j) * 7),
                (63 - j * 4, b - 69 + j * 10),
            ],
            ink,
        )
    shape(
        [(93, b - 90), (88, b - 124), (112, b - 97), (126, b - 120), (129, b - 91)], ink
    )
    L("bc8256", 3, (68, b - 84), (96, b - 102), (131, b - 97), (163, b - 54))
    dot(129, b - 77, 3.5, ivory)
    L(H[i], 6, (145, b - 70), (136, b - 47), (76, b - 6))
    L(gold, 3, (147, b - 52), (86, b - 25), (28, b - 55))
    shape([(-57, b - 38), (34, b - 38), (40, b + 6), (-32, b + 24), (-66, b + 9)], D[i])
    L(gold, 3, (-64, b + 8), (-32, b + 24), (39, b + 6))
    if drop < 1:
        fighter(
            -8 - drop * 155,
            b - 39 - drop * 62,
            i,
            1,
            0.9,
            f,
            ang,
            16,
            drop * 2.2,
            True,
            bow,
        )
    c.restore()


def caption(i, j, words, alpha=1):
    if alpha < 0.01:
        return
    for x, k in [(232, i), (668, j)]:
        label(x + 2, 196, names[k], 49, ink, alpha)
        label(x, 192, names[k], 49, H[k], alpha)
    label(450, 192, "VS", 26, ivory, alpha)
    L(gold, 2, (119, 245), (781, 245), a=alpha * 0.7)
    L(gold, 2, (232, 1410), (668, 1410), a=alpha * 0.64)
    title(450, 1355, words, 52, alpha)


def opening():
    landscape()
    for r in range(3):
        for i in range(5):
            army(i * 204 + 36, 941 + r * 199, i, 17, 14, 1.06 + 0.265 * r, 1)
        for i in range(5):
            flag(
                35 + 202 * i,
                765 + r * 190,
                i,
                0.46 + r * 0.075,
                1,
                False,
                0.06 * sin(t + i),
            )
    for i in range(5):
        x = 62 + 161 * i
        flag(
            x,
            850 + abs(i - 2) * 47 - 82 * S(0.1 + i * 0.15, 2 + i * 0.15),
            i,
            0.99,
            1,
            True,
            0.02,
        )
    for i in range(5):
        x = 99 + i * 174
        z = 0.72 + 0.19 * (2 - abs(2 - i))
        y = 1460 - abs(2 - i) * 51
        dust(x, y, 0.59)
        mount(x, y, i, 1 if i < 3 else -1, z, -1.03 + 0.12 * sin(t * 3 + i), bow=i == 2)
    a = S(0.07, 0.69) * (1 - S(4.8, 5.83))
    title(450, 218, "五 军 争 霸", 106, a)
    title(450, 327, "A G E N T    W A R S", 31, a)
    L(gold, 2, (240, 377), (660, 377), a=a * 0.8)
    title(450, 460, "谁能夺下天下第一旗", 38, a)


def field(i, j):
    landscape()
    for k in range(2):
        d = 1 - 2 * k
        f = [i, j][k]
        army(450 - d * 240, 958, f, 14, 36, 0.94, d)
        for w in range(3):
            flag(
                385 - 137 * w if not k else 515 + 137 * w,
                666 + 49 * sin(w * 4 + t),
                f,
                0.59,
                -d,
                w == 1,
                d * 0.11,
            )
        for w in range(5):
            x = (w * 154 + t * 116) % 722 - 252
            mount(
                x if not k else 900 - x,
                989 + w % 2 * 36,
                f,
                d,
                0.42,
                -0.28 + 0.2 * sin(t * 8 + w),
            )
    for w in range(7):
        dust(130 * w, 1047, 1.4)


def clash():
    field(0, 1)
    a = S(6, 9.06)
    b = S(9.13, 10.2)
    x = -62 + 338 * a - 470 * b
    y = 962 - 346 * a - 165 * b - 278 * S(10.13, 12)
    flag(x - 103, 751, 0, 1.06, -1, True, -0.21 - b * 0.88)
    flag(y + 98, 718, 1, 1.13, 1, True, 0.21)
    mount(x, 1235, 0, 1, 1.06, -0.84 + 0.78 * a - 0.63 * b, S(9.13, 10.11))
    mount(y, 1235, 1, -1, 1.09, -1.69 + 1.79 * S(8.57, 9.18) - 0.83 * S(9.45, 10.99))
    dust(x, 1235)
    dust(y, 1235)
    spark(460, 1009, t - 9.07, 1.6)
    if t > 9.13:
        f = t - 9.13
        weapon(412 - f * 228, 984 - 550 * f + 524 * f * f, f * 11, 0, 0.83)
    caption(0, 1, "长枪突阵" if t < 9.15 else "刀骑破枪阵", B(6, 6.39, 11.3, 11.85))


def volley():
    field(2, 1)
    flag(71, 677, 2, 1.16, -1, True, -0.17)
    for j in range(5):
        x = -55 + 88 * j + 35 * sin(t * 3 + j) + 351 * S(15.4, 18)
        mount(x, 1023 + j * 44, 2, 1, 0.8 + 0.05 * j, bow=True)
    for j in reversed(range(5)):
        u = t - 14.2 - j * 0.34
        f = smooth(0, 0.5, u)
        x = 587 + 77 * j + f * 74
        fighter(
            x, 1187 + 28 * (j % 2), 1, -1, 1.23, t * 8, -0.53, 3, 1.48 * f, guard=True
        )
        spark(x, 1090, u, 0.6)
    for j in range(104):
        r = (t - 12.55 - j * 0.027) / 1.38
        if 0 < r < 1:
            x = mix(78 + j % 4 * 48, 620 + 43 * (j % 8), r)
            y = mix(900 + j % 7 * 16, 1090, r) - (290 + j % 11 * 43) * sin(pi * r)
            c.save()
            c.translate(x, y)
            c.rotate(atan2(154 - (290 + j % 11 * 43) * pi * cos(pi * r), 501))
            L(ink, 4, (-88, 0), (0, 0))
            shape([(9, 0), (-6, -6), (-6, 6)], gold)
            L("ffdb63", 3, (-89, -5), (-73, 0), (-89, 5))
            c.restore()
    caption(2, 1, "万箭齐发" if t < 15.5 else "弓骑破盾阵", B(12, 12.38, 17.5, 17.94))


def slash(x, y, rad, deg, progress, h):
    if 0 < progress < 1:
        for v in range(14):
            c.new_path()
            a = deg + progress * 2.82 - v * 0.092
            c.arc(x, y, rad - v * 1.05, a - 0.15, a + 0.04)
            color(h, (1 - v / 14) * 0.88)
            c.set_line_width(13 - v * 0.8)
            c.stroke()


def breakthrough():
    field(3, 2)
    flag(118, 676, 3, 1, -1, True, -0.24)
    for j in range(3):
        u = t - 19.37 - 1.25 * j
        f = smooth(0, 0.52, u)
        x = 573 + 90 * j + 201 * f - 49 * smooth(-1, 0, u)
        fighter(
            x,
            1210 + 35 * j,
            2,
            -1,
            1.28 + 0.14 * j,
            t * 7,
            -0.35,
            2,
            1.65 * f,
            bow=True,
        )
        if -0.87 < u < 0:
            r = (u + 0.87) / 0.87
            L(
                gold,
                4,
                (x - 88 - r * 183, 1043 + 32 * j),
                (x - 139 - r * 183, 1043 + 32 * j),
            )
            spark(x - 215, 1043 + 32 * j, u + 0.23, 0.45)
    gain = S(18, 22.54)
    x = 86 + 442 * gain
    a = (t - 19.37 + 0.625) % 1.25 - 0.625
    fighter(
        x,
        1294,
        3,
        1,
        1.65,
        t * 12,
        -1.72 + 2.1 * smooth(-0.24, 0.12, a) - 1.16 * smooth(0.12, 0.61, a),
        16,
    )
    slash(x + 100, 1126, 235, -2.11, (a + 0.21) / 0.42, H[3])
    for j in range(3):
        spark(505 + j * 91, 1077 + 31 * j, t - 19.37 - j * 1.25)
    dust(x - 52, 1300)
    caption(3, 2, "快剑截羽" if t < 21.8 else "玄甲突围", B(18, 18.37, 23.6, 23.97))


def mass():
    landscape()
    c.set_source(grad(411, 1747, "c7744b", "6a3528", "231325"))
    c.rectangle(-240, 436, 1390, 1542)
    c.fill()
    for j in range(26):
        x = j * 53 - 200
        ell(x, 438 + sin(j * 2.34) * 14, 83, 23, "cf8054", 0.73)
        if j % 5 == 2:
            tower(x, 487, 0.43, "5a2f2b")
    rng = random.Random(659)
    for r in range(32):
        y = 507 + r * 34
        s = 0.52 + 0.029 * r
        for d, i in [(1, 4), (-1, 3)]:
            pos = 450 - d * (282 * (1 - S(24, 26.85)) + sin(r * 3.78 + t * 4) * 23)
            for j in range(57):
                x = pos - d * (j * 15 * s + rng.uniform(-6, 6) * s)
                v = y + s * rng.uniform(-11, 11) + 4 * sin(t * 12 + j + r)
                if x < -164 or x > 1064:
                    continue
                L(ink, 2 * s, (x, v), (x + 27 * s * d, v - 33 * s))
                L(
                    gold,
                    2 * s,
                    (x + 27 * s * d, v - 33 * s),
                    (x + 31 * s * d, v - 38 * s),
                )
                L(ink, 10 * s, (x, v), (x, v - 17 * s))
                dot(x, v - 21 * s, 6 * s, ink)
                L(H[i], 4 * s, (x - 6 * s, v - 20 * s), (x + 5 * s, v - 21 * s))
                L(D[i], 6 * s, (x - 5 * s, v - 6 * s), (x + 6 * s, v - 9 * s))
                if j % 16 == 8 and r % 4 == 0:
                    flag(x, v - 135 * s, i, 0.346 * s, -d, False, d * 0.2)
            if r % 5 == 2:
                mount(pos - 44 * d, y, i, d, 0.44 * s, -0.17 + 0.22 * sin(t * 8 + r))
        if t > 26.53:
            spark(
                450 + 35 * sin(17 * r),
                y - 31,
                (t - 26.53 + r * 0.212) % 0.94,
                0.28 + r * 0.012,
            )
            if r % 4 == 0:
                dust(450, y, 0.82)
    caption(4, 3, "决战虎牢关", B(24, 24.5, 29.25, 29.93))


def duel():
    field(4, 3)
    f = S(30, 31.03)
    w = S(34.39, 35.14)
    t0 = 34.39
    for d, i in [(1, 4), (-1, 3)]:
        flag(450 - d * 338, 721, i, 1.1, -d, True, -d * 0.17)
    moments = [31.05, 32.22, 33.31, 34.39]
    q = min([t - v for v in moments], key=abs)
    recoil = sum(
        beat * 0.9 for beat in [B(v, v + 0.22, v + 0.25, v + 0.66) for v in moments]
    )
    x = 107 + 116 * f - 35 * recoil + 76 * w
    y = 793 - 152 * f + 46 * recoil + 89 * w
    a = -1.68 + 1.46 * smooth(-0.25, 0, q) - 1.22 * smooth(0.09, 0.48, q)
    b = mix(
        -0.64 + 0.89 * sin((t - 30.35) * 5.6),
        -0.32,
        smooth(-0.28, 0, q) - smooth(0.06, 0.32, q),
    )
    fighter(x, 1265, 4, 1, 1.69, t * 8, a, 9 + 9 * f)
    fighter(y, 1265, 3, -1, 1.63, t * 7, b, 12, w * 1.55)
    slash(x + 85, 1091, 284, -2.06, (q + 0.25) / 0.42, H[4])
    dust(x, 1267)
    dust(y, 1267)
    for j, at in enumerate(moments):
        spark(465, 1020, t - at, 1 if j < 3 else 1.55)
    if t > t0:
        u = t - t0
        weapon(528 + 239 * u, 1066 - 663 * u + 671 * u * u, u * 12, 3, 1.16)
    caption(4, 3, "刀剑争锋" if t < t0 else "一招定胜负", B(30, 30.34, 35.22, 35.75))


def victory():
    landscape()
    for r in range(3):
        army(450, 952 + 140 * r, 4, 15, 66, 1.26 + r * 0.25, 1)
        for j in range(8):
            flag(j * 141 - 29, 785 + 140 * r, 4, 0.54, 1, False, -0.05)
    shape(
        [
            (-110, 1670),
            (-120, 1403),
            (128, 1360),
            (317, 1303),
            (700, 1303),
            (1030, 1520),
            (1060, 1770),
        ],
        ink,
    )
    y = 653 - 110 * B(36.08, 37.15, 37.17, 37.43)
    flag(444, y, 4, 1.79, 1, True)
    fighter(305, 1303, 4, 1, 1.68, t * 1.9, -1.73 + 0.04 * sin(t * 3), 1)
    spark(444, 1314, t - 37.42, 1.18)
    a = S(37.42, 38.24)
    title(450, 203, "一 统 五 军", 94, a)
    label(450, 326, "CLAUDE", 85, ink, a)
    title(450, 1474, "赤旗登关", 41, a)


def frame(n):
    global t, c
    t = n / 30
    surf = ca.ImageSurface(ca.FORMAT_RGB24, 1080, 1920)
    c = ca.Context(surf)
    c.scale(1.2, 1.2)
    c.set_line_cap(ca.LINE_CAP_ROUND)
    c.set_line_join(ca.LINE_JOIN_ROUND)
    idx = n // 180
    v = t % 6
    z = 1 + 0.084 * smooth(0, 6, v)
    if idx == 4:
        z = 1.21 - 0.21 * smooth(0, 6, v)
    focus = (
        B(8.52, 9, 9.27, 9.87)
        + B(30.67, 31.06, 31.32, 31.9)
        + B(33.8, 34.4, 34.69, 35.33)
    )
    z += focus * 0.33
    shake = sum(
        exp(-max(0, t - a) * 10)
        for a in [9.07, 19.37, 20.62, 21.87, 26.8, 31.05, 32.22, 33.31, 34.39, 37.42]
        if t >= a
    )
    c.translate(
        450 + shake * 14 * sin(t * 132), 800 + shake * 17 * cos(t * 103) - focus * 94
    )
    c.scale(z, z)
    c.translate(-450, -800)
    [opening, clash, volley, breakthrough, mass, duel, victory][idx]()
    air()
    return surf
