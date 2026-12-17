"""Three Knocks. Render from the repository root."""

import subprocess, sys
from pathlib import Path
from math import sin, cos, exp, pi
import numpy as np, cv2
import film as f
from film import (
    ca,
    R,
    O,
    P,
    B,
    L,
    glow,
    push,
    pop,
    cream,
    ink,
    grad,
    gold,
    ease,
    person,
    arm,
)
from voice.foley import knocks

# time, subject, world focus, zoom from / to, horizontal travel
shots = [
    (0, "photo", 224, 312, 2, 2.54, 14),
    (2.9, "son", 266, 410, 1.42, 1.7, 35),
    (5.76, "door", 437, 421, 2.7, 3.3, 6),
    (7.46, "room", 202, 403, 0.94, 1.08, 66),
    (9.25, "box", 246, 492, 1.48, 1.63, -45),
    (10.9, "past", 369, 405, 1.17, 1.47, 50),
    (13.72, "past", 448, 430, 2.5, 3, 16),
    (15.96, "past", 335, 366, 1.8, 2.14, -36),
    (18.05, "door", 494, 407, 1.6, 1.19, 65),
    (19.65, "empty", 502, 404, 1.3, 1.65, 22),
    (21.6, "son", 303, 395, 1.6, 1.95, -32),
    (23, "lock", 437, 431, 3.1, 3.6, 15),
    (24.43, "lock", 434, 440, 2.45, 2.93, -20),
    (26.94, "son", 299, 391, 2.05, 2.48, -45),
    (29.46, "pan", 176, 410, 1.2, 1.4, -385),
    (30.5, "cupboard", -15, 409, 1.7, 2, 6),
    (31.2, "cupboard", -10, 439, 2.5, 3.31, -14),
    (33.51, "open", -20, 426, 1.47, 1.72, 22),
    (34.82, "crack", -22, 363, 1.8, 2.6, -18),
    (36.65, "run", 418, 439, 1.07, 0.94, 230),
    (38.29, "outside", 237, 407, 1.25, 0.99, -20),
    (39.53, "outside", 224, 405, 0.94, 1.13, 23),
    (40.66, "outside", 252, 565, 1.26, 1.68, 44),
    (42.65, "monitor", 232, 408, 1.02, 1.22, -26),
    (45.87, "tape", 339, 408, 1.18, 1.57, 40),
    (47.32, "tape", 443, 430, 3.4, 3.95, 12),
    (48.95, "tape", 356, 383, 1.65, 1.33, -55),
    (51.73, "pass", 204, 399, 1.04, 1.11, -355),
    (53.4, "pass", 54, 425, 1.45, 1.76, -54),
    (55.22, "outside", 276, 531, 2.14, 2.49, -18),
    (57.2, "past", 289, 416, 1.15, 1.44, 48),
    (59.35, "photo", 224, 322, 2.15, 1.8, -21),
]


def mother(t, reach=0):
    push(0, 2 * sin(3 * t))
    for foot in [-1, 1]:
        L([foot * 17, 215, foot * 17, 293], ink, 6)
        O(foot * 17 + 5, 293, 11, 5, ink)
    O(-37, -24, 28, 29, ink)
    P(
        [-37, 24, 33, 32, 64, 225, -56, 225],
        grad(-45, 0, 54, 0, "103749", "20866c", "68c995"),
        ink,
        3,
    )
    P([-41, 35, 35, 56, 47, 100, -42, 192, -55, 158, 17, 88, -35, 76], "147365")
    L([41, 95, -47, 181], gold, 4)
    for j in range(5):
        L([-32 + j * 15, 208, -22 + j * 15, 156 + j * 6], "14455a", 2)
        O(-38 + j * 20, 216, 3, 3, gold, None)
    O(0, 0, 54, 55, grad(-33, 42, 46, -36, "a14c34", "fcb169"), ink, 3)
    B(
        [
            -54,
            1,
            -76,
            -75,
            47,
            -91,
            54,
            -8,
            27,
            -15,
            28,
            -23,
            20,
            -37,
            6,
            -15,
            -30,
            -22,
            -54,
            1,
        ],
        ink,
        2,
        ink,
    )
    O(11, -12, 4, 4, "b72236", None)
    for x in [-6, 29]:
        O(x, 3, 3, 5, ink, None)
        B([x - 6, -6, x - 4, -11, x + 5, -11, x + 6, -7], ink, 2)
    B([3, 23, 6, 28, 17, 30, 23, 21], ink, 2)
    O(-46, 25, 5, 8, gold)
    L([-31, 50, -11, 71, 19, 55], gold, 3)
    x, y = 86 + reach, 79
    arm(29, 66, x, y, 1)
    O(x, y, 10, 12, "dc874e")
    for j in [-4, 0, 4]:
        L([x + 5, y + j, x + 10, y + j - 1], "773c34", 1)
    L([x, y - 3, x + 2, y + 2], "edfafa", 3)
    O(x, y - 4, 3, 3, "ffffff", "55778c", 1)
    glow(x, y - 4, 14, "e7ffffa0")
    pop()


