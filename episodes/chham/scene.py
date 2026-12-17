"""Door, warning, ankle bells. Staging study for the first 11.5 seconds."""

from classic_art import actor, land, lamp, tree2, house
from film import (
    push,
    pop,
    glow,
    grad,
    ink,
    cream,
    gold,
    O,
    R,
    B,
    P,
    L,
    sin,
    cos,
    pi,
    ease,
    arm,
)
from blocking import move

S = [
    move(0, 0, "dusk", (159, 259, 0.81), (276, 437, 1.14)),
    move(0, 0.49, "shut", (265, 427, 1.18), (311, 449, 1.62)),
    move(0, 0.79, "bolt", (295, 451, 2.45), (346, 448, 3.12)),
    move(1, 0, "warning", (268, 425, 1), (187, 389, 1.42)),
    move(2, 0, "finger", (175, 368, 1.58), (166, 335, 2.26)),
    move(3, 0, "listen", (329, 415, 1.74), (338, 371, 2.21)),
    move(3, 0.44, "chime", (233, 446, 2.28), (270, 452, 3.48)),
    move(3, 0.73, "night", (309, 511, 1.37), (211, 403, 0.97)),
]
MOVES = {
    "dusk": ("glide", -25, 0.018),
    "shut": ("settle", -9, 0),
    "bolt": ("catch", 0, 0),
    "finger": ("settle", 0, -0.022),
    "chime": ("catch", -9, 0.035),
    "night": ("glide", 20, -0.018),
}


def street(t, u, night):
    land(t, u, "lane")
    if not night:
        R(-600, -450, 1750, 858, grad(0, 0, 0, 408, "573966", "e36652", "ffdb83"), None)
        glow(275, 296, 180, "ffb847bd")
        O(275, 296, 42, 42, "fff1a1", None)
        for j in range(8):
            x = 65 + 84 * t + j * 27
            y = 235 - 22 * t + sin(j * 2) * 24
            h = sin(t * 9 + j) * 7
            B(
                [
                    x - 12,
                    y + h,
                    x - 5,
                    y - 6,
                    x - 2,
                    y - 2,
                    x,
                    y + 3,
                    x + 5,
                    y - 5,
                    x + 9,
                    y - 3,
                    x + 14,
                    y + h,
                ],
                ink,
                2,
            )
        for j in range(11):
            house(j * 82 - 201 - u * 9, 446 + 13 * sin(j), 0.62, t, j)
    for side in [-1, 1]:
        for j in range(3):
            x = 225 + side * (111 + j * 148) - 46 * u
            house(x, 510 + 110 * j, 1.02 + j * 0.62, t, j + 1)
    tree2(30 - 82 * u, 595, 1.2, t)
    for j in range(3):
        B([-200, 83 + j * 17, 55, 219, 374, 300, 639, 1 + j * 36], ink, 2)
    for j in range(13):
        x = -56 + j * 49
        y = 178 - ((x - 225) / 53) ** 2 * 2.4
        L([x, y, x, y + 22], ink, 2)
        O(x, y + 22, 4, 6, gold)
        glow(x, y + 22, 27, "ffa13780")
    x = 108 - 266 * u
    R(x - 12, -400, 24, 1300, "271932")
    lamp(x + 38, 311, t)
    if night:
        for j in range(3):
            p = u * 2 - j * 0.34
            if 0 < p < 1:
                O(
                    236 + j * 13,
                    585 + j * 56,
                    8 + p * 45,
                    3 + p * 11,
                    None,
                    "a4e7ff" + format(int(195 * (1 - p)), "02x"),
                    1.7,
                )


def wall(t):
    R(-500, -420, 1500, 1600, grad(0, 60, 0, 772, "331932", "b95737", "522439"), None)
    for j in range(12):
        R(-330, 80 * j, 1300, 5, "361b3055", None)
        for i in range(9):
            R(148 * i - 350 + 74 * (j % 2), 80 * j, 4, 81, "48193555", None)
    R(-360, 617, 1300, 360, grad(0, 615, 0, 950, "985047", "231833"), None)
    for j in range(16):
        L([j * 75 - 300, 617, j * 201 - 1140, 1120], "502537", 2)
    for j in range(6):
        L([-500, 618 + 27 * j**1.53, 900, 618 + 27 * j**1.53], "4a2239", 3)
    R(62, 202, 326, 24, "492039")
    for i in range(18):
        x = 65 + i * 19
        y = 219 + 38 * abs(sin(pi * i / 8.5))
        O(x, y, 10, 11, "ff982e" if i % 3 else "efdb67", "8c4337", 1)
    lamp(44, 364, t)


