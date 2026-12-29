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


from PIL import Image, ImageDraw, ImageFont
import io
import functools

K = "21232c"
W = "fffef8"
P = "ff8e84"
O = "ff9741"
M = "35b593"
B = "568cdd"
Y = "ffbe32"
CHINESE = os.getenv("STICK_LANG", "en").lower().startswith("zh")
if CHINESE:
    names = "小狗 小猫 兔子 狐狸 熊猫 小鹿 大象 狮子 猴子 企鹅".split()
    acts = "摇尾 逗线 蹦跳 回眸 啃竹 戏蝶 喷水 咆哮 荡藤 滑冰".split()
else:
    names = "Dog Cat Rabbit Fox Panda Deer Elephant Lion Monkey Penguin".split()
    acts = [
        "Tail wag",
        "Yarn play",
        "Hop",
        "Glance back",
        "Bamboo snack",
        "Butterfly chase",
        "Spray",
        "Roar",
        "Vine swing",
        "Skate",
    ]
tags = "dog cat rabbit fox panda deer elephant lion monkey penguin".split()
accent = [
    "f45548",
    "4383d9",
    "ed7e95",
    "f17b37",
    "38a783",
    "af7443",
    "5299c4",
    "df8532",
    "719846",
    "6969ca",
]
bg = [
    "fff0d8",
    "e4f2ff",
    "ffe8eb",
    "ffedda",
    "dff5e8",
    "f5e7d8",
    "e0f5fa",
    "fff0cc",
    "eff4d9",
    "e9e8ff",
]


def L(*p, h=K, w=6):
    shape(p, h, w)


def finish(fill, w=4, h=K):
    if fill:
        color(fill)
        c.fill_preserve()
    if w:
        color(h)
        c.set_line_width(w)
        c.stroke()
    else:
        c.new_path()


def curve(p, *points, h=K, w=6, fill=None):
    c.move_to(*p)
    for q in points:
        if len(q) == 2:
            c.line_to(*q)
        else:
            c.curve_to(*q)
    if fill:
        c.close_path()
    finish(fill, w, h)


def oval(x, y, a, b, fill=W, w=4, h=K, angle=0):
    c.save()
    c.translate(x, y)
    c.rotate(angle)
    c.scale(a, b)
    c.arc(0, 0, 1, 0, 2 * pi)
    c.restore()
    finish(fill, w, h)


def at(x, y, r=0):
    c.save()
    c.translate(x, y)
    c.rotate(r)


def eyes(x=0, y=0, d=13):
    for k in [-1, 1]:
        if cos(t * 2 + i) > 0.986:
            L((x + d * k - 3, y), (x + d * k + 3, y), w=3)
        else:
            oval(x + d * k, y, 3.1, 5, K, 0)


def cheek(x, y):
    oval(x, y, 6, 3, "ffb4a3", 0)


def smile(x, y):
    curve((x - 5, y), (x - 3, y + 5, x + 4, y + 5, x + 6, y - 1), w=2.7)


def scarf(x, y, h):
    curve(
        (x, y),
        (x - 17, y - 6, x - 20, y + 13, x - 45, y + 7 * sin(3 * t)),
        (x - 39, y + 10 + 7 * sin(3 * t)),
        (x - 20, y + 18, x - 18, y + 3, x, y + 7),
        fill=h,
        w=2.6,
    )
    L((x - 10, y), (x + 10, y), w=13)
    L((x - 10, y), (x + 10, y), w=8, h=h)


def foot(x, y):
    L((x, y), (x + 9, y), w=7)


def quad(x, y, a, b):
    for d in [-1, 1]:
        L((x, y), (x - 13 * d, 228), (x - 20 * d, 257))
        foot(x - 20 * d, 257)
        L((a, b), (a + 12 * d, 237), (a + 16 * d, 257))
        foot(a + 16 * d, 257)
    L((x, y), (a, b), w=8)