def hero(x, y, t, mood, look=1, scale=1, run=False):
    push(x, y, 0.13 if run else 0.028 * sin(t * 4), scale)
    if run:
        for side in (-1, 1):
            a = side * sin(t * 19)
            L(
                [
                    side * 12,
                    157,
                    33 * a,
                    207 - abs(a) * 14,
                    65 * a - 20,
                    253 - 26 * max(0, -a),
                ],
                ink,
                7,
            )
            O(65 * a - 18, 253 - 26 * max(0, -a), 10, 5, ink)
    person(
        0,
        0,
        False,
        t,
        mood,
        look,
        0.09 * look * sin(3 * t),
        True,
        "front" if run else False,
    )
    for side in (-1, 1):
        a = side * sin(t * 19)
        arm(
            side * 33,
            78,
            (
                -a * 69
                if run
                else side * ((77 if mood == "shock" else 44) + 7 * sin(t * 4))
            ),
            110 if run else (45 if mood == "shock" else 148),
            side if mood == "shock" else -side,
        )
    pop()


def wood(x, y, w, h):
    R(x, y, w, h, grad(x, y, x + w, y, "48233a", "a45037", "653041"), ink, 3)
    for i in range(1, 9):
        a = x + i * w / 9
        B([a, y, a + 6, y + h * 0.4, a - 8, y + h * 0.6, a, y + h], "38193460", 1)
    for j in range(2):
        R(x + 9, y + 14 + j * h * 0.49, w - 18, h * 0.42, "341d3377", "efa560", 1)
        R(x + 14, y + 19 + j * h * 0.49, w - 28, h * 0.42 - 10, "9f523722", "341d33", 2)


def portrait(t):
    R(153, 219, 142, 200, "45243a", ink, 4)
    R(160, 226, 128, 186, "efc177", gold, 2)
    R(165, 231, 118, 174, "894544")
    push(224, 300, 0, 0.46)
    f.c.rectangle(-125, -148, 250, 373)
    f.c.clip()
    mother(0)
    pop()
    for i in range(29):
        a = i / 28
        O(
            158 + 132 * a,
            236 + 163 * sin(pi * a),
            5.8,
            6,
            "ff8b23" if i % 3 else "ffe580",
            "9b432f",
            0.9,
        )
    glow(220, 411, 105, "ffb54a55")