def door(t):
    wall(t)
    R(177, 242, 235, 377, "341c32")
    R(190, 256, 209, 359, "ffbf69")
    glow(287, 415, 245, "ffc06199")
    p = ease((t - 2.21) / 0.91)
    for side in [-1, 1]:
        push(295 + side * 105, 255)
        import film

        film.c.scale(-side * (0.17 + 0.83 * p), 1)
        R(0, 0, 105, 359, grad(0, 0, 105, 0, "4a2436", "9c5334", "5a2830"), ink, 4)
        for j in range(2):
            R(10, 17 + 177 * j, 85, 142, "613136", "de8551", 2)
            R(17, 24 + j * 177, 71, 128, "814036")
            for i in range(4):
                O(25 + i * 18, 37 + j * 177, 3, 3, gold)
        O(82, 143, 10, 10, gold)
        O(82, 155, 9, 15, None, "ffca66", 3)
        R(60, 184, 45, 25, "49313a", "f6af54", 2)
        pop()
    if t >= 3.09:
        x = 218 + 52 * ease((t - 3.42) / 0.4)
        R(x, 445, 78, 10, "efac55")
        L([x + 14, 449, x + 14, 467], "ffde7a", 6)
        for xx in [256, 330]:
            R(xx, 439, 11, 22, "ad593c", gold, 2)
        p = ease((t - 3.16) / 0.23) * (1 - ease((t - 3.88) / 0.25))
        push(x + 13 + 87 * (1 - p), 463 + 90 * (1 - p))
        L([130, 125, 57, 71, 0, 0], ink, 17)
        L([130, 125, 57, 71, 0, 0], "d37a46", 10)
        O(0, 0, 17, 14, "ffad5f")
        for i in range(4):
            O(i * 6 - 10, -8, 4, 8, "ffb468")
        pop()


def grandmother(t):
    push(156, 336 + 2 * sin(t * 3))
    O(-34, -44, 31, 29, "ded4c9")
    P(
        [-33, 36, 36, 38, 69, 270, -73, 270],
        grad(-60, 0, 60, 0, "796789", "ece3c9", "c79782"),
        ink,
        3,
    )
    P([34, 41, 52, 89, -54, 180, -44, 134], "fdf0cd")
    L([48, 88, -54, 174], "ad4b32", 6)
    for i in range(7):
        L([-18 + 5 * i, 143, -47 + i * 16, 259], "a37475", 1)
    L([-64, 257, 64, 257], "b95133", 6)
    O(0, 0, 60, 60, grad(-36, 43, 51, -32, "9e4836", "fbb15c"), ink, 3)
    B(
        [
            -60,
            4,
            -83,
            -76,
            35,
            -96,
            57,
            -22,
            44,
            -25,
            27,
            -31,
            15,
            -43,
            1,
            -20,
            -42,
            -15,
            -60,
            4,
        ],
        ink,
        2,
        "ede1d5",
    )
    O(-49, 22, 5, 9, gold)
    O(11, -13, 4, 4, "9e2833")
    L([-34, 6, 52, 6], ink, 2)
    for x in [-9, 31]:
        O(x, 7, 18, 15, "ffefbe77", ink, 2)
        O(x + 5, 5, 3, 5, ink, None)
        L([x - 11, -10, x + 5, -14], ink, 3)
        L([x - 9, 26, x + 1, 24], "a64a2b", 1.4)
    O(12, 34, 7, 2 + 4 * abs(sin(12 * t)), "541932")
    arm(-30, 80, -23, 160, 1)
    p = ease((t - 4.58) / 0.68)
    x = 76 + 9 * sin(7 * t)
    y = 101 - 96 * p
    L([34, 77, 85, 95, x, y], ink, 9)
    L([34, 77, 85, 95, x, y], "ec9951", 5)
    O(x, y, 9, 10, "eda354")
    L([x + 3, y, x + 9 + 6 * sin(9 * t), y - 23], ink, 9)
    L([x + 3, y, x + 9 + 6 * sin(9 * t), y - 23], "ffbf69", 5)
    pop()


def bells(t):
    R(-300, -300, 1200, 1400, grad(0, 250, 0, 657, "321a32", "af4b37", "492139"), None)
    glow(247, 428, 196, "ffb94791")
    for i in range(19):
        x = 56 + i * 22
        y = 384 + 37 * sin(i * pi / 18)
        O(x, y, 12, 6, "a21f32", gold, 2)
    for i in range(7):
        push(119 + i * 46, 399 + 23 * sin(i * pi / 6), 0.18 * sin(20 * t + i * 0.4))
        O(0, 9, 6, 11, None, gold, 3)
        O(0, 32, 20, 19, grad(-16, 20, 15, 49, "8a3924", "ffeb89", "d48129"), ink, 2)
        O(-6, 25, 6, 3, cream, None)
        L([-17, 35, 17, 35], ink, 2)
        O(0, 35, 3, 3, ink)
        pop()


def paint(k, t, u):
    if k in ("dusk", "night"):
        street(t, u, k == "night")
    elif k in ("shut", "bolt"):
        door(t)
    elif k == "chime":
        bells(t)
    else:
        wall(t)
        R(254, 246, 164, 254, "271933")
        R(265, 258, 142, 229, grad(0, 260, 0, 480, "162350", "516185"))
        O(357, 299, 29, 29, cream)
        for j in range(4):
            R(276 + j * 36, 252, 6, 242, "321932")
        O(157, 609, 89, 9, "2a132a77", None)
        grandmother(t)
        actor(
            "n",
            334,
            380,
            0.91,
            t,
            "shock" if t > 7.73 else "doubt",
            -1 if t < 8.15 else 1,
            0.12 * sin(4 * t),
        )
        glow(53, 368, 185, "ffb45245")