def pointy(d, x, y, fill=W):
    curve((x + d * 6, y - 17), (x + d * 33, y - 48), (x + d * 33, y - 5), fill=fill)
    L((x + d * 24, y - 21), (x + d * 28, y - 30), h=P, w=4)


def dog():
    b = (0.5 - 0.5 * cos(2 * t)) ** 2
    y = 190 + 32 * b
    at(110, 191, -0.68 + 0.57 * sin(6 * t))
    curve((0, 0), (-15, -5, -31, -22, -21, -46), w=8)
    c.restore()
    for d in [-1, 1]:
        L((108, 193), (99 + 14 * d, 225), (94 + 20 * d, 257))
        foot(94 + 20 * d, 257)
        xx = 185 + d * 15 + 30 * b
        L((185, y), (182 + d * 12, 234), (xx, 257))
        foot(xx, 257)
    L((108, 193), (185, y), (191, y - 25), w=8)
    scarf(191, y - 12, accent[i])
    at(192, y - 51, 0.12 * sin(2 * t))
    oval(0, 0, 41, 35)
    oval(-34, 1, 15, 30, "ad704e", 4, angle=0.37 + 0.23 * sin(4 * t))
    oval(38, -7, 11, 18, "ad704e", 4, angle=-0.29)
    eyes(9, -5, 12)
    cheek(-9, 5)
    oval(27, 13, 23, 14)
    oval(43, 8, 9, 6, K, 0)
    oval(21, 27, 6, 7 + 3 * sin(6 * t), P, 2)
    smile(19, 17)
    c.restore()


def cat():
    f = (0.5 - 0.5 * cos(t * 2)) ** 3
    curve(
        (114, 243),
        (56, 255, 45, 202, 70, 180 + 14 * sin(t)),
        (91, 161 + 14 * sin(t), 61, 145 + 13 * sin(t), 50, 166 + 13 * sin(t)),
        w=8,
    )
    L((104, 247), (130, 221), (143, 187))
    L((104, 247), (112, 256), (137, 256))
    L((110, 240), (131, 237), (123, 254))
    L((143, 190), (153, 256), (166, 256))
    x = 219 + 25 * f
    curve(
        (173, 260),
        (196, 251, 173, 237, 190, 245),
        (199, 250, 201, 262, x, 258),
        h=P,
        w=3,
    )
    at(x, 238, -f * 2)
    oval(0, 0, 21, 21, "ff8989", 3)
    for k in [-1, 0, 1]:
        curve((-17, k * 9), (-9, k * 9 - 9, 8, k * 9 - 9, 17, k * 9), w=2, h="b9475c")
    curve((-12, -16), (4, -6, 6, 11, 16, 12), w=2, h="b9475c")
    c.restore()
    L((142, 193), (174, 196 + 15 * f), (194 + 36 * f, 178 + 43 * f), w=6)
    dot(194 + 36 * f, 178 + 43 * f, 5, K)
    scarf(143, 190, B)
    at(147, 150, 0.1 + 0.21 * f)
    for k in [-1, 1]:
        pointy(k, 0, 0)
    oval(0, 0, 43, 36)
    eyes(8, 1)
    dot(9, 8, 3, P)
    smile(4, 10)
    smile(14, 10)
    for k in [-1, 1]:
        for h in [6, 13]:
            L((28 * k, h), (54 * k, h * 2 - 8), w=2.7)
    c.restore()


