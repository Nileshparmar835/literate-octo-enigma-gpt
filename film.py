"""Chowk | deterministic layered animation. World units at 450 x 800."""

import cairocffi as ca, numpy as np, cv2, json, random, functools, sys, subprocess, os
from math import *
from PIL import Image, ImageDraw, ImageFont
from multiprocessing import Pool

cv2.setNumThreads(1)
import camera

with open(os.getenv("CHOWK_TRACK", "episode.json")) as track_file:
    shots = json.load(track_file)
camera.validate(shots)
ends = np.cumsum([round(s["seconds"] * 30) for s in shots])
ink = "1b1124"
gold = "ffce65"
cream = "fff0bc"


def ease(x):
    x = min(1, max(0, x))
    return x * x * (3 - 2 * x)


def mix(a, b, t):
    return a + (b - a) * t


@functools.cache
def rgba(v):
    return tuple(i / 255 for i in bytes.fromhex(v + ("ff" if len(v) == 6 else "")))


def color(v):
    if isinstance(v, str):
        c.set_source_rgba(*rgba(v))
    else:
        c.set_source(v)


def grad(x, y, u, v, *cols):
    g = ca.LinearGradient(x, y, u, v)
    for i, a in enumerate(cols):
        g.add_color_stop_rgba(i / (len(cols) - 1), *rgba(a))
    return g


def finish(f, b=ink, w=1.6):
    if f:
        color(f)
        c.fill_preserve()
    if b:
        color(b)
        c.set_line_width(w)
        c.stroke()
    else:
        c.new_path()


def O(x, y, a, d, f, b=ink, w=1.6):
    c.save()
    c.translate(x, y)
    c.scale(a, d)
    c.new_sub_path()
    c.arc(0, 0, 1, 0, tau)
    c.restore()
    finish(f, b, w)


def R(x, y, a, d, f, b=ink, w=1.6):
    c.rectangle(x, y, a, d)
    finish(f, b, w)


def P(points, f, b=ink, w=1.6):
    c.move_to(*points[:2])
    for i in range(2, len(points), 2):
        c.line_to(*points[i : i + 2])
    c.close_path()
    finish(f, b, w)


def L(points, b=ink, w=1.6):
    c.move_to(*points[:2])
    for i in range(2, len(points), 2):
        c.line_to(*points[i : i + 2])
    finish(None, b, w)


def B(p, b=ink, w=1.6, f=None):
    c.move_to(*p[:2])
    for i in range(2, len(p), 6):
        c.curve_to(*p[i : i + 6])
    finish(f, b, w)


def push(x, y, a=0, s=1):
    c.save()
    c.translate(x, y)
    c.rotate(a)
    c.scale(s, s)


def pop():
    c.restore()


def glow(x, y, r, col):
    g = ca.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *rgba(col))
    g.add_color_stop_rgba(1, *rgba(col[:6] + "00"))
    O(x, y, r, r, g, None)


@functools.cache
def letters(msg, size, col):
    font = ImageFont.truetype(
        os.getenv(
            "HINDI_FONT", "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf"
        ),
        size * 4,
    )
    l, t, r, b = font.getbbox(msg)
    im = Image.new("RGBA", (r - l + 8, b - t + 8))
    ImageDraw.Draw(im).text((4 - l, 4 - t), msg, font=font, fill="#" + col)
    a = np.array(im)[:, :, [2, 1, 0, 3]].copy()
    a[:, :, :3] = (
        a[:, :, :3]
        * a[
            :,
            :,
            3:,
        ].astype(float)
        / 255
    ).astype("uint8")
    return ca.ImageSurface.create_for_data(a, ca.FORMAT_ARGB32, *im.size)


def title(x, y, msg, size, col):
    im = letters(msg, size, col)
    push(x, y, 0, 0.25)
    c.set_source_surface(im, -im.get_width() / 2, -im.get_height() / 2)
    c.paint()
    pop()


def arm(x, y, u, v, side=1):
    dx = u - x
    dy = v - y
    d = max(0.1, hypot(dx, dy))
    h = sqrt(max(0, 57**2 - d * d / 4)) * side
    a = (x + u) / 2 - h * dy / d
    b = (y + v) / 2 + h * dx / d
    L([x, y, a, b, u, v], ink, 7)
    L([x, y, a, b, u, v], "b96736", 3.4)
    O(u, v, 5, 5, "b96b38")


def person(x, y, m, t, mood, look=0, tilt=0, hands=None, ride=False, kit=None):
    # pivot at mid-face, body local to neck
    push(x, y)
    s = 1 if m else -1
    if not ride:
        O(-18, 262, 77, 9, "27143255", None)
        for i in [-1, 1]:
            L([i * 15, 176, i * 18, 258], ink, 6)
            L([i * 15, 176, i * 18, 258], "514051", 2)
            O(i * 18 + 4 * s, 259, 10, 4, "371f30")
    elif ride != "front":
        for i in [-1, 1]:
            a = 19 * i * cos(t)
            b = 19 * i * sin(t)
            L([0, 161, 47 + a, 187 + b * 0.6, 21 + a, 237 + b], ink, 7)
            O(25 + a, 237 + b, 11, 4, "552f30")
    dark, mid, light = (
        ("0d3344", "087473", "37b4a1") if m else ("641c37", "bd3036", "fc6541")
    )
    if kit:
        dark, mid, light = kit
    B(
        [
            -36,
            65,
            -48,
            106,
            -55,
            171,
            -27,
            182,
            -12,
            189,
            29,
            190,
            38,
            174,
            50,
            146,
            44,
            91,
            34,
            64,
            21,
            51,
            -20,
            51,
            -36,
            65,
        ],
        ink,
        3,
        grad(-44, 0, 46, 0, dark, mid, light, mid),
    )
    B(
        [-39, 102, -41, 165, -24, 176, 40, 157, 34, 192, -20, 193, -34, 174],
        dark,
        1,
        dark,
    )
    if not m:
        for j in range(7):
            L([-39, 79 + j * 13, 39, 79 + j * 13], "ffcc6955", 1)
        for j in range(6):
            L([-32 + 13 * j, 70, -32 + 13 * j, 160], "45153870", 1)
    else:
        R(-29, 107, 24, 22, mid, ink, 1)
        L([-29, 108, -17, 116, -5, 108], ink, 1)
        R(-23, 99, 3, 9, cream)
    for j in range(4):
        O(s * -5, 85 + 15 * j, 2, 2, gold, ink, 0.7)
    P([-32, 56, 0, 68, -18, 82], gold)
    P([32, 56, 0, 68, 20, 81], gold)
    if m:
        P([14, 60, 32, 55, 39, 126, 18, 122], cream, ink, 1.3)
        for j in (66, 70, 110, 114):
            L([18 + (j - 66) * 0.08, j, 33 + (j - 66) * 0.1, j + 2], "aa2f25", 2)
    if not hands:
        arm(-34, 78, -35, 137, 1)
        arm(34, 78, 31, 143, -1)
    push(0, 1 + sin(t * 3) * 1.4, tilt + 0.026 * sin(t * 3.2))
    O(
        0,
        0,
        60,
        60,
        grad(-52, 32, 45, -18, "753337", "bf612d", "e49440", "ffb854"),
        ink,
        3.1,
    )
    B(
        [-59, -3, -53, 42, -7, 70, 48, 32, 10, 84, -60, 58, -59, -3],
        "592439",
        0.8,
        "59243988",
    )
    B([-48, -28, -39, -45, -17, -53, 12, -52], "ffdc83", 2)
    if m:
        B(
            [-62, -15, -69, -100, 50, -98, 62, -27, 21, -28, -15, -19, -62, -15],
            ink,
            3,
            grad(-50, -60, 40, -22, "ac2b24", "f45524", "ffb329"),
        )
        for j in range(3):
            B(
                [
                    -58,
                    -19 - j * 10,
                    -38,
                    -19 - j * 12,
                    22,
                    -31 - j * 15,
                    40,
                    -54 - j * 6,
                ],
                "842328",
                1.7,
            )
        P([-69, -12, -60, -22, 61, -36, 66, -28], gold, ink, 2)
        O(-19, 32, 5, 4, "a8422c66", None)
    else:
        B(
            [
                -60,
                -9,
                -54,
                -89,
                43,
                -77,
                59,
                -17,
                41,
                -10,
                6,
                -43,
                -18,
                -24,
                -35,
                -8,
                -41,
                -9,
                -60,
                -9,
            ],
            ink,
            3,
            ink,
        )
        for j in range(4):
            L([-39 + j * 12, -41 - j * 2, -32 + j * 12, -33 - j * 2], "554758", 1.3)
        P([-46, -38, -61, -60, -27, -46], ink)
    blink = (t + 0.6 * m + 0.32) % 3.4 < 0.105
    happy = mood in ("happy", "smile", "ride", "away", "nod")
    shock = mood in ("shock", "second", "both")
    c.translate((-7 if m else 7) + look * 3 * sin(2.7 * t), 1)
    for i in (-1, 1):
        x = i * 16
        if blink:
            L([x - 5, 4, x + 5, 4], ink, 2.8)
        elif happy and not ride:
            B([x - 7, 4, x - 4, -4, x + 4, -4, x + 7, 4], ink, 3.8)
        else:
            if shock:
                O(x, 4, 12, 13, "fff7dc", ink, 2)
            O(x + look * 2, 5 + (2 if look else 0), 3.7, 5.4, ink, None)
            O(x + look * 2 + 1, 3, 1, 1, cream, None)
        if not happy:
            L(
                [x - 7, -7 + i * (-5 if mood == "sad" else (5 if mood == "doubt" else 1)), x + 6, -9 + i * 4 if mood == "sad" else -9 - i * 3],
                ink,
                2.6,
            )
    if happy:
        B([-14, 24, -7, 29, 8, 29, 14, 24, 10, 43, -9, 43, -14, 24], ink, 2, "501932")
        B([-9, 27, -4, 30, 7, 30, 10, 27], cream, 2.5)
    elif shock:
        O(0, 29, 6, 8, "511b2d")
    else:
        B([-7, 31, -5, 27, 5, 27, 9, 29], ink, 2.7)
    if m:
        for i in [-1, 1]:
            B(
                [
                    0,
                    19,
                    i * 8,
                    11,
                    i * 18,
                    26,
                    i * 24,
                    18,
                    i * 22,
                    31,
                    i * 6,
                    24,
                    0,
                    22,
                ],
                ink,
                2,
                ink,
            )
    pop()
    pop()