def room(t, k, u):
    past = k == "past"
    R(
        -850,
        -500,
        2300,
        1160,
        grad(
            0,
            16,
            0,
            663,
            *(
                ["b65e41", "ffc777", "b96a4f"]
                if past
                else ["101739", "32506a", "152742"]
            )
        ),
        None,
    )
    for i in range(-9, 11):
        R(i * 90, -80, 14, 740, "0c122730", None)
        L([i * 90, 54, i * 90, 660], "fff0c333", 2)
    R(-850, 660, 2300, 800, grad(0, 650, 0, 900, "65394a", "1a1933"), None)
    for i in range(-14, 17):
        L([225 + i * 59, 660, 225 + i * 175, 1120], ink, 1)
    for i in [682, 719, 785, 918]:
        L([-700, i, 1200, i], ink, 1)
    R(-700, 636, 2020, 24, "452039")
    R(-145, 132, 260, 520, "371b36", ink, 5)
    R(-129, 150, 228, 490, "7395a0")
    if t > 33.6:
        pts = [
            -19,
            150,
            10,
            236,
            -36,
            310,
            -12,
            351,
            -58,
            414,
            -29,
            440,
            -61,
            510,
            -47,
            557,
            -62,
            640,
        ]
        n = int(2 + 7 * ease((t - 33.8) / 2.4))
        L(pts[: 2 * n], "1a1026", 8)
        if n >= 5:
            L([-58, 414, 8, 399, 43, 429, 91, 409], ink, 4)
        if n >= 4:
            L([-36, 310, -85, 295, -127, 235], ink, 4)
    for side in [-1, 1]:
        a = ease((t - 33.7) / 0.91) if k in ["open", "crack", "run"] else 0
        push(-15 + side * 118, 145)
        f.c.transform(
            ca.Matrix(-side * ((1 - 1.42 * a or 0.001)), 0.24 * a, 0, 1, 0, 0)
        )
        wood(0, 0, 118, 500)
        O(104, 290, 7, 10, gold)
        pop()
    if not past:
        portrait(t)
    R(391, 108, 233, 558, "2f1932", ink, 4)
    R(405, 126, 205, 534, grad(0, 110, 0, 660, "131639", "4aa1ad", "213659"))
    glow(551, 246, 115, "abedff96")
    O(551, 246, 41, 41, "d7fcfd", None)
    for i in range(10):
        x = 405 + 22 * i
        R(x, 420 + sin(i * 2) * 42, 22, 152, "18304d", None)
        R(x + 6, 448 + sin(i * 2) * 42, 6, 12, "fbb458", None)
    R(405, 565, 204, 94, "254362", None)
    for i in range(60):
        x = 412 + (i * 71 - t * 66) % 190
        y = 136 + (i * 37 + t * 480) % 496
        L([x, y, x - 4, y + 15], "bdffff77", 1)
    a = ease((t - 18.33) / 1.05) * (1 - ease((t - 21.04) / 0.53)) + ease(
        (t - 36.76) / 0.8
    )
    if k in ["tape", "pass", "past"]:
        a = 0
    push(610, 124)
    f.c.transform(ca.Matrix(1 - 0.99 * a, 0.24 * a, 0, 1, 0, 0))
    wood(-205, 0, 205, 535)
    R(-198, 290, 58, 22, "6e5344", gold, 1)
    R(-209, 298, 63, 7, "dea455")
    O(-165, 306, 8, 10, "ffc765")
    if k == "lock" and t >= 24.43:
        b = ease((t - 24.43) / 0.55)
        L([-313, 416, -190 - 52 * (1 - b), 314 + 65 * (1 - b)], ink, 18)
        O(-180 - 52 * (1 - b), 312 + 65 * (1 - b), 19, 17, "d88145")
        for i in range(4):
            O(-191 + i * 8 - 52 * (1 - b), 309 + 65 * (1 - b), 4, 10, "feb05d")
    pop()
    R(124, 482, 195, 165, "4a2135")
    for j in [492, 560]:
        R(132, j, 179, 59, "834238")
        O(221, j + 27, 6, 6, gold)
    R(165, 432, 6, 47, gold)
    O(168, 479, 25, 5, "df8246")
    P([149, 407, 187, 407, 200, 451, 135, 451], "ffc35e")
    glow(168, 435, 175 + 5 * sin(10 * t), "ffab4599")
    if not past:
        R(143, 554, 151, 114, "bc7844")
        R(208, 555, 28, 114, "e6aa62")
        P([143, 554, 110, 527, 264, 527, 294, 554], "dda768")
        L([143, 554, 294, 554], ink, 3)
    pulse = sum(exp(-(((t - z) / 0.065) ** 2)) for z in knocks)
    if k in ["past", "tape", "pass"]:
        v = ease((t - 51.82) / 1.86) if k == "pass" else 0
        x = 350 - 262 * v
        push(x, 349)
        f.c.scale(1 if v < 0.5 else -1, 1)
        mother(t, 9 * pulse)
        pop()
        if k == "pass":
            R(184, 95, 74, 567, "23283a", "65829b", 3)
            for i in range(12):
                L([184, 110 + i * 45, 258, 110 + i * 45], "708196", 1)
        if past and t > 57:
            hero(233, 494, t, "happy", 1, 0.58)
    if k in ["son", "room", "pan", "run", "box"]:
        run = k == "run"
        hero(
            303 + 228 * u if run else 302,
            377 + (10 * sin(t * 19) if run else 0),
            t,
            "shock" if t < 7 or 27 < t else "doubt",
            -1 if 7 < t < 11 or 28 < t < 36 else 1,
            1,
            run,
        )
    if pulse > 0.01:
        for side in [-1, 1]:
            x, y = (-15, 433) if 29 < t < 32 else (441, 422)
            for j in range(2):
                a = side * (20 + j * 10 + 12 * (1 - pulse))
                B(
                    [
                        x + a,
                        y - 15,
                        x + 1.4 * a,
                        y - 8,
                        x + 1.4 * a,
                        y + 8,
                        x + a,
                        y + 15,
                    ],
                    cream,
                    2 * pulse,
                )
    if k in ["empty", "door", "room", "pan", "son"]:
        glow(507, 345, 252, "a1dfff33")
    if k == "crack":
        for j in range(20):
            b = (t * 1.7 + j * 0.193) % 1
            O(-32 + sin(j) * 62, 299 + b * b * 341, 3, 5, "54465a")