def rabbit():
    b = max(0, sin(2 * t)) ** 1.45
    y = 211 - 52 * b
    dot(106, y + 14, 13, K)
    dot(106, y + 14, 9, W)
    for d in [-1, 1]:
        x = 140 + 17 * d + 13 * b * d
        L(
            (132, y + 12),
            (x + 18, y + 20),
            (x, y + 46 - 10 * b),
            (x + 19, y + 46 - 8 * b),
        )
    L((123, y + 20), (159, y - 10), w=8)
    L((157, y - 7), (186, y + 17 - 22 * b), (206, y + 15 - 24 * b))
    at(209, y + 15 - 24 * b, -0.52)
    curve((-8, -19), (8, -19), (0, 23), fill=O, w=3)
    for j in [-1, 1]:
        L((0, -18), (j * 7, -29), w=5, h=M)
    c.restore()
    scarf(158, y - 11, accent[i])
    at(162, y - 46, -0.1 * b)
    for k in [-1, 1]:
        r = 0.28 * k - 0.26 * b
        oval(15 * k, -55, 12, 37, W, angle=r)
        oval(15 * k, -55, 5, 27, "ffb0ba", 0, angle=r)
    oval(0, 0, 37, 32)
    eyes(8)
    cheek(-13, 9)
    dot(12, 8, 3, P)
    smile(11, 11)
    c.restore()


def fox():
    at(124, 214, 0.41 * sin(t * 2))
    curve(
        (0, 2), (-80, 40, -102, -22, -64, -105), (-53, -56, 2, -66, 0, 2), fill=O, w=5
    )
    curve(
        (-77, -56),
        (-75, -74, -71, -91, -64, -105),
        (-60, -87, -42, -75, -34, -71),
        (-53, -57),
        (-54, -69),
        fill=W,
        w=3,
    )
    c.restore()
    quad(133, 208, 196, 193)
    L((196, 193), (189, 168))
    scarf(195, 190, "008f91")
    at(190, 149, 0.17 * sin(t * 2))
    c.scale(-1, 1)
    for k in [-1, 1]:
        pointy(k, 0, 0, O)
    curve((-44, 5), (-47, -44, 45, -48, 45, 4), (8, 36), fill=O)
    curve(
        (-44, 5), (-14, -3, -2, 14, 8, 18), (20, 8, 28, 2, 45, 4), (8, 36), fill=W, w=2
    )
    eyes(7, 2, 16)
    oval(9, 25, 7, 5, K, 0)
    c.restore()


def panda():
    for k in [-1, 1]:
        L((158, 225), (158 + k * 42, 243), (158 + k * 51, 251), w=11)
        oval(158 + k * 55, 247, 11, 14, K)
    oval(157, 214, 31, 39, W, 6)
    at(195, 186, 0.28 + 0.1 * sin(4 * t))
    L((0, -50), (0, 64), w=10)
    L((0, -50), (0, 64), w=6, h=M)
    for y in [-32, 0, 32]:
        L((-5, y), (5, y), w=3)
    for k in [-1, 1]:
        oval(k * 14, -55, 8, 23, M, 3, angle=k * 0.78)
    c.restore()
    L((145, 191), (143, 209), (193, 195), w=11)
    L((172, 184), (197, 197), w=10)
    at(151, 149, 0.11 * sin(4 * t))
    for d in [-1, 1]:
        dot(32 * d, -29, 15, K)
    oval(0, 0, 45, 39)
    for k in [-1, 1]:
        oval(16 * k, 0, 11, 15, K, 0, angle=k * 0.45)
        dot(16 * k + 3, -2, 3, W)
    oval(3, 11, 5, 3, K, 0)
    smile(4, 15)
    L((10, 17), (45, 6 + 5 * sin(6 * t)), h=M, w=4)
    c.restore()