@functools.cache
def grain(w):
    h = w * 16 // 9
    y, x = np.ogrid[-1 : 1 : h * 1j, -1 : 1 : w * 1j]
    rng = np.random.default_rng(7)
    return np.clip(
        127
        - 7 * (x * x + y * y) ** 1.4
        + rng.normal(0, 2, (h, w))
        + cv2.resize(rng.normal(0, 4, (h // 15, w // 15)), (w, h)),
        0,
        255,
    ).astype(np.uint8)


def street(u, t):
    # Forward traveling camera. Vanishing point and height follow separate curves.
    q = ease(u)
    v = 308 + 213 * q
    eye = 181 - 144 * q
    camx = 53 * cos(pi * u)
    R(-200, -200, 900, 1300, grad(0, -80, 0, v, "554779", "ee9070", "ffe8a5"), None)
    O(254, v - 54, 49, 49, "ffefae", None)
    glow(250, v - 68, 144, "ffc948b0")
    R(-200, v, 900, 1000, grad(0, v, 0, 860, "e8ae6d", "9c5045", "472a40"), None)

    def pt(x, y, z):
        return [225 + (x - camx) * 390 / z, v + (eye - y) * 390 / z]

    def quad(x1, x2, y1, y2, z, col):
        P(pt(x1, y1, z) + pt(x2, y1, z) + pt(x2, y2, z) + pt(x1, y2, z), col, ink, 0.9)

    for z in sorted(
        [35 + ((j * 183 + u * 662) % 3660) for j in range(20)], reverse=True
    ):
        j = round((z - 35 - u * 662) / 183) % 20
        for s in [-1, 1]:
            x = s * 180
            h = 215 + ((j + 2 * s) * 73) % 150

            def wall(y1, y2, d1, d2, col):
                P(
                    pt(x, y1, d1) + pt(x, y1, d2) + pt(x, y2, d2) + pt(x, y2, d1),
                    col,
                    ink,
                    0.9,
                )

            wall(0, h, z, z + 183, ["ac6061", "e49b58", "81819b", "df7644"][j % 4])
            quad(x, 3 * x, 0, h, z, "784055")
            wall(h - 10, h + 3, z, z + 183, "512b43")
            wall(0, 123, z + 51, z + 126, "372944")
            for a in [14, 72, 130]:
                wall(151, 199, z + a, z + a + 40, "412e45")
                wall(158, 192, z + a + 4, z + a + 35, "ffce70")
            wall(114, 128, z + 27, z + 148, "b33532")
            P(
                pt(x, 0, z)
                + pt(x, 0, z + 183)
                + pt(148 * s, 0, z + 183)
                + pt(148 * s, 0, z),
                "cf956b",
                ink,
                1,
            )
            for a in range(0, 180, 30):
                L(
                    pt(s * (78 + j * 3), 0, z + a) + pt(s * (79 + j * 3), 0, z + a + 9),
                    "64343d88",
                    1,
                )
            if j % 2 == 0:
                L(pt(s * 153, 0, z) + pt(s * 153, 286, z), "302137", max(1, 2100 / z))
        if j % 2 == 0:
            B(
                pt(-153, 273, z) + pt(-45, 195, z) + pt(82, 228, z) + pt(153, 273, z),
                ink,
                1.3,
            )


def rooftops(u, t):
    # Perspective fly-in looking along the market road.
    q = ease(u)
    eye = 675 - 403 * q
    v = 54 + 222 * q
    cx = -135 + 202 * q
    R(
        -300,
        -400,
        1200,
        1500,
        grad(0, -10, 0, v + 55, "82add3", "ffe3af", "ebac73"),
        None,
    )
    O(338, v - 48, 38, 38, "fff7d1", None)
    glow(338, v - 48, 162, "ffe79c9e")
    R(-300, v, 1100, 1300, grad(0, v, 0, 850, "dea96f", "9b6d58", "5b4350"), None)

    def xy(x, h, z):
        return [225 + (x - cx) * 440 / z, v + (eye - h) * 440 / z]

    def face(verts, col, w=1):
        P(sum([xy(*a) for a in verts], []), col, ink, w)

    rng = random.Random(68)
    for j in range(65):
        x = rng.uniform(-120, 600) - q * 34
        y = v + rng.uniform(-12, 76)
        R(x, y, 46, 128, rng.choice(["a16b68", "a97567", "ca946c"]), "815352", 0.5)
        R(x + 3, y - 5, 14, 5, "67434c", None)
    for j in range(245):
        x = rng.uniform(-155, 155)
        z = 90 + ((rng.random() * 1800 - 665 * (u * 0.45 + 0.55 * q)) % 1800)
        L(xy(x, 0, z) + xy(x + 4, 0, z + 7), "351e2d42", 1.7)
    for j in reversed(range(19)):
        z = 286 + j * 252 - 665 * (u * 0.45 + 0.55 * q)
        if z < 38:
            continue
        d = z + 252
        for s in [-1, 1]:
            x = s * 161
            b = x + 335 * s
            h = 172 + (j * 47 + 32 * s) % 112
            face(
                [(x, 0, z), (b, 0, z), (b, h, z), (x, h, z)],
                ["ab5e4b", "bc8162", "816582"][j % 3],
            )
            face([(x, h, z), (b, h, z), (b, h, d), (x, h, d)], "f3c781")
            face(
                [(x, 0, z), (x, 0, d), (x, h, d), (x, h, z)],
                ["ce8149", "8c6170", "e3aa67", "a5775f"][(j + s) % 4],
            )
            for a in (12, 81, 150):
                face(
                    [
                        (x, h - 68, z + a),
                        (x, h - 68, z + a + 42),
                        (x, h - 17, z + a + 42),
                        (x, h - 17, z + a),
                    ],
                    "47324a",
                )
                for r in (4, 23):
                    face(
                        [
                            (x, h - 61, z + a + r),
                            (x, h - 61, z + a + r + 13),
                            (x, h - 24, z + a + r + 13),
                            (x, h - 24, z + a + r),
                        ],
                        "ffcb6a",
                    )
            for a in range(0, 240, 30):
                face(
                    [
                        (x, 96, z + a),
                        (x, 96, z + a + 30),
                        (x - 41 * s, 73, z + a + 30),
                        (x - 41 * s, 73, z + a),
                    ],
                    "aa2c33" if a % 60 else "ffcc7c",
                )
            face(
                [(x, 0, z + 35), (x, 0, d - 35), (x, 85, d - 35), (x, 85, z + 35)],
                "453047",
            )
            for a in range(10, 81, 10):
                L(xy(x, a, z + 37) + xy(x, a, d - 37), "c6a280", 0.8)
            for a in range(0, 241, 60):
                L(xy(x, 0, z + a) + xy(s * 126, 0, z + a), "45253a77", 2)
            if j % 2 == 0:
                L(xy(135 * s, 0, z) + xy(135 * s, 252, z), ink, 3)
                for r in range(3):
                    B(
                        xy(135 * s, 241 - r * 8, z)
                        + xy(135 * s, 163 - r * 8, z + 126)
                        + xy(135 * s, 168, z + 333)
                        + xy(135 * s, 241 - r * 8, z + 504),
                        ink,
                        1.3,
                    )
            if (j + s) % 3 == 0:
                a, y = xy(s * 115, 0, z + 48)
                push(a, y, 0, 440 / (z + 48))
                O(-22, 0, 48, 7, "41233873", None)
                L([0, 0, 4, -72], "4e3540", 7)
                for n in range(22):
                    w = n * 2.4
                    r = 39 * sqrt(n / 22)
                    O(
                        3 + cos(w) * r,
                        -105 + sin(w) * r,
                        23,
                        21,
                        ["455933", "6e852e", "8c9933"][n % 3],
                        "364929",
                        0.8,
                    )
                pop()
            if j % 3 != 2:
                a, y = xy(x + 70 * s, h, z + 78)
                f = 440 / (z + 78)
                push(a, y, 0, f)
                R(-29, -48, 58, 49, "38303e")
                O(0, -48, 29, 7, "554453")
                for k in (12, 24, 36):
                    L([-28, -k, 28, -k], "766775", 2)
                pop()
        if not j % 2:
            B(
                xy(-135, 221, z) + xy(-46, 151, z) + xy(52, 180, z) + xy(135, 221, z),
                ink,
                2,
            )
        face([(-4, 0, z), (-4, 0, z + 66), (4, 0, z + 66), (4, 0, z)], "f6da96")
    for j in range(3):
        x = 40 + j * 67 + 265 * u
        y = 245 + j * 69 - 149 * u
        r = 18 * sin(14 * t + j)
        B(
            [
                x - 23,
                y - r,
                x - 11,
                y - 6,
                x - 6,
                y - 6,
                x,
                y,
                x + 12,
                y - 4,
                x + 14,
                y - 3,
                x + 25,
                y - r,
            ],
            ink,
            3,
        )
    glow(320, v, 203, "ffd68845")


red = "e32c35"
blue = "258ad9"
green = "008553"
yellow = "ffc927"
kits = [
    ("731538", "df2638", "ff593f"),
    ("a14710", "ffad1b", "ffdd4b"),
    ("153975", "2364b6", "32b8ea"),
]


def guy(j, x, y, s, t, rot=0, standing=False, sad=False, look=1):
    push(x, y, rot, s)
    person(
        0,
        0,
        j == 1,
        t,
        (
            "shock"
            if sad
            else "doubt" if active in (9, 13, 16) else "happy" if standing else "ride"
        ),
        look,
        0,
        True,
        False if standing else "front",
        kits[j],
    )
    if j == 0 and not standing:
        B(
            [
                -64,
                19,
                -93,
                -102,
                56,
                -108,
                71,
                -10,
                34,
                -18,
                -16,
                -17,
                -39,
                8,
                -46,
                30,
                -48,
                35,
                -64,
                19,
            ],
            ink,
            4,
            grad(-60, -55, 33, -9, "761936", "fc3533", "fa7c35"),
        )
        B([-60, -22, -49, -70, 12, -73, 59, -34], cream, 7)
        L([-43, 28, -24, 54, 7, 61], ink, 6)
        O(-50, 9, 10, 10, "354158", ink, 3)
        O(-50, 9, 4, 4, cream)
    if j == 2:
        for a in [-10, 25]:
            O(a, 7, 15, 14, "bceaff23", ink, 3)
            L([a - 9, 4, a - 3, -3], "ffffffac", 2)
        L([5, 6, 10, 6], ink, 3)
        L([-26, 4, -56, -3], ink, 3)
    if standing:
        arm(
            -32,
            79,
            -81 if j == 0 else -55,
            11 + 24 * sin(7 * t + j) if j == 0 else 145 + 8 * cos(5 * t + j),
            1,
        )
        arm(
            33,
            79,
            77 if j == 2 else 49,
            10 + 25 * cos(6 * t + j) if j == 2 else 128 + 14 * sin(6 * t + j),
            -1,
        )
    pop()


def tyre(x, y, r, a):
    push(x, y, a, r / 32)
    O(0, 0, 32, 32, "222130", ink, 2.8)
    O(0, 0, 25, 25, "3e3946", ink, 2)
    O(0, 0, 19, 19, "b8c3ce", ink, 2)
    for i in range(6):
        c.rotate(pi / 3)
        P([2, 4, 12, 9, 16, 1], "353049", ink, 0.8)
    O(0, 0, 6, 6, "f4dab1")
    pop()


def van(j, x, y, s, t, dist, empty=False, alarm=False):
    push(x, y, 0, s)
    if active in (0, 12, 13, 14, 15, 20, 21, 22):
        P([-110, -4, 104, -4, 34, 24, -192, 24], "23132138", None)
    O(0, 1, 165 if j else 125, 10, "180e2485", None)
    if not empty:
        c.translate(0, 1.2 * sin(11 * t + j))
    if j == 0:
        for xx in [-83, 83]:
            tyre(xx, -34, 34, dist / 34)
        L([-83, -34, 2, -28, 47, -97, 83, -34], ink, 12)
        L([-83, -34, 2, -28, 47, -97, 83, -34], "a9b1bb", 6)
        B([-123, -59, -98, -99, -50, -97, -40, -53], red, 8)
        B([47, -53, 60, -80, 104, -79, 119, -55], red, 7)
        P(
            [-125, -93, -34, -84, 32, -102, 7, -39, -24, -42, -63, -73, -120, -77],
            red,
            ink,
            3,
        )
        O(-7, -54, 29, 26, "383344", ink, 4)
        for yy in range(-70, -49, 5):
            L([-24, yy, 10, yy], "b5a9af", 2)
        L([-115, -41, -52, -29, -7, -34], ink, 13)
        L([-115, -41, -52, -29, -7, -34], "aba1a1", 7)
        B([-101, -92, -55, -87, -34, -82, 4, -84], ink, 12)
        O(20, -97, 34, 20, grad(0, -113, 0, -81, "ff8054", "e32122", "951637"), ink, 3)
        L([6, -98, 29, -98], cream, 3)
        L([50, -92, 44, -126, 30, -131], ink, 6)
        O(66, -100, 15, 17, "ffdf7b", ink, 4)
        glow(76, -101, 37, "ffcd5966")
        if not empty:
            guy(0, -25, -202, 0.66, t, 0.14, False, alarm)
            L([-36, -91, 5, -78, -15, -38, -4, -38], ink, 10)
            L([-12, -153, 9, -116, 38, -130], ink, 7)
            L([-12, -153, 9, -116, 38, -130], "bc682e", 3.4)
            L([-44, -156, -30, -125, 32, -131], ink, 6)
            B(
                [
                    -49,
                    -160,
                    -79,
                    -147 + 8 * sin(13 * t),
                    -88,
                    -179,
                    -137,
                    -145 + 7 * cos(9 * t),
                ],
                "ec2e24",
                10,
            )
        O(-121, -85, 7, 5, "ff372d")
    elif j == 1:
        P([-136, -45, -136, -180, -50, -205, 69, -193, 124, -90, 125, -48], ink, ink, 4)
        R(-118, -155, 96, 85, "683d37")
        R(-110, -148, 70, 54, "89babe")
        R(-112, -103, 29, 31, "402737")
        P([-5, -162, 64, -162, 106, -78, -5, -78], "9fd3d5", ink, 4)
        P([64, -162, 86, -166, 132, -87, 104, -81], "538397", ink, 3)
        L([85, -144, 110, -101], "e1fcfb", 3)
        if not empty:
            guy(1, 35, -124, 0.40, t, 0.04, False, alarm)
            L([45, -94, 61, -76, 86, -88], ink, 4)
        P(
            [-136, -79, 95, -79, 106, -96, 132, -91, 133, -29, -136, -29],
            grad(0, -90, 0, -30, "10ab61", "00844f", "044334"),
            ink,
            3,
        )
        R(-135, -68, 264, 6, cream)
        B(
            [
                -143,
                -150,
                -140,
                -206,
                -110,
                -204,
                -60,
                -204,
                23,
                -205,
                82,
                -216,
                91,
                -155,
                -8,
                -169,
                -106,
                -158,
                -143,
                -150,
            ],
            ink,
            4,
            grad(0, -205, 0, -155, "ffef6b", "ffac17"),
        )
        R(-138, -154, 17, 79, "222534")
        R(-20, -161, 15, 86, "282438")
        R(-128, -51, 44, 16, yellow)
        title(-106, -43, "ऑटो", 10, ink)
        O(129, -71, 8, 12, "ffe892")
        for xx in [-90, 104]:
            tyre(xx, -27, 27, dist / 27)
        B([70, -34, 74, -70, 126, -73, 139, -39], yellow, 7)
    else:
        B(
            [
                -166,
                -54,
                -161,
                -103,
                -128,
                -103,
                -102,
                -133,
                -74,
                -166,
                8,
                -160,
                38,
                -150,
                72,
                -142,
                87,
                -108,
                108,
                -101,
                165,
                -94,
                179,
                -80,
                173,
                -38,
                115,
                -24,
                -85,
                -25,
                -166,
                -39,
            ],
            ink,
            4,
            grad(0, -167, 0, -26, "a6e2fb", "268ddd", "1259ae", "122f65"),
        )
        P([-121, -98, -75, -141, -25, -143, -25, -98], "233f61", ink, 3)
        P(
            [-14, -144, 22, -143, 53, -133, 89, -98, -14, -98],
            grad(0, -140, 30, -103, "5084a4", "acd4d3"),
            ink,
            4,
        )
        if not empty:
            c.save()
            c.rectangle(-13, -145, 95, 47)
            c.clip()
            guy(2, 22, -120, 0.34, t, 0.09, False, alarm)
            pop()
        L([-14, -94, 81, -94, 72, -48, -12, -48, -14, -94], "153f69", 1.5)
        L([-4, -86, 14, -86], cream, 3)
        L([-154, -79, 127, -79], "a4d9fa", 2)
        O(82, -99, 14, 7, blue, ink, 3)
        P([129, -83, 163, -76, 169, -61, 138, -66], "fff2a0")
        R(-161, -80, 20, 16, "fe4132")
        L([-64, -36, 65, -36], ink, 5)
        for xx in [-105, 103]:
            tyre(xx, -32, 32, dist / 32)
    pop()


def kite(x, y, s, a, col):
    push(x, y, a, s)
    P([0, -47, 43, 0, 0, 52, -43, 0], col, ink, 2)
    P([0, -47, 0, 52, -43, 0], cream, ink, 1)
    B([-43, 0, -25, -24, 27, -24, 43, 0], ink, 1.5)
    P([0, 51, 14, 68, -13, 68], col, ink, 1.2)
    pop()


def tree(x, y, s):
    push(x, y, 0, s)
    P([-12, 0, -5, -101, -45, -159, 0, -130, 34, -184, 8, -102, 13, 0], "79412d")
    for j in range(33):
        a = 2.4 * j
        r = 76 * sqrt(j / 33)
        b = sin(a) * r * 0.7
        O(
            r * cos(a),
            -174 + b,
            32,
            28,
            ["345639", "52762d", "9ba537", "c2b83e"][
                max(0, min(3, int(1.35 - b / 27)))
            ],
            "293722",
            1,
        )
    for j in range(135):
        a = 2.4 * j
        r = 85 * sqrt(j / 135)
        xx = r * cos(a)
        yy = -174 + 0.79 * r * sin(a)
        L(
            [xx, yy, xx + 3, yy - 2, xx + 5, yy],
            ["f4ed7266", "153c3077", "17361a88"][j % 3],
            1.6,
        )
    pop()


def flags(y, t):
    for n in range(-2, 3):
        x = n * 450
        B([x, y, x + 125, y + 90, x + 325, y + 90, x + 450, y], ink, 2)
        for j in range(15):
            a = j / 15
            b = y + 270 * a * (1 - a)
            P(
                [
                    x + j * 30,
                    b,
                    x + j * 30 + 25,
                    b + 17 * (1 - 2 * a),
                    x + j * 30 + 11 + 7 * sin(4 * t + j),
                    b + 36,
                ],
                ["f75329", "faf1c6", "1ca58b", "f8c231", "b54da0"][j % 5],
                ink,
                0.9,
            )


def facevan(j, u, t):
    frontland(j, u, t)
    q = ease(u)
    push(
        225 - 44 * cos(pi * u),
        578 + 48 * q + 3 * sin(13 * t),
        0.035 * sin(t * 4),
        0.77 + 0.31 * q,
    )
    O(0, 4, 179 if j else 77, 15, "2a172e77", None)
    if j == 0:
        guy(0, 0, -262, 0.93, t, 0.03 * sin(t * 5))
        for a in [-1, 1]:
            L([a * 15, -111, a * 48, -95, a * 39, -43], ink, 14)
            L([a * 28, -191, a * 66, -157, a * 84, -165], ink, 10)
            L([a * 28, -191, a * 66, -157, a * 84, -165], "d88942", 5)
            L([a * 77, -161, a * 94, -197], ink, 4)
            O(a * 95, -200, 15, 10, "464c60")
        L([-93, -166, -42, -150, 42, -150, 93, -166], ink, 10)
        O(0, -86, 43, 78, red, ink, 4)
        O(0, -56, 18, 56, ink)
        for i in range(8):
            L(
                [
                    -11,
                    -105 + (13 * i + t * 170) % 91,
                    11,
                    -101 + (13 * i + t * 170) % 91,
                ],
                "5b4d50",
                3,
            )
        O(0, -144, 34, 34, cream, ink, 6)
        glow(0, -144, 90, "ffdc8a94")
    else:
        auto = j == 1
        w = 132 if auto else 181
        for side in (-1, 1):
            R(side * (w - 29) - 19, -69, 38, 69, ink)
            L([side * (w - 12), -162, side * (w + 21), -188], ink, 6)
            O(side * (w + 24), -191, 19, 11, ink)
        P(
            [-w, -48, -w + 4, -165, -w + 36, -302, w - 36, -302, w - 4, -165, w, -48],
            yellow if auto else blue,
            ink,
            4,
        )
        P(
            [-w + 12, -153, -w + 42, -278, w - 42, -278, w - 12, -153],
            grad(0, -282, 0, -128, "223451", "91b5cf"),
            ink,
            5,
        )
        guy(j, 0 if auto else -57, -224, 0.72, t)
        if not auto:
            L([-88, -199, -41, -112], ink, 7)
            O(-56, -151, 41, 41, None, ink, 7)
            roll = 0.28 * sin(3 * t)
            for side in (-1, 1):
                hx = -56 + side * 31 * cos(roll) - 24 * sin(roll)
                hy = -151 - 24 * cos(roll) - side * 31 * sin(roll)
                L([-56 + side * 23, -176, hx, hy], ink, 6)
                O(hx, hy, 6, 6, "c2783e", ink, 2)
        else:
            L([-43, -178, 43, -178], ink, 6)
            for side in (-1, 1):
                O(side * 33, -178, 5, 6, "cc8149", ink, 2)
        for side in (0, 1):
            L([w - 75 - 17 * side, -268, w - 112 - 17 * side, -214], "ffffff40", 7)
        B(
            [
                -w,
                -146,
                -w,
                -192,
                w,
                -192,
                w,
                -146,
                w + 12,
                -27,
                w,
                -30,
                0,
                -30,
                -w,
                -30,
                -w - 8,
                -28,
                -w,
                -146,
            ],
            ink,
            5,
            grad(
                0,
                -174,
                0,
                -34,
                *(
                    ["20b979", "047852", "024036"]
                    if auto
                    else ["5cc2fa", "197aca", "172e68"]
                ),
            ),
        )
        R(-59, -99, 118, 54, ink)
        R(-42, -86, 84, 27, yellow if auto else cream)
        title(0, -72, "जीजे ०५", 17, ink)
        for a in [-1, 1]:
            O(a * (w - 37), -115, 23, 21, "fff1b7", ink, 5)
            glow(a * (w - 37), -115, 72, "ffdf8199")
        if auto:
            R(-39, -323, 78, 31, yellow, ink, 4)
            title(0, -308, "ऑटो", 19, ink)
            O(0, -27, 20, 29, ink)
    pop()


def mapview(t, u, clean=False):
    rng = random.Random(8)
    R(-900, -900, 2300, 2600, "93a240", None)
    for i in range(-4, 6):
        for n in range(-5, 9):
            x = i * 155
            y = n * 123
            R(
                x,
                y,
                151,
                120,
                rng.choice(["8a9839", "d7ad36", "969e43", "597f39"]),
                "7c642d",
                2,
            )
            for m in range(12):
                L([x + 12 * m, y + 4, x + 12 * m, y + 114], "41392e30", 2)
    for j in [-1, 0, 1]:
        p = [225, -520, 225, 327, 225, 412, 225 + j * 245, 604, 225 + j * 255, 1490]
        for col, w in [("c99261", 107), ("44333f", 85), ("75635e", 80)]:
            L(p, col, w)
    for j in range(13):
        for s in [-1, 1]:
            x = 225 + s * (68 + 9 * sin(j)) if j < 6 else 225 + s * 124
            y = j * 79 - 117
            O(x - 8, y + 6, 24, 22, "41332870", None)
            for ii in range(7):
                O(
                    x + 11 * sin(ii),
                    y + 10 * cos(ii),
                    12,
                    12,
                    ["4e6528", "74902a", "849838"][ii % 3],
                    "485828",
                    0.6,
                )
    if clean:
        return
    for j in range(3):
        y = 744 - 604 * u + 114 * (j - 1)
        f = max(0, min(1, (y - 412) / 192))
        x = 225 + (j - 1) * 245 * f
        angle = -atan((j - 1) * 1.27) * ease((y - 398) / 45) * ease((630 - y) / 45)
        push(x, y, angle)
        if j == 0:
            L([0, -29, 0, 29], ink, 12)
            O(0, 5, 13, 19, red)
            L([-18, -14, 18, -14], ink, 4)
            O(0, -7, 12, 12, red, ink, 2)
            L([-10, -12, 10, -12], cream, 3)
        else:
            R(-21, -37, 42, 74, green if j == 1 else blue, ink, 2)
            R(-18, -29, 36, 16, "28405b")
            R(-20, -12, 40, 44, yellow if j == 1 else "408cdc")
            for a in [-1, 1]:
                O(a * 13, -34, 5, 2, cream, None)
        pop()


def sky(k, t, d):
    colors = {
        1: ["508dba", "ffd088"],
        2: ["177fc2", "cffaf3"],
        3: ["6c91a7", "ffd790"],
        4: ["428ac5", "ffdf9b"],
        5: ["2374b5", "fff0a2"],
        6: ["38adbb", "ffe293"],
        8: ["627ac7", "fff0b1"],
        10: ["5a73ae", "ffa769"],
        12: ["af486a", "ffb337"],
        13: ["492c71", "fb6557"],
        14: ["554091", "ff9571"],
        15: ["363267", "ed7092"],
        16: ["231e57", "bd5792"],
        17: ["101339", "673879"],
    }
    a, b = colors.get(k, ["4b67a2", "ffbd9a"])
    R(-1200, -1200, 2700, 3000, grad(0, -60, 0, 430, a, b), None)
    rng = random.Random(k + 7)
    for n in range(16):
        x = (n * 179 - d * 0.073) % 1190 - 380
        y = rng.randint(-70, 305)
        O(x, y, rng.randint(36, 149), rng.randint(3, 11), "fff3cf33", None)
    x = 333 - 85 * (k % 3) - d * 0.05
    y = 195 + (k % 4) * 36
    if k < 16:
        O(x, y, 43, 43, "fff5c0", None)
        glow(x, y, 184, "ffda828c")
    if k >= 14:
        for n in range(103):
            O(
                rng.uniform(-140, 670),
                rng.uniform(-180, 369),
                0.8 + 0.6 * sin(t * 3 + n),
                1.1,
                "fdf9c6bd",
                None,
            )
    if k < 15:
        for i in range(5):
            x = 33 * i + t * 17 % 680 - 125
            y = 92 + sin(i) * 28 + 24 * sin(t * 0.5)
            L(
                [x - 8, y + 6 * sin(t * 10 + i), x, y, x + 9, y + 6 * sin(t * 10 + i)],
                ink,
                1.4,
            )


def ridge(d, h, shade, amp=1):
    P(
        [-1200, 650]
        + sum(
            (
                [
                    i * 16,
                    h
                    + amp
                    * (
                        43 * sin(0.21 * i + d * 0.002)
                        + 19 * cos(0.54 * i + d * 0.005)
                        + 11 * sin(i * 1.77)
                    ),
                ]
                for i in range(-75, 85)
            ),
            [],
        )
        + [1400, 650],
        shade,
        None,
    )


def water(d, t, y):
    R(-1000, y, 2300, 900, grad(0, y, 0, y + 230, "407589", "60b8bc", "214d73"), None)
    for n in range(130):
        x = (n * 43 - d * 0.18 + sin(n + t) * 6) % 1270 - 390
        yy = y + (n * 31) % 315
        L(
            [x, yy, x + 4 + n % 23, yy],
            "ffeeb388" if abs(x - 264) < 61 else "b8fbfa7e",
            1.4,
        )


def road(d, theme):
    R(-900, 548, 2300, 900, grad(0, 540, 0, 879, *theme), None)
    for y in [558, 742]:
        R(-900, y, 2200, 5, "ffedb6", None)
    for j in range(13):
        R(j * 130 - d % 130 - 466, 676, 76, 7, "ffeabe", None)
    for j in range(98):
        x = (j * 177 - d) % 1031 - 268
        y = 565 + j * 71 % 175
        L([x, y, x + 10, y], "240f2944", 1.3)
    R(-900, 775, 2200, 310, "472444" if theme[0] == "414454" else "936142", None)
    if theme[0] in ("414454", "33334a"):
        return
    for j in range(36):
        x = j * 46 - 450 - d * 1.23 % 46
        P([x, 855, x - 4, 804, x + 8, 822, x + 15, 787, x + 21, 849], "5d671e", None)


def dome(x, y, s, col, t):
    push(x, y, 0, s)
    R(-51, -99, 102, 99, col)
    P([-46, -99, -32, -150, 0, -211, 31, -151, 46, -99], col)
    for a in range(5):
        R(-47 + a * 6, -108 - a * 15, 94 - 12 * a, 5, gold)
    R(-56, -106, 112, 11, cream)
    B([-17, 0, -25, -113, 25, -113, 17, 0], ink, 2, "472438")
    L([0, -198, 0, -249], ink, 3)
    P([0, -249, 43, -240 + 8 * sin(t * 8), 0, -224], "fe5d1f")
    pop()


def fairwheel(x, y, s, t):
    push(x, y, 0, s)
    L([-99, 270, 0, 0, 93, 270], "381c40", 15)
    L([-99, 270, 0, 0, 93, 270], "d55a53", 8)
    for r in [156, 174, 69]:
        O(0, 0, r, r, None, "2e1b41", 6)
        O(0, 0, r, r, None, "ffb039", 2)
    for n in range(16):
        a = n * pi / 8 + t * 0.36
        xx = 174 * cos(a)
        yy = 174 * sin(a)
        L([0, 0, xx, yy], "491e43", 3)
        L([xx - 10, yy + 16, xx, yy, xx + 10, yy + 16], ink, 2)
        R(xx - 18, yy + 15, 36, 19, [red, blue, yellow, green][n % 4])
        for r in (69, 121, 157, 174):
            O(r * cos(a), r * sin(a), 3.2, 3.2, cream, None)
    O(0, 0, 26, 26, red, cream, 3)
    O(0, 0, 12, 12, gold)
    pop()


def scenery(k, u, t, d):
    sky(k, t, d)
    if k == 1:
        ridge(0, 361, "917460")
        R(-990, 436, 2200, 790, "d79552", None)
        for n in range(9):
            y = 414 + n * 50
            R(-700, y, 1800, 48, "d7975f" if n % 2 else "e9ad6e", "9c6056", 1)
            for m in range(10):
                L(
                    [
                        m * 125 - 300 + 57 * (n % 2),
                        y,
                        m * 125 - 310 + 57 * (n % 2),
                        y + 48,
                    ],
                    "954740",
                    0.8,
                )
        for x in [-93, 349]:
            R(x, 283, 176, 220, "cd6e42")
            R(x - 10, 267, 196, 18, "9e3c36")
            for i in range(4):
                R(x + 8 + i * 44, 314, 29, 59, "3d5060")
                R(x + 11 + i * 44, 316, 5, 51, cream, None)
        for x in [-10, 472]:
            tree(x, 490, 1.82)
        O(223, 555, 250, 21, "56304240", None)
    if k == 2:
        ridge(d, 358, "707e89")
        ridge(d, 399, "3e7050", 0.61)
        water(d, t, 414)
        for n in range(3):
            x = n * 311 + 60 - d * 0.36
            push(x, 472 + 6 * sin(t * 3 + n), 0.06 * sin(t * 4 + n))
            P([-63, -4, 64, -4, 41, 11, -43, 11], "8e3924")
            L([0, -3, 0, -147], ink, 4)
            P([4, -142, 51, -14, 4, -14], cream)
            P([-5, -117, -52, -13, -5, -13], ["e05432", "edaa39", "e15a41"][n])
            pop()
        for i in range(11):
            R(i * 99 - 248 - d * 0.63 % 99, 491, 12, 62, "b69a6b")
        R(-810, 499, 1920, 9, "ffe5af")
    if k == 3:
        ridge(d, 342, "797567")
        R(-900, 439, 2200, 143, "88744c", None)
        for j in range(6):
            x = j * 323 + (d * 0.65) % 323 - 681
            R(x, 287, 313, 197, "83393c", ink, 3)
            R(x - 3, 279, 319, 18, "e5d0a5")
            R(x, 315, 312, 80, "1d445c")
            for i in range(6):
                R(x + 8 + 51 * i, 324, 38, 56, "81b6c0")
                L([x + 8 + 51 * i, 351, x + 46 + 51 * i, 351], ink, 3)
            R(x, 405, 312, 11, "ffe5b5")
            for a in [36, 258]:
                O(x + a, 485, 22, 22, "281f2b")
        R(-1200, 505, 2500, 9, "4b3942")
        for j in range(5):
            L([j * 290 - d * 0.56 - 200, 198, j * 290 - d * 0.56 - 200, 526], ink, 7)
        L([-800, 227, 1400, 227], ink, 2)
    if k == 5:
        ridge(d, 398, "6f984a")
        R(
            -900,
            392,
            2300,
            173,
            grad(0, 392, 0, 545, "b29e17", "eabc1f", "766e16"),
            None,
        )
        for x in (117 - d * 0.22, 452 - d * 0.22):
            P([x - 14, 438, x - 4, 227, x + 6, 227, x + 14, 438], "eee8d4")
            push(x, 227, t * 1.9)
            for a in range(3):
                c.rotate(tau / 3)
                P([0, -4, 33, -11, 118, 0, 29, 4], cream)
            O(0, 0, 11, 11, red)
            pop()
        for i in range(440):
            x = (i * 163 - d * 0.68) % 913 - 240
            y = 413 + i * 31 % 139
            L([x, y, x + 2, y - 21], "638022", 1.2)
            O(x + 2, y - 21, 4, 3, "ffe445", None)
    if k == 6:
        for j in range(5):
            x = 335 * j - 399 - d * 0.71
            R(x, 42, 337, 510, ["cc8050", "cb4b41", "ae5483", "269e9c", "c15730"][j])
            R(x + 15, 206, 305, 324, "532239")
            R(x + 10, 135, 316, 86, "872739", gold, 4)
            title(
                x + 165,
                179,
                ["मिठाई", "रंग बिरंगी चूड़ियाँ", "पतंग घर", "खिलौने", "चाय"][j],
                29,
                cream,
            )
            for n in range(11):
                xx = x + 15 + n * 28
                R(xx, 272, 26, 226, [red, "268d92", yellow, "912571", "ee7736"][n % 5])
                for a in range(6):
                    O(xx + 12, 294 + a * 31, 12, 10, None, cream, 2.5)
                P(
                    [xx, 228, xx + 28, 228, xx + 27, 276, xx - 2, 276],
                    red if n % 2 else cream,
                )
            R(x + 4, 487, 327, 57, "8c463b")
        flags(6, t)
    if k == 8:
        ridge(d, 214, "797897", 1.6)
        ridge(d, 361, "3b6d60", 1.75)
        for j in range(8):
            y = 411 + j * 21
            B(
                [
                    -900,
                    y,
                    16,
                    y - 119 + 22 * sin(j + d * 0.005),
                    271,
                    y + 98,
                    1200,
                    y - 104,
                ],
                ["a4bc39", "37654b", "d2c748", "969f33"][j % 4],
                32,
            )
        for x in [44 - d * 0.45, 552 - d * 0.45]:
            tree(x, 546, 1.2)
        for i in range(11):
            R(i * 95 - 225 - d * 0.73 % 95, 475, 16, 80, cream)
            R(i * 95 - 225 - d * 0.73 % 95, 498, 16, 22, ink)
        L([-650, 529, 990, 529], "423639", 5)
    if k == 9:
        R(
            -1200,
            -600,
            2800,
            1550,
            grad(0, 118, 0, 600, "111328", "444060", "192644"),
            None,
        )
        for i in range(8):
            x = i * 213 - d * 0.85 % 213 - 450
            R(x, -36, 28, 604, "3a3352")
            R(x + 49, 290, 106, 16, cream)
            glow(x + 99, 293, 108, "ffc45ac9")
            for n in [0, 40, 80]:
                L([x + 46 + n, 401, x + 75 + n, 433, x + 46 + n, 465], yellow, 10)
        R(-980, 518, 2400, 13, "febc47")
    if k == 12:
        water(d, t, 435)
        ridge(d, 421, "88433d", 0.42)
        water(d, t, 448)
        for i in range(3):
            dome(
                61 + 152 * i - d * 0.09,
                453,
                [0.79, 1.38, 0.9][i],
                ["e07d3c", "ffc271", "cb613b"][i],
                t,
            )
    if k == 13:
        ridge(d, 404, "662e4f")
        water(d, t, 420)
        for i in range(4):
            x = i * 492 - d * 0.53 - 345
            R(x, 154, 24, 423, "702c50")
            B([x, 168, x + 91, 487, x + 418, 495, x + 492, 168], ink, 6)
            for a in range(12):
                f = a / 12
                L([x + 492 * f, 170 + 950 * f * (1 - f), x + 492 * f, 552], "5b2854", 2)
        R(-910, 502, 2200, 13, "693247")
    if k in [2, 3, 5, 6, 8, 9, 12, 13]:
        road(
            d,
            (
                ("33334a", "585469", "38344a")
                if k == 9
                else (
                    ("705049", "957868", "58414b")
                    if k in (5, 6, 12)
                    else ("414454", "675960", "42354a")
                )
            ),
        )


def frontland(j, u, t):
    if j == 1:
        street(u, t)
        flags(12 - 126 * u, t)
        return
    sky(4 if j == 0 else 10, t, u * 310)
    v = 265 + 145 * ease(u)
    shift = 48 * cos(u * pi)
    ridge(u * 230, v + 21, "525d7c", 1.65 if j else 0.66)
    if j == 0:
        water(u * 75, t, v + 12)
    else:
        ridge(180 * u, v + 92, "2f5c50")
        R(-890, v + 75, 2200, 1200, "527544", None)

    def pt(x, h, z):
        return [225 + (x - shift) * 350 / z, v + (141 - h) * 350 / z]

    P(
        [225, v, *pt(153, 0, 33), *pt(-153, 0, 33)],
        grad(0, v, 0, 900, "9d887b", "504656"),
        None,
    )
    for side in [-1, 1]:
        L([225, v, *pt(144 * side, 0, 33)], cream, 3)
    for z in sorted(
        [58 + ((158 * n + u * 772) % 2844) for n in range(18)], reverse=True
    ):
        f = 350 / z
        P(
            pt(-3, 0, z) + pt(3, 0, z) + pt(3, 0, z + 48) + pt(-3, 0, z + 48),
            cream,
            None,
        )
        for side in (-1, 1):
            x, y = pt(166 * side, 0, z)
            push(x, y, 0, f)
            if not j:
                R(-14, -79, 28, 80, "ce9b68")
                R(-19, -85, 38, 8, cream)
                O(0, -97, 10, 13, "ffd478")
                glow(0, -95, 34, "ffdc7caa")
            else:
                R(-9, -221, 18, 226, "543141")
                for n in range(4):
                    P(
                        [
                            -74 + n * 10,
                            -57 - n * 57,
                            0,
                            -202 - n * 57,
                            74 - n * 10,
                            -57 - n * 57,
                        ],
                        ["124439", "1e6043", "33734b", "517f47"][n],
                        "15312c",
                        1.4,
                    )
            pop()
            if not j:
                P(
                    pt(155 * side, 55, z)
                    + pt(155 * side, 55, z + 158)
                    + pt(155 * side, 43, z + 158)
                    + pt(155 * side, 43, z),
                    "923d37",
                )
        for side in [-1, 1]:
            L(
                pt(71 * side, 0, z) + pt(71 * side, 0, z + 11),
                "ffe5964d",
                max(0.6, 2.2 * f),
            )
        if j == 0 and int(round((z - 58 - 772 * u) / 158)) % 5 == 0:
            x, y = pt(0, 0, z)
            push(x, y, 0, f)
            B([-168, 0, -178, -484, 178, -484, 168, 0], ink, 32)
            B([-168, 0, -178, -484, 178, -484, 168, 0], "bc5939", 26)
            B([-168, 0, -178, -484, 178, -484, 168, 0], "fabb64", 5)
            pop()


def carnival(k, u, t, clean=False):
    sky(k, t, 0)
    for n in range(10):
        x = 68 * n - 95 + 17 * sin(n + t)
        y = 119 + 79 * cos(2 * n + t * 0.47)
        kite(x, y, 0.18 + 0.033 * (n % 5), 0.42 * sin(t + n), [blue, red, green][n % 3])
    if k == 14:
        for x in [-76, 387]:
            R(x, 271, 145, 258, "b84635")
            P([x - 8, 271, x + 73, 112, x + 153, 271], red)
            P([x + 28, 271, x + 73, 112, x + 113, 271], cream)
            L([x + 73, 115, x + 73, 72], ink, 3)
            P([x + 73, 72, x + 128, 82 + 6 * sin(t * 8), x + 73, 96], yellow)
            B([x + 29, 529, x + 22, 290, x + 122, 290, x + 116, 529], ink, 3, "4a2041")
        flags(16, t)
        for x in [62, 388]:
            R(x, 251, 12, 311, "75392b")
        R(47, 243, 370, 80, "9c2533", ink, 4)
        R(53, 248, 358, 69, None, gold, 2)
        title(232, 280, "रामपुर  पतंग मेला", 32, cream)
    if k == 15:
        fairwheel(269 - 64 * u, 280, 1.05, t)
        for x in [-32, 355]:
            R(x, 411, 111, 143, "7c3546")
            for j in range(6):
                R(x + 19 * j, 396, 19, 51, red if j % 2 else cream)
    if k == 16:
        ridge(0, 463, "562452", 0.56)
        for x in [36, 385]:
            for n in range(6):
                y = 359 + n * 16
                L([x, 543, x + 46 * cos(n), y], cream, 1)
                O(x + 46 * cos(n), y, 18, 24, [red, blue, yellow][n % 3])
        O(333, 41, 25, 25, "ffefce", None)
        glow(333, 41, 80, "ffeac484")
    if k == 17:
        for x, a in [(35, 0.0), (346, 0.38), (211, 0.65)]:
            p = (u * 1.18 + a) % 1
            y = 126 + 35 * sin(a * 9)
            for j in range(29):
                angle = j * tau / 29
                dist = 130 * (1 - (1 - p) ** 3) * (1 - 0.25 * (j % 2))
                X = x + dist * cos(angle)
                Y = y + dist * sin(angle) + 39 * p * p
                L(
                    [
                        X - 15 * (1 - p) * cos(angle),
                        Y - 15 * (1 - p) * sin(angle),
                        X,
                        Y,
                    ],
                    ["ffea7e", "fc7878", "61ffdf"][j % 3]
                    + format(round(255 * (1 - p)), "02x"),
                    2.4,
                )
        for j in range(13):
            x = j * 60 - 120
            y = 376 + 47 * sin(j * 3.2)
            R(x, y, 60, 200, "262046")
            for m in range(4):
                R(x + 8 + m % 2 * 27, y + 14 + (m // 2) * 32, 15, 18, "ffdb79")
        for y in [158, 202]:
            B([-111, y, 72, y + 89, 324, y + 83, 600, y], ink, 2)
            for i in range(24):
                x = -32 + i * 25
                h = y + 65 - 0.00055 * (x - 234) ** 2
                O(x, h, 5, 7, cream)
                glow(x, h, 24, "ffce6190")
    R(
        -840,
        525,
        2080,
        810,
        grad(
            0, 526, 0, 870, *(["61425c", "291833"] if k == 17 else ["ffc069", "ac543f"])
        ),
        None,
    )
    if clean:
        return
    if k == 14:
        for j in range(3):
            x = 388 - 163 * j
            d = (1 - ease(u * 1.22 + 0.12)) * 587
            van(j, x - d, 535, 0.44, t, -d / 0.44, False)
    else:
        for j in range(3):
            x = 92 + 132 * j
            guy(
                j, x, 489 + 4 * sin(8 * t + j), 0.86, t + j, 0.04 * cos(t * 6 + j), True
            )
        x = 219 + 79 * sin(t * 1.8)
        y = (
            360 - 244 * ease(u)
            if k == 16
            else 360 + 9 * cos(t * 3) if k == 15 else 116 + 15 * sin(t * 3)
        )
        B([267, 598, 335, 424, x - 33, y + 146, x, y + 41], cream, 1.7)
        kite(x, y, 1.1 + 0.12 * sin(t), 0.29 * sin(t * 4), red)
        for n in range(53):
            a = n * 1.2 + t * 2
            push((n * 113 + t * 34) % 590 - 70, (n * 97 + t * 89) % 925 - 51, a)
            R(-2, -5, 5, 10, [red, blue, gold, green][n % 4], None)
            pop()
    if k == 17:
        R(62, 255, 328, 69, "822144", gold, 2)
        title(225, 289, "तीन यार, एक पतंग", 30, cream)


def extra(n, x, y, t):
    push(x, y, 0, 0.244 + 0.023 * (n % 3))
    O(-18, 261, 77, 10, "26123055", None)
    for i in [-1, 1]:
        L([i * 14, 154, i * 19, 260], ink, 7)
    col = ["4f7f76", "fbb94e", "fff0cf", "8d4982", "aa3c50"][n % 5]
    P([-32, 48, 32, 48, 47, 181, -46, 181], col, ink, 4)
    for i in [-1, 1]:
        L([i * 29, 66, i * 57, 116, i * 62, 93 + 32 * sin(t * 5 + n)], ink, 5)
    O(0, 0, 56, 56, "b96636", ink, 4)
    B([-55, 3, -68, -81, 62, -81, 56, 1, 27, -14, -28, -26, -55, 3], ink, 4, "2a1920")
    if n % 2:
        R(-60, -40, 119, 23, "e4602d", ink, 4)
    for i in [-1, 1]:
        O(i * 16, 6, 4, 6, ink)
    B([-11, 26, 0, 33, 7, 29, 15, 22], ink, 3)
    pop()


def banner(x, y, text, w=316, size=26):
    R(x - w / 2, y - 31, w, 62, "153e3d", cream, 2)
    R(x - w / 2 + 4, y - 27, w - 8, 54, None, "e3b76f", 1)
    title(x, y, text, size, cream)


def lanes(t, u, show=False):
    rng = random.Random(57)
    R(-900, -900, 2100, 2700, "a7a848", None)
    for j in range(-3, 6):
        for i in range(-2, 5):
            x = i * 156
            y = j * 171
            R(
                x,
                y,
                153,
                168,
                rng.choice(["bda238", "788b36", "d8b637", "527837"]),
                "68582c",
                1,
            )
            for h in range(18):
                L([x + 4 + h * 8.3, y + 2, x + 4 + h * 8.3, y + 165], "33202060", 1.7)
    for j in range(44):
        x = (j * 37) % 560 - 62
        y = (j * 69) % 943 - 71
        if min(abs(x - 135), abs(x - 331)) < 67 or abs(y - 360) < 60:
            continue
        O(x - 9, y + 9, 21, 14, "34253760", None)
        for a in range(8):
            O(
                x + 10 * cos(a),
                y + 11 * sin(a),
                11,
                10,
                ["375425", "627c2b", "799436"][a % 3],
                "344822",
                0.65,
            )
    for x in [135, 331]:
        R(x - 55, -420, 110, 1600, "bc9354", None)
        R(x - 47, -420, 94, 1600, "373544")
        for s in [-42, 42]:
            L([x + s, -340, x + s, 1220], cream, 2)
        for i in range(-5, 23):
            R(x - 1, 45 * i, 2, 22, cream, None)
    for j in range(-21, 70):
        R(13 * j, 328, 6, 61, "674133")
    for y in [341, 374]:
        R(-400, y, 1600, 5, "c6c7bd")
    if show:
        for i in range(5):
            x = 810 * u + 290 - i * 262
            R(x - 258, 326, 252, 64, "204279")
            R(x - 254, 332, 244, 51, "b5bbc2")
            for n in range(5):
                R(x - 236 + n * 44, 341, 28, 27, "888e99")
    R(268, 183, 114, 382, "231c3288", None)
    R(280, 174, 103, 371, "727078")
    for x in (281, 375):
        for i in range(23):
            R(x, 174 + 16 * i, 8, 16, cream if i % 2 else red)
    for i in range(9):
        R(330, 185 + i * 40, 3, 18, cream, None)
    for i in range(10):
        R(85 + i * 10, 410, 10, 6, cream if i % 2 else red)
    for j in [0, 2, 1]:
        x = [112, 331, 155][j]
        y = (
            [465, 613 - 434 * u, 508]
            if show
            else [729 - 260 * ease(u), 864 - 197 * u, 765 - 251 * ease(u)]
        )[j]
        push(x, y, 0, 0.84)
        O(-10, 8, 23, 36, "120b2288", None)
        if j == 0:
            L([0, -29, 0, 29], ink, 12)
            O(0, 5, 13, 19, red)
            L([-18, -14, 18, -14], ink, 4)
            O(0, -7, 12, 12, red, ink, 2)
            L([-10, -12, 10, -12], cream, 3)
        else:
            R(-21, -37, 42, 74, green if j == 1 else blue, ink, 2)
            R(-18, -29, 36, 16, "28405b")
            R(-20, -12, 40, 44, yellow if j == 1 else "408cdc")
            for a in [-1, 1]:
                O(a * 13, -34, 5, 2, cream, None)
        pop()
    if show:
        banner(225, 121, "पतंग मेला", 205, 24)
        for x, y, m in [(130, 590, "फाटक बंद"), (330, 668, "ऊपर से पुल")]:
            if u < 0.26 and x > 200:
                continue
            R(x - 76, y - 26, 152, 52, "fff0c9", ink, 2)
            title(x, y, m, 23, "7c2422")
        if u > 0.27:
            L([330, 631, 330, 568, 319, 580, 330, 568, 341, 580], cream, 5)
    else:
        banner(170, 209, "रेलवे फाटक", 211, 24)


def express(t):
    for i in range(-2, 4):
        x = 560 * i + (t * 835) % 560 - 560
        push(x, 0)
        for n in [57, 112, 432, 487]:
            O(n, 461, 20, 21, "262031")
            O(n, 461, 10, 10, "88858a")
        R(0, 282, 548, 166, "185594", ink, 3)
        R(0, 302, 548, 91, "b6d7dd")
        R(0, 275, 548, 15, "939caa")
        R(0, 419, 548, 5, "fcb240", None)
        for n in range(9):
            a = 56 + n * 49
            R(a, 318, 37, 51, "163353", ink, 2)
            for y in range(329, 365, 9):
                L([a, y, a + 37, y], "7c97a4", 1)
        for a in [6, 502]:
            R(a, 301, 38, 137, "21618d")
            R(a + 5, 310, 28, 56, "0a1935")
        R(168, 280, 186, 25, "f7bd41")
        title(261, 292, "रामपुर  एक्सप्रेस", 15, ink)
        pop()


def rail(t, u, k):
    sky(5, t, 0)
    ridge(0, 291, "688061", 0.61)
    R(-800, 339, 1800, 960, grad(0, 342, 0, 783, "e6ba5d", "ffdb80", "ad743a"), None)
    for n in range(14):
        x = n * 88 - 346
        tree(x, 402 + n % 4 * 11, 0.57 + 0.21 * (n % 3))
    for j in range(2):
        B(
            [-350, 136 + 26 * j, 86, 244 + 26 * j, 213, 214 + 26 * j, 736, 90 + 26 * j],
            ink,
            1.5,
        )
    for x in [-42, 411]:
        R(x, 111, 9, 345, "57515b")
        R(x - 30, 130, 75, 6, "56414a")
    for n in range(590):
        x = n * 119 % 832 - 172
        y = 438 + n * 113 % 442
        L([x, y, x + 3 + n % 6, y - 2], "78433477", 0.8 + n % 3 * 0.47)
    P(
        [-530, 1180, 161, 422, 274, 422, 983, 1180],
        grad(0, 454, 0, 900, "454453", "292433"),
    )
    for j in range(2):
        L([167 + j * 102, 431, -471 + j * 1400, 1150], cream, 3)
    for i in range(46):
        P(
            [
                i * 22 - 264,
                454,
                i * 22 - 255,
                454,
                i * 23 - 272,
                489,
                i * 23 - 283,
                489,
            ],
            "714738",
        )
    for y in [461, 479]:
        R(-600, y, 1800, 5, "afb2af")
    if k in [14, 15]:
        express(t)
    R(-900, 529, 2100, 750, grad(0, 525, 0, 812, "534953", "2d2836"), None)
    R(-900, 535, 2100, 4, cream, None)
    for n in range(16):
        R(-670 + 124 * n, 714, 75, 6, cream, None)
    for n in range(390):
        x = n * 139 % 934 - 222
        y = 542 + n * 89 % 270
        L([x, y, x + n % 6, y + 1], "09092177", 0.85 + n % 2)

    a = 1.34 * (1 - ease(u)) if k == 11 else 1.34 * ease(u * 1.5) if k == 20 else 0
    R(318, 353, 22, 166, "e2ac1c")
    R(314, 334, 30, 83, "262237")
    for j in range(2):
        lit = int(t * 4) % 2 == j and not (k == 20 and u > 0.6)
        O(329, 354 + 39 * j, 11, 12, "ff4a18" if lit else "52182b")
        if lit:
            glow(329, 354 + 39 * j, 43, "ff4200d0")
    push(328, 448, a)
    for i in range(12):
        R(-22 * (i + 1), -6, 22, 12, "d52432" if i % 2 else cream, ink, 0.7)
    O(0, 0, 11, 11, yellow)
    pop()
    if k == 11:
        return
    if k == 13:
        van(0, 266, 674, 1.21, t, 0, False, u < 0.59)
    elif k == 15:
        van(2, 171, 620, 1.42, t, 0, False, True)
    else:
        d = (
            -285 * (1 - u) ** 3
            if k == 12
            else 430 * ease((u - 0.43) * 1.36) if k == 20 else 0
        )
        van(2, 116 + d, 598, 0.65, t, d / 0.65, False, True)
        van(0, 290 + d, 689, 0.84, t, d / 0.84, False, k != 20)


def flyover(t, u, k):
    d = u * 560
    sky(12, t, d)
    ridge(d, 343, "735562", 0.53)
    R(-1000, 400, 2300, 1100, grad(0, 420, 0, 821, "cc8946", "774637"), None)
    for i in range(14):
        x = i * 91 - 302 - d * 0.19
        y = 407 + 33 * sin(i * 54)
        R(x, y, 93, 216, ["c28252", "a64d45", "eab07d"][i % 3])
        for j in range(3):
            R(x + 11 + 25 * j, y + 21, 16, 38, "43263a")
        R(x - 4, y - 7, 101, 10, "7d4844")
    for j in range(12):
        tree(j * 115 - 350 - d * 0.34, 665, 0.78 + j % 4 * 0.19)
    push(0, 254, 0, 0.96)
    express(t)
    pop()
    push(212, 511, -0.29 if k == 16 else 0.014)
    for i in range(-2, 5):
        x = i * 311 - d % 311
        R(x, 14, 47, 611, "876655")
        P([x - 32, 19, x + 84, 19, x + 46, 87, x, 87], "ae8363")
    R(-970, -44, 2000, 72, "414051")
    for j in range(35):
        x = j * 52 - 822 - d % 52
        R(x, -71, 6, 40, "523e41")
        R(x, -43, 52, 8, cream if j % 2 else ink)
    R(-911, -80, 2000, 10, "822833")
    van(1, -111 + 232 * u, -11, 0.91, t, (d + 232 * u) / 0.91)
    for j in range(48):
        R(j * 41 - 870 - d % 41, 0, 41, 20, "ffcf41" if j % 2 else "282631")
    pop()


def scene_fn(k, u, t):
    global active
    active = k
    if k in (0, 21, 22):
        carnival(14, u, t, True)
        for j in range(12):
            x = j * 52 - 71 + 11 * sin(t + j)
            if abs(x - 227) > 106:
                extra(j, x, 487 + 8 * sin(t + j), t)
        if k == 0:
            d = -208 * (1 - ease(u * 2.05))
            van(1, 222 + d, 619, 0.95, t, d / 0.95)
            R(50, 637, 350, 56, "ffebb8", ink, 2)
            title(225, 663, "ऑटो पहले कैसे पहुँचा?", 29, "621635")
        if k == 21:
            x = -138 + 367 * ease(u * 1.17)
            van(1, x, 625, 0.93, t, x / 0.93)
        if k == 22:
            van(1, 334, 541, 0.43, t, 0, True)
            for j in (0, 2):
                x = (347 if j == 0 else 148) - 410 * (1 - u) ** 2
                van(j, x, 616 if j == 0 else 685, 0.64, t, x / 0.64, False, True)
    elif k == 1:
        scenery(1, u, t, 0)
        flags(19, t)
        for j in range(3):
            guy(
                j,
                95 + j * 131,
                377 + 3 * sin(t * 5 + j),
                0.81,
                t + j,
                0.05 * sin(5 * t + j),
                True,
            )
        banner(225, 211, "पाँच मिनट पहले…", 282)
    elif k == 2:
        scenery(5, u, t, 238 * u)
        for j in range(3):
            x = [357, 78, 188][j] + (u - 0.5) * 92
            van(j, x, [621, 531, 693][j], [0.71, 0.51, 0.64][j], t, 330 * u)
    elif k == 3:
        rooftops(u, t)
        for j in [0, 2, 1]:
            push(
                226 + 74 * (1 - u) - 37 * u + [24, -9, -37][j],
                511 + 94 * j - 140 * u,
                0,
                0.78 - 0.28 * u,
            )
            O(-6, 6, 24, 37, "25182777", None)
            if j == 0:
                L([0, -29, 0, 29], ink, 12)
                O(0, 5, 13, 19, red)
                L([-18, -14, 18, -14], ink, 4)
                O(0, -7, 12, 12, red, ink, 2)
                L([-10, -12, 10, -12], cream, 3)
            else:
                R(-21, -37, 42, 74, green if j == 1 else blue, ink, 2)
                R(-18, -29, 36, 16, "28405b")
                R(-20, -12, 40, 44, yellow if j == 1 else "408cdc")
                for a in [-1, 1]:
                    R(a * 13 - 4, 30, 8, 5, red, None)
            pop()
        kite(35 + 320 * u, 438 - 301 * u, 0.85, 0.41 * sin(6 * t), red)
    elif k in (5, 7, 9, 19):
        facevan({5: 0, 7: 2, 9: 1, 19: 1}[k], u, t)
    elif k in (4, 6, 8):
        j = {4: 0, 6: 2, 8: 1}[k]
        d = 497 * u
        scenery({4: 2, 6: 8, 8: 6}[k], u, t, d)
        x = 108 + 216 * u
        if k == 8:
            for n in range(4):
                extra(n, n * 215 + 80 - d * 0.71, 462 + 4 * sin(t * 6 + n), t)
        van(j, x, 634, 0.95, t, (d + 216 * u) / 0.95)
        for a in range(9):
            f = (u * 2 + a / 9) % 1
            O(
                x - 112 - f * 103,
                631 - 22 * f,
                6 + 19 * f,
                3 + 8 * f,
                "ffcd75" + format(int(82 * (1 - f)), "02x"),
                None,
            )
        for n in range(4):
            xx = 510 * n - 1080 * u
            for m in range(13):
                O(
                    xx + m * 11,
                    775 + 25 * sin(m),
                    26,
                    41,
                    ["384829", "75832e", "506136"][m % 3],
                    None,
                )
    elif k in (10, 18):
        lanes(t, u, k == 18)
    elif k in [11, 12, 13, 14, 15, 20]:
        rail(t, u, k)
    elif k in [16, 17]:
        flyover(t, u, k)
    elif k == 23:
        carnival(15, u, t)
    elif k == 24:
        carnival(16, u, t)
        if u > 0.46:
            push(225, 79 - 180 * (1 - ease((u - 0.46) * 5)))
            banner(0, 0, "तीन यार, एक पतंग", 307, 27)
            pop()


def draw(i, w=720):
    global c
    h = w * 16 // 9
    index = int(np.searchsorted(ends, i, "right"))
    row = shots[index]
    k, scene, mood = row["cue"], row["scene"], row["mood"]
    t = i / 30
    u = 1 - (ends[index] - 1 - i) / (round(row["seconds"] * 30) - 1)
    p = 0.48 * u + 0.52 * ease(u)
    cam, cy, zoom, bank, yaw, dx, dy = camera.pose(row, u)
    drift = sin(radians(yaw))
    surface = ca.ImageSurface(ca.FORMAT_RGB24, w, h)
    c = ca.Context(surface)
    c.set_line_join(1)
    c.set_line_cap(1)
    push(w / 2, h / 2, radians(bank), w / 450 * zoom)
    c.translate(-cam, -cy)
    scene_fn(k, u, t)
    pop()
    im = cv2.cvtColor(
        np.ndarray((h, w, 4), dtype=np.uint8, buffer=surface.get_data()),
        cv2.COLOR_BGRA2BGR,
    )
    if dx or dy:
        blur = max(1, int(hypot(dx, dy) * w * 0.095))
        im = cv2.blur(im, (3, blur) if abs(dy) > abs(dx) else (blur, 3))
    # Directional glints and an atmospheric wash on the street.
    if k in (0, 2, 4, 5, 6, 11, 18, 19):
        im = cv2.addWeighted(im, 0.966, im, 0, 5)
    return cv2.addWeighted(im, 1, cv2.cvtColor(grain(w), cv2.COLOR_GRAY2BGR), 1, -124)


def part(j):
    start = 0 if not j else ends[j - 1]
    name = f"cache/{j:02}.mp4"
    cmd = [
        "ffmpeg",
        "-loglevel",
        "error",
        "-y",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "bgr24",
        "-s",
        "720x1280",
        "-r",
        "30",
        "-i",
        "-",
        "-pix_fmt",
        "yuv420p",
        "-c:v",
        "libx264",
        "-threads",
        "2",
        "-crf",
        "17",
        "-preset",
        "veryfast",
        name,
    ]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as f:
        for i in range(start, ends[j]):
            f.stdin.write(draw(i).tobytes())
    if f.returncode:
        raise RuntimeError(name)
    print(name, flush=True)


if __name__ == "__main__":
    if "preview" in sys.argv:
        a = [draw(int(e - 15 * s["seconds"]), 180) for e, s in zip(ends, shots)]
        while len(a) % 5:
            a.append(np.zeros_like(a[0]))
        cv2.imwrite(
            "Preview.jpg",
            np.vstack([np.hstack(a[i : i + 5]) for i in range(0, len(a), 5)]),
        )
    else:
        os.makedirs("cache", exist_ok=True)
        with Pool(5) as pool:
            pool.map(
                part, list(map(int, sys.argv[1:])) or range(len(shots)), chunksize=1
            )
        open("cache/list.txt", "w").writelines(
            f"file '{i:02}.mp4'\n" for i in range(len(shots))
        )
        subprocess.run(
            "ffmpeg -loglevel error -y -f concat -i cache/list.txt -c copy -movflags +faststart".split()
            + [os.getenv("CHOWK_OUTPUT", "silent.mp4")],
            check=True,
        )