def street(t):
    a = ease((t - 39.53) / 0.71)
    dawn = ease((t - 41.64) / 1)
    R(
        -900,
        -600,
        2300,
        2000,
        (
            grad(0, 0, 0, 740, "171434", "53739e", "e69874")
            if not dawn
            else grad(0, 0, 0, 670, "6488b3", "f9c284")
        ),
        None,
    )
    O(337, 151, 57, 57, cream, None)
    for j in range(-5, 9):
        x = j * 105
        y = 322 + 70 * sin(2 * j)
        R(x, y, 102, 362, "263251")
        for m in range(3):
            R(x + 10 + m * 29, y + 26, 17, 30, "de8954")
    R(-800, 607, 2000, 720, grad(0, 608, 0, 864, "74525e", "29203e"), None)
    push(0, 348 * a)
    f.c.scale(1, 1 - 0.55 * a)
    R(46, 274, 372, 353, "b06852", ink, 4)
    R(173, 370, 115, 253, ink)
    for i in [77, 313]:
        R(i, 383, 77, 111, "462137")
        R(i + 7, 391, 63, 95, "fbb253")
        for n in range(4):
            R(i + 12 + n * 15, 388, 5, 104, "573343")
    P([12, 303, 107, 209, 354, 209, 446, 303], "783346", ink, 4)
    for i in range(26):
        L([103 + i * 10, 211, 17 + i * 17, 302], "cd6548", 4)
    R(14, 298, 432, 17, "4e253e")
    pop()
    if a:
        for j in range(48):
            x = 220 + sin(j * 13) * (149 + 131 * a)
            y = 580 + cos(j) * 54 - 155 * sin(a * pi) * abs(sin(j))
            push(x, y, j + a * 6)
            R(-20, -10, 51, 22, "8d5046" if j % 2 else "573549")
            pop()
            glow(x, y, 100, "ffd09030")
    move = ease((t - 38.29) / 1.23)
    hero(
        226 + 50 * move,
        461 + 48 * move + 8 * sin(t * 16) * (1 - move),
        t,
        "shock" if t < 43 else "sad",
        -1,
        0.56 + 0.49 * move,
        move < 1,
    )
    if t > 43:
        glow(380, 479, 211, "ffcd7555")
        O(269, 520 + min(32, (t - 55.22) * 28), 3, 6, "abe0f9", "42506c", 0.7)