def deer():
    quad(103, 185, 178, 183)
    L((178, 184), (191, 129), w=8)
    oval(91, 176, 8, 14, "bb8458", 3, angle=-0.68)
    scarf(186, 157, M)
    at(190, 124, -0.18 + 0.13 * sin(t * 2))
    for d in [-1, 1]:
        L((d * 18, -19), (d * 36, -43), (d * 36, -67), w=5, h="854b33")
        L((d * 36, -46), (d * 51, -51), (d * 56, -61), w=5, h="854b33")
        L((d * 26, -33), (d * 21, -51), w=5, h="854b33")
        oval(d * 36, -11, 10, 19, "e1ac78", 3, angle=d * 1.05)
    oval(0, 0, 33, 30, "f7c996")
    eyes(8, 0, 11)
    cheek(-11, 10)
    oval(20, 15, 16, 12, W, 2)
    dot(31, 11, 5, K)
    c.restore()
    at(260 + 17 * sin(t), 102 + 19 * sin(t * 2), 0.5 * sin(t))
    for d in [-1, 1]:
        oval(d * 6, -3, 3 + 4 * abs(sin(t * 6)), 10, O, 2, angle=d * 0.5)
    L((0, 0), (0, 10), w=3)
    c.restore()


def elephant():
    quad(91, 198, 168, 194)
    curve((92, 197), (62, 202, 83, 223, 58, 229 + 9 * sin(t)), w=4)
    scarf(169, 192, "e44e40")
    at(177, 150, 0)
    oval(0, 0, 49, 45, "bfdbed")
    oval(-37, 1, 28, 35, "a9cce3", angle=0.16 * sin(3 * t))
    oval(-40, 1, 15, 22, "ebafb5", 0)
    eyes(18, 0, 10)
    cheek(6, 10)
    for w, h in [(23, K), (15, "bfdbed")]:
        curve((32, 24), (32, 75, 86, 70, 79, -4), w=w, h=h)
    curve((25, 29), (35, 40, 49, 30, 51, 25), (38, 55, 19, 43, 25, 29), fill=W, w=2)
    c.restore()
    for j in range(8):
        f = (t / pi + j / 8) % 1
        oval(
            256 - (93 + j * 10) * f,
            138 - 370 * f + 341 * f * f,
            4,
            8,
            "43ace8",
            0,
            angle=-0.45 + 1.44 * f,
        )


def lion():
    r = max(0, sin(t)) ** 2
    quad(106, 196, 187, 196)
    curve((105, 196), (65, 206, 56, 176, 52, 142 + 12 * sin(t * 2)), w=5)
    oval(52, 142 + 12 * sin(t * 2), 8, 14, "aa5424", 3, angle=-0.35)
    at(186, 144 - 8 * r, -0.23 * r)
    p = [
        (cos(j * pi / 16) * (62 + 7 * (j % 2)), sin(j * pi / 16) * (59 + 7 * (j % 2)))
        for j in range(32)
    ]
    shape(p, "b15429")
    L(*p, p[0], w=4)
    for k in [-1, 1]:
        oval(31 * k, -25, 12, 12, Y, 3)
    oval(0, 0, 40, 38, "ffce66")
    eyes(7, -6)
    oval(10, 15, 11, 3 + 12 * r, K, 1)
    oval(10, 17 + 6 * r, 6, 1 + 5 * r, P, 0)
    oval(9, 4, 7, 5, K, 0)
    c.restore()
    for k in [-1, 0, 1]:
        if r > 0.1:
            L((261, 149 + 9 * k), (261 + 21 * r, 149 + 17 * k), h="d57726", w=4)


def monkey():
    at(160, 36, 0.42 * sin(t))
    L((0, 0), (0, 72), h="486733", w=5)
    for d in [-1, 1]:
        oval(11 * d, 14 + 8 * d, 5, 15, "80b742", 2, angle=-d * 1.05)
    curve((7, 176), (97, 200, 105, 136, 77, 141), (57, 144, 69, 169, 82, 159), w=6)
    L((-12, 137), (4, 179), (30, 193), (48, 183))
    L((4, 179), (-19, 194), (-12, 213))
    L((-12, 140), (-56, 119), (-51, 84 - 16 * sin(4 * t)))
    L((9, 142), (33, 94), (0, 70))
    dot(0, 70, 6, K)
    scarf(-3, 147, "f05036")
    at(-9, 115, 0.1 * sin(3 * t))
    for d in [-1, 1]:
        oval(d * 37, 1, 13, 15, "f9cca1", 4)
    oval(0, 0, 37, 34, "92613c")
    for k in [-1, 1]:
        oval(k * 12, -4, 16, 18, "ffe4be", 0)
    oval(0, 12, 24, 15, "ffe4be", 0)
    eyes(0, -3, 11)
    smile(1, 12)
    c.restore()
    c.restore()


def penguin():
    a = sin(t)
    at(158 + 44 * a, 252, 0.17 * cos(t))
    for d in [-1, 1]:
        u = d * 26 + 10 * cos(t * 3)
        L((0, -43), (u, -6))
        oval(u, -3, 17, 6, O, 3)
        L((u - 13, 6), (u + 14, 6), (u + 18, 2), w=3)
        L((d * 22, -90), (d * 62, -74 + 22 * d * cos(3 * t)), w=9)
    oval(0, -70, 34, 50, K)
    oval(0, -66, 26, 39, W, 0)
    oval(0, -126, 42, 39, K)
    for d in [-1, 1]:
        oval(d * 13, -121, 19, 24, W, 0)
    eyes(0, -124)
    curve((-10, -116), (10, -116), (0, -106), fill=O, w=2)
    scarf(0, -91, "f35643")
    c.restore()
    L((62, 263), (118 + 44 * a, 263), h="85aedb", w=3)


funcs = [dog, cat, rabbit, fox, panda, deer, elephant, lion, monkey, penguin]


@functools.lru_cache(None)
def textsurf(s, size, col):
    f = ImageFont.truetype(display_font(), size * 3, index=0)
    a = Image.new("RGBA", (510, 110))
    ImageDraw.Draw(a).text((255, 55), s, anchor="mm", font=f, fill="#" + col)
    buf = io.BytesIO()
    a.save(buf, format="PNG")
    buf.seek(0)
    return ca.ImageSurface.create_from_png(buf)


def draw(j, n, clean=False, z=2):
    global c, i, t
    i = j
    t = n * pi / 36
    surf = ca.ImageSurface(ca.FORMAT_ARGB32, 320 * z, 356 * z)
    c = ca.Context(surf)
    c.scale(z, z)
    c.set_line_cap(ca.LINE_CAP_ROUND)
    c.set_line_join(ca.LINE_JOIN_ROUND)
    if not clean:
        color("fffdf8")
        c.paint()
        oval(160, 158, 121, 121, bg[i], 0)
        oval(160, 263, 85, 5, blend(bg[i], accent[i], 0.23), 0)
        c.select_font_face("Helvetica", 0, 1)
        c.set_font_size(15)
        color(accent[i])
        c.move_to(22, 34)
        c.show_text("%02d" % (i + 1))
        at(160, 308)
        title = names[i] + " · " + acts[i]
        if CHINESE:
            c.scale(1 / 3, 1 / 3)
            c.set_source_surface(textsurf(title, 23, K), -255, -55)
            c.paint()
        else:
            c.set_font_size(21)
            ext = c.text_extents(title)
            c.move_to(-ext[0] - ext[2] / 2, -ext[1] - ext[3] / 2)
            color(K)
            c.show_text(title)
        c.restore()
    funcs[j]()
    buf = io.BytesIO()
    surf.write_to_png(buf)
    buf.seek(0)
    return Image.open(buf).convert("RGBA")


def sheet(n):
    a = Image.new("RGB", (1600, 712), "#fffdf8")
    for j in range(10):
        a.paste(
            draw(j, n).resize((320, 356), Image.Resampling.LANCZOS),
            (320 * (j % 5), 356 * (j // 5)),
        )
    return a


def frame(n):
    image = sheet(n % 72)
    buf = io.BytesIO()
    image.save(buf, format="PNG")
    buf.seek(0)
    return ca.ImageSurface.create_from_png(buf)