def frame(t, w):
    h = w * 16 // 9
    j = max(i for i, s in enumerate(shots) if t >= s[0])
    start, k, x, y, a, b, dx = shots[j]
    end = shots[j + 1][0] if j + 1 < len(shots) else 61.5
    u = (t - start) / (end - start)
    q = 0.43 * u + 0.57 * ease(u)
    x += dx * (q - 0.5)
    y += 10 * sin(pi * q)
    shake = exp(-(((t - 39.8) / 0.46) ** 2)) * 14
    surface = ca.ImageSurface(ca.FORMAT_RGB24, w, h)
    f.c = ca.Context(surface)
    f.c.set_line_join(1)
    f.c.set_line_cap(1)
    f.c.scale(w / 450, w / 450)
    push(
        225 + shake * sin(88 * t),
        400 + shake * cos(72 * t),
        (0.046 if k in ["crack", "pan", "cupboard"] else 0.014) * sin(j + q * 2),
        a + (b - a) * q,
    )
    f.c.translate(-x, -y)
    if k == "outside":
        street(t)
    elif k == "monitor":
        R(-200, -300, 1000, 1600, "a5664b")
        for n in range(14):
            L([-40, n * 72, 560, n * 72], "7a3642", 2)
        R(59, 132, 333, 550, "14162b", ink, 4)
        f.c.save()
        f.c.rectangle(72, 158, 304, 480)
        f.c.clip()
        push(17, 154, 0, 0.74)
        room(t, "tape", u)
        pop()
        f.c.restore()
        O(225, 659, 12, 12, "53495e")
        for side in [-1, 1]:
            O(225 + side * 168, 554, 42, 97, "aa543a")
            O(225 + side * 144, 505, 23, 57, "e79455")
    else:
        room(t, k, u)
    pop()
    if k in ["tape", "pass"]:
        R(0, 0, 450, 800, "0f717a40", None)
        for n in range(0, 800, 5):
            L([0, n, 450, n], "002a3955", 1)
        for xx in [24, 426]:
            for yy in [64, 736]:
                L(
                    [
                        xx + 32 * (1 if xx < 225 else -1),
                        yy,
                        xx,
                        yy,
                        xx,
                        yy + (32 if yy < 400 else -32),
                    ],
                    cream,
                    2,
                )
        if t % 1 < 0.68:
            O(62, 103, 7, 7, "ff5149")
        f.c.set_font_size(19)
        f.color(cream)
        f.c.move_to(80, 110)
        f.c.show_text("REC    02:14:%02d" % int(t - 29))
    if k in ["past", "photo"]:
        glow(349, 217, 380, "ffc26b40")
    if t > 60.8:
        R(0, 0, 450, 800, "111128%02x" % int(255 * ease((t - 60.8) / 0.68)), None)
    im = cv2.cvtColor(
        np.ndarray((h, w, 4), np.uint8, buffer=surface.get_data()), cv2.COLOR_BGRA2BGR
    )
    return cv2.addWeighted(im, 1, cv2.cvtColor(f.grain(w), cv2.COLOR_GRAY2BGR), 1, -124)


if __name__ == "__main__":
    Path("cache").mkdir(exist_ok=True)
    if "--render" in sys.argv:
        with subprocess.Popen(
            "ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 720x1280 -r 30 -i - -c:v libx264 -crf 20 -preset veryfast -threads 3 -pix_fmt yuv420p cache/Dastak-picture.mp4".split(),
            stdin=subprocess.PIPE,
        ) as p:
            for i in range(1845):
                p.stdin.write(frame(i / 30, 720).tobytes())
        if p.returncode:
            raise RuntimeError(p.returncode)
    else:
        rows = [
            frame((s[0] + e) / 2, 144)
            for s, e in zip(shots, [r[0] for r in shots[1:]] + [61.5])
        ]
        cv2.imwrite(
            "Dastak-Storyboard.jpg",
            np.vstack([np.hstack(rows[i : i + 8]) for i in range(0, len(rows), 8)]),
        )
