"""Ghanti art, rig, camera and finishing pass. All distances use the 450 x 800 stage."""

from film import *
import film as f
from blocking import travel

copper = grad


def bell(x, y, s, a=0, big=False):
    push(x, y, a, s)
    O(0, -35, 7, 10, None, "d58a36", 4)
    B(
        [-32, 14, -16, 5, -30, -31, 0, -31, 30, -31, 16, 5, 32, 14],
        ink,
        2,
        grad(-31, 0, 31, 0, "703640", "d27224", "ffdf74", "e99c35", "773432"),
    )
    B([-21, -2, -10, 2, 12, 2, 21, -2], "ffefa2", 2)
    O(0, 15, 33, 9, "a85424", ink, 2)
    O(0, 16, 28, 6, "411f2b", ink, 1)
    if not big:
        O(0, 20, 5, 6, gold)
        P([0, -35, -26, -47, -21, -29, 0, -35, 23, -46, 19, -27], "ee322b")
        L([0, -36, 6, -17, 15, -9], "eb392d", 4)
    else:
        O(0, 13, 4, 2, None, "9e6048", 1)
    pop()


def lamp(x, y, t):
    L([x, y - 100, x, y], ink, 3)
    P([x - 19, y, x, y - 18, x + 19, y], "502736")
    O(x, y + 5, 8, 12, cream)
    glow(x, y, 104 + 4 * sin(12 * t), "ffac4399")


def tree2(x, y, s, t):
    push(x, y, 0, s)
    P(
        [
            -44,
            0,
            -18,
            -65,
            -17,
            -194,
            -95,
            -273,
            -18,
            -221,
            -27,
            -354,
            3,
            -237,
            84,
            -305,
            12,
            -201,
            15,
            -62,
            47,
            0,
        ],
        "211c33",
    )
    for j in range(19):
        a = j * 2.4
        X = cos(a) * 132
        Y = -309 + sin(a) * 74
        O(X, Y, 63, 46, "132338" if j % 2 else "162d3e", None)
        B(
            [
                X,
                Y,
                X - 9,
                Y + 50,
                X + 7,
                Y + 71,
                X + 9 * sin(t + j),
                Y + 117 + j % 4 * 23,
            ],
            "17182c",
            2,
        )
    pop()


def house(x, y, s, t, j):
    push(x, y, 0, s)
    R(
        -77,
        -164,
        154,
        164,
        grad(0, -160, 0, 0, "262342", ["805064", "5a5372", "406079"][j % 3], "333149"),
    )
    P([-100, -158, -45, -219, 65, -219, 96, -158], "542e43")
    for a in range(16):
        L([-44 + a * 7, -217, -96 + a * 12.5, -160], "2e2135", 2)
    R(-80, -158, 160, 8, "231833")
    R(-30, -104, 54, 104, "241e34")
    R(-26, -100, 43, 98, "422a40")
    for n in range(4):
        L([-21 + n * 10, -97, -21 + n * 10, 0], ink, 1)
    R(34, -111, 33, 48, "ffa74e" if j % 2 else "172037")
    for n in range(3):
        L([40 + n * 10, -111, 40 + n * 10, -62], ink, 2)
    for n in range(12):
        R(-75 + n * 11, -6 - (n * 37) % 30, 9, 4, "ae7d7644", None)
    if j % 2:
        glow(52, -83, 72, "ffad4760")
    pop()


def land(t, u, k):
    day = k in ("cycle", "break", "dawn")
    past = k in ("fall", "roll", "reach")
    field = (
        k
        in "run mud bare well jump point light talk ask gift son saved return hug dawn roll reach fall".split()
    )
    dx = (u - 0.5) * (310 if k in ("run", "roll") else 34)
    R(
        -700,
        -500,
        2000,
        1900,
        grad(
            0,
            0,
            0,
            514,
            *(
                ["455894", "fd9664", "ffe894"]
                if day
                else (
                    ["080e27", "243b69", "9e6271"]
                    if past
                    else ["060b22", "162752", "45628a"]
                )
            )
        ),
        None,
    )
    for j in range(58):
        O((j * 131) % 790 - 160 - dx * 0.06, (j * 77) % 330, 1, 0.9, "fff9ce88", None)
    X = 342 - dx * 0.1
    Y = 330 if day else 142
    glow(X, Y, 162, "ffdf9d88" if day else "acdfff4a")
    O(X, Y, 38, 38, "ffe494" if day else "ddf3ff", None)
    for j in range(7):
        O((j * 127 + t * 7) % 900 - 222, 98 + 40 * j, 130, 8, "aebafa12", None)
    for j in range(22):
        x = j * 51 - 300 - dx * 0.25
        O(x, 410 + 28 * sin(j), 91, 68, "233350", None)
        if j % 2:
            house(x, 438, 0.53, t, j)
    R(
        -800,
        428,
        1900,
        1000,
        grad(0, 428, 0, 850, "735364" if not day else "c77c53", "352c46", "14172c"),
        None,
    )
    if field:
        for j in range(120):
            x = j * 9 - 300 - dx * 0.5
            y = 499 + 17 * sin(j * 0.3)
            a = 6 * sin(t * 2 + j * 0.31)
            P(
                [
                    x - 9,
                    y,
                    x - 18 + a,
                    y - 67,
                    x,
                    y - 26,
                    x + 5 + a,
                    y - 94 - j % 4 * 6,
                    x + 7,
                    y - 30,
                    x + 29 + a,
                    y - 58,
                    x + 10,
                    y + 12,
                ],
                "173740",
                "112137",
                1,
            )
        tree2(-18 - dx * 0.4, 494, 1.2, t)
        tree2(498 - dx * 0.46, 480, 0.86, t)
        for j in range(4):
            L([-300, 486 + j * 8, 900, 486 + j * 8], "223040", 5)
    else:
        for j in range(3):
            for side in (-1, 1):
                house(
                    225 + side * (96 + j * 109) - dx * 0.4,
                    482 + j * 72,
                    0.72 + 0.51 * j,
                    t,
                    j + (side + 1) // 2,
                )
        for j in range(3):
            B([-180, 20 + j * 28, 45, 206 + j * 50, 368, 310, 603, 18 + j * 62], ink, 2)
        if k not in ("tower", "temple", "empty", "break", "look"):
            lamp(90, 267, t)
    for j in range(85):
        x = (j * 169 - dx) % 865 - 214
        y = 510 + (j * 79) % 351
        O(x, y, 3 + j % 11, 1 + j % 2, "e3947533" if j % 2 else "140f293d", None)
    for j in range(6):
        x = (j * 277 - dx) % 880 - 180
        y = 539 + j * 53
        O(x, y, 62, 6, "6689a647", None)
        L([x - 23, y, x + 21, y], "8dc8dc70", 1)


def actor(who, x, y, s, t, mood="shock", look=1, tilt=0, act="", u=0, alpha=1):
    ghost = who == "g"
    kid = who == "b"
    run = act == "run"
    a = sin(t * 13) if run else 0
    if ghost:
        glow(x, y + 59 * s, 182 * s, "6afae977")
    push(x, y - abs(a) * 9 * s, tilt, s)
    if alpha < 1:
        f.c.push_group()
    if run:
        for i in (-1, 1):
            h = i * 61 * a
            v = 251 - 32 * max(0, -i * cos(t * 13))
            L([i * 14, 164, h * 0.46 + 22, 210, h, v], ink, 7)
            O(h, v, 11, 4, ink)
    if kid:
        O(0, -24, 56, 45, ink)
    person(
        0,
        0,
        who == "n",
        t,
        mood,
        look,
        0.08 * sin(3 * t) if run else 0.055 * sin(2 * t),
        True,
        "front" if run or act in ("pedal",) else False,
        (
            ("294478", "417fc0", "7dbbea")
            if kid
            else (
                ("562032", "bc3044", "ff7550")
                if ghost
                else ("103545", "15857d", "50cec0")
            )
        ),
    )
    if kid:
        for i in range(5):
            O(-41 + i * 20, -42 - 9 * cos(i - 2), 16, 14, ink, None)
        if mood == "sad":
            O(29, 22 + 10 * sin(3 * t), 2.6, 6, "bceefd", None)
    if ghost:
        R(-17, -16, 34, 4, cream, None)
        O(0, -15, 3, 5, "b42526", None)
    if who == "n" and mood == "shock":
        O(-44, 11 + 7 * sin(t * 3), 2, 5, "c0e8ea", None)
    l = (-51, 165)
    r = (54, 161)
    if run:
        l = (-49 + a * 49, 127)
        r = (49 - a * 49, 117)
    if act == "ring":
        l = (-82, 89 + 12 * sin(11 * t))
    if act == "point":
        r = (106, 92 + 65 * ease(u))
    if act == "call":
        r = (67, 24 + 78 * (1 - ease(u * 2)))
    if act == "cling":
        l = (-63, -63)
        r = (63, -63)
    if act == "pedal":
        r = (93, 94)
        l = (68, 96)
    if act == "torch":
        r = (115, 92)
    if act == "hug":
        r = (125, 96)
    if act == "rope":
        l = (19, 67)
        r = (28, 34)
    if (
        act in ("cling", "rope", "call", "ring", "point", "torch", "hug", "pedal")
        or run
    ):
        for sign, (hx, hy) in [(-1, l), (1, r)]:
            ex = sign * 63 if act not in ("pedal", "hug") else (sign * 34 + hx) * 0.5
            ey = (hy + 78) * 0.5 + 12
            if act == "rope":
                ex = sign * 44
                ey = 86 if sign < 0 else 61
            if act == "call" and sign > 0:
                ex = 79
                ey = 84
            if act == "point" and sign > 0:
                ex = 70
                ey = 100
            if act == "ring" and sign < 0:
                ex = -60
                ey = 110
            if run:
                ex = sign * 50
                ey = 108 + sign * a * 21
            if act == "hug" and sign < 0:
                continue
            pts = [34 * sign, 78, ex, ey, hx, hy]
            L(pts, ink, 7)
            L(pts, "ca7439", 3.6)
            O(hx, hy, 5, 5, "ec984a")
    else:
        arm(-34, 78, *l, 1)
        arm(34, 78, *r, -1)
    if act == "ring" or (ghost and act in ("point", "run") and s != 0.8):
        bell(l[0], l[1] + 29, 0.67, 0.24 * sin(t * 11))
    if act == "torch":
        push(*r, 0.68)
        R(-25, -8, 48, 16, "192538")
        P([12, -8, 35, -16, 35, 16, 12, 8], "5c6572")
        O(35, 0, 4, 16, cream)
        pop()
    if alpha < 1:
        f.c.pop_group_to_source()
        f.c.paint_with_alpha(alpha)
    pop()


def temple(k, t, u):
    push(275, 306, 0, 0.55 if k == "tower" else 1)
    P(
        [-125, -148, -73, -211, -34, -331, 0, -392, 34, -331, 73, -211, 125, -148],
        "a74932",
    )
    for j in range(8):
        w = 32 + j * 10
        R(-w, -319 + j * 23, 2 * w, 8, "eb8d41")
    L([0, -386, 0, -501], ink, 4)
    P([0, -500, 76, -487 + 11 * sin(t * 3), 0, -456], "ef5024")
    R(-184, -181, 368, 39, "9e4031")
    R(-169, -146, 338, 15, gold)
    for j in (-1, 1):
        x = 142 * j
        R(
            x - 17,
            -130,
            34,
            401,
            grad(x - 17, 0, x + 17, 0, "70303a", "ee9753", "864239"),
        )
        for y in (-123, -88, 212, 240):
            R(x - 23, y, 46, 12, "ffa54e")
        for i in range(16):
            O(
                j * (i * 9),
                -131 + 58 * sin(pi * i / 16),
                6,
                8,
                "ec6e2e" if i % 3 else gold,
            )
        lamp(j * 96, 138, t)
    for j in range(4):
        R(
            -166 - j * 16,
            261 + j * 18,
            332 + j * 32,
            19,
            "764252" if j % 2 else "975659",
        )
    for j in range(6):
        O(0, -130 + j * 11, 5, 9, None, gold, 3)
    bell(0, 14, 2.18, 0, True)
    if k == "break":
        y = 41 + min(210, 550 * u * u)
        L([0, y, 0, y + 48], "52272b", 9)
        O(0, y + 48, 14, 17, "b36c35")
    pop()


def rim(front):
    if not front:
        O(266, 540, 192, 46, "110f22aa", None)
        for x in [135, 396]:
            R(x - 7, 230, 14, 233, "6b3e34")
        R(103, 224, 325, 16, "ae6c44")
        O(265, 246, 22, 22, "613437")
        O(265, 246, 11, 11, "edb85b")
        L([285, 246, 294, 457], "cf9658", 4)
        O(266, 458, 159, 49, "948390")
        O(266, 458, 136, 34, "090e1d")
    else:
        for j in range(4):
            y = 534 - j * 25
            B(
                [
                    107,
                    y,
                    125,
                    y + 68,
                    406,
                    y + 68,
                    425,
                    y,
                    425,
                    y + 8,
                    425,
                    y + 19,
                    425,
                    y + 26,
                    403,
                    y + 92,
                    132,
                    y + 92,
                    107,
                    y + 26,
                    107,
                    y + 13,
                    107,
                    y + 5,
                    107,
                    y,
                ],
                ink,
                2,
                grad(107, 0, 425, 0, "292537", "645269", "997780", "42394c"),
            )
            for i in range(6):
                a = 0.25 + i * 0.48 + j % 2 * 0.19
                x = 266 + 154 * cos(a)
                h = y + 50 * sin(a)
                L([x, h, x - 3, h + 24], "2d1e32", 1.6)
        B(
            [
                107,
                458,
                120,
                525,
                410,
                525,
                425,
                458,
                425,
                468,
                425,
                478,
                425,
                480,
                401,
                548,
                130,
                548,
                107,
                480,
                107,
                473,
                107,
                466,
                107,
                458,
            ],
            ink,
            2,
            "776376",
        )
        B([107, 458, 120, 525, 410, 525, 425, 458], "e6b596", 4)


def inside(k, t, u):
    R(-350, -540, 1200, 2000, "101226")
    for j in range(-4, 14):
        for i in range(-2, 7):
            x = i * 100 + j % 2 * 50 - 75
            y = j * 61 + 11
            R(
                x,
                y,
                98,
                59,
                ["47394b", "363449", "433d55", "544051"][(i + j * 3) % 4],
                ink,
                2,
            )
            L([x + 3, y + 54, x + 3, y + 4, x + 90, y + 4], "ba898248", 3)
            for h in range(3):
                R(x + 11 + 21 * h, y + 18 + (i * j * h) % 24, 13, 3, "251e3455", None)
    O(225, 794, 460, 168, "0b1629")
    for i in range(7):
        O(225, 718, 103 + i * 26 + 12 * sin(t * 4), 12 + i * 5, None, "7bdce244", 2)
    R(152, 368, 146, 40, "9e6150")
    P([152, 368, 163, 354, 288, 354, 298, 368], "dd9663")
    y = 420 + 3 * sin(t * 5)
    if k == "lift":
        y -= 302 * ease(u)
    if k == "saved":
        actor("g", 143, 373, 0.8, t, "sad", 1, 0, "point", 0.35, 0.72)
        glow(208, 460, 130, "95efff77")
        actor("b", 284, 446, 0.65, t, "sad", -1, 0, "")
        bell(228, 490, 0.58)
    else:
        if k in ("rope", "lift"):
            v = 450 if k == "lift" else -50 + 482 * ease(u * 1.16)
            if k == "lift":
                v = y + 26
            L([251, -200, 247, v], "fbc275", 6)
            O(247, v, 22, 33, None, "cf8842", 5)
        actor(
            "b",
            225,
            y,
            0.78,
            t,
            "shock" if k == "voice" else "sad",
            -1,
            0.02 * sin(t * 5),
            "rope" if k == "lift" else "cling",
        )
        if k == "lift":
            L([247, -200, 247, y + 26, 240, y + 52], "eab465", 4)
            for x0, y0 in [(247, y + 26), (240, y + 52)]:
                O(x0, y0, 5, 5, "ed994a")
    if k == "dark":
        R(-300, -400, 1100, 1800, "03081adb", None)
        glow(100 + 140 * u, 500 - 180 * u, 155, "7990b349")
    else:
        g = ca.RadialGradient(229, 431, 35, 229, 431, 320)
        for z, a in [
            (0, "ffe39015"),
            (0.55, "ffe69022"),
            (0.59, "0810259b"),
            (1, "030719ed"),
        ]:
            g.add_color_stop_rgba(z, *rgba(a))
        R(-310, -450, 1100, 1800, g, None)
        if k == "voice":
            R(-300, -400, 1100, 1800, "0509239a", None)


def scene(k, t, u):
    if k in ["boy", "voice", "dark", "lift", "rope", "saved"]:
        inside(k, t, u)
        return
    land(t, u, k)
    if k in ("tower", "temple", "empty", "break", "look"):
        temple(k, t, u)
        if k in ("temple", "look"):
            actor("n", 144, 437, 0.91, t, "shock", 1, -0.13 * ease(u))
    elif k == "shop":
        R(-200, -200, 900, 1300, grad(0, 40, 0, 630, "1d1832", "814948", "362337"))
        for j in range(8):
            R(-120, j * 63, 810, 4, "461e3588", None)
        for j in range(7):
            x = j * 81 - 24
            L([x, 188, x, 344 + j % 3 * 19], ink, 5)
            O(x, 353 + j % 3 * 19, 21, 21, None, ink, 9)
        R(-150, 399, 780, 37, "492333")
        lamp(103, 241, t)
        P([-100, 440, 540, 440, 780, 644, -300, 644], "91503c")
        R(-180, 642, 900, 410, "432231")
        for j in range(6):
            L([-250, 455 + j * 34, 740, 455 + j * 34], "542533", 2)
        push(152, 533, -1.99)
        R(-9, 0, 18, 122, "8e4e34")
        O(0, 117, 30, 29, "cd8246")
        O(10, 117, 10, 17, "f3b654", None)
        O(0, 0, 12, 11, None, "532633", 6)
        pop()
        glow(230, 487, 170, "ffb54249")
    elif k in ("turn", "call"):
        actor(
            "n",
            150,
            404,
            1,
            t,
            "shock",
            2 * ease(u * 3) - 1,
            0.15 * sin(u * 4),
            "call" if k == "call" else "",
            u,
        )
    elif k in ("lane", "ghost", "hand", "return"):
        actor(
            "g",
            260,
            380 + 4 * sin(t * 3),
            0.91,
            t,
            "sad",
            -1,
            0,
            "ring",
            u,
            (ease(u) * 0.75 if k == "lane" else 0.82),
        )
        if k == "return":
            actor("n", 105, 435, 0.84, t, "sad")
    elif k in ("photo", "fire"):
        R(-200, -200, 900, 1400, "341327ac", None)
        if k == "photo":
            R(125, 245, 230, 292, "88402c", gold, 5)
            R(138, 258, 204, 264, "df955e")
            f.c.save()
            f.c.rectangle(138, 258, 204, 264)
            f.c.clip()
            actor("g", 240, 365, 1.18, t, "happy")
            f.c.restore()
            for j in range(45):
                O(
                    135 + j * 4.8,
                    269 + 217 * sin(pi * j / 44),
                    9,
                    10,
                    "ff851a" if j % 3 else cream,
                )
        else:
            actor("n", 105, 364, 0.85, t, "sad")
            for j in range(6):
                R(170 - j * 7, 473 + j * 20, 217 + j * 13, 22, "5b3232")
            for j in range(20):
                x = 171 + j * 11
                h = 132 + 86 * sin(t * 9 + j * 7)
                B(
                    [
                        x,
                        518,
                        x - 58,
                        483,
                        x + 18,
                        462,
                        x + 27,
                        520 - h,
                        x + 14,
                        465,
                        x + 50,
                        504,
                        x,
                        518,
                    ],
                    None,
                    1,
                    "ff632392" if j % 2 else "ffbf36c9",
                )
        glow(271, 506, 359, "ff8129b8")
    elif k in ("cycle", "fall"):
        q = ease((u - 0.39) * 1.96) if k == "fall" else 0
        push(216 + (u - 0.5) * 102, 577, 0.88 * q)
        for x in (-86, 86):
            O(x, 0, 54, 54, None, ink, 8)
            O(x, 0, 50, 50, None, cream, 2)
            for j in range(14):
                a = j * pi / 7 + t * 5
                L([x, 0, x + 50 * cos(a), 50 * sin(a)], "b7ceda", 0.9)
        pts = [
            -86,
            0,
            -26,
            -81,
            67,
            -81,
            5,
            0,
            -86,
            0,
            -26,
            -81,
            5,
            0,
            67,
            -81,
            86,
            0,
            56,
            -129,
            91,
            -129,
        ]
        L(pts, ink, 10)
        L(pts, "ed6245", 5)
        actor(
            "b", 2, -207, 0.83, t, "shock" if k == "fall" else "happy", 1, 0.08, "pedal"
        )
        for i in [-1, 1]:
            L(
                [
                    8,
                    -73,
                    34 + i * 12,
                    -36,
                    8 + i * 18 * cos(t * 6),
                    i * 17 * sin(t * 6),
                ],
                ink,
                6,
            )
        bell(91 + 75 * q, -103 + 21 * q, 0.57, 0.22 * sin(t * 8))
        pop()
    elif k == "run":
        actor("n", 73 + u * 101, 421, 0.82, t, "shock", 1, 0.17, "run")
        actor("g", 249 + u * 156, 362, 0.87, t, "sad", 1, 0.21, "run", u, 0.78)
    elif k in ("mud", "bare"):
        for j in range(7):
            x = 122 + 36 * j
            y = 689 - j * 52 + (-1) ** j * 15
            if (k == "bare" and j < 2) or (k == "mud" and j < 4 + u * 4):
                push(x, y, 0.49)
                O(0, 0, 11, 22, "23182e")
                O(0, 27, 9, 8, "261a32")
                pop()
        if k == "bare":
            actor("g", 208 + u * 122, 295, 0.84, t, "sad", 1, 0.1, "run", u, 0.72)
        else:
            actor("n", 210 + 104 * u, 290, 0.71, t, "shock", 1, 0.1, "run")
    elif k == "roll":
        bell(120 + 215 * u, 542 - abs(sin(u * 10)) * 25, 0.82, u * 11)
        for j in range(5):
            L(
                [78 + 215 * u - j * 8, 517 + j * 7, 108 + 215 * u, 514 + j * 7],
                "ffbd786e",
                2,
            )
    elif k in ("well", "point", "jump", "reach", "light"):
        rim(False)
        if k == "light":
            actor("n", 108, 358, 0.94, t, "shock", 1, 0.14, "torch")
            if u > 0.32:
                P(
                    [224, 466, 242, 447, 490, 524, 320, 707],
                    grad(231, 449, 381, 657, "fff6bca9", "ffe5a600"),
                    None,
                )
                glow(232, 455, 91, "ffed92bb")
        else:
            jump = k in ("jump", "reach")
            q = ease((u - 0.05) * 1.45) if jump else 0
            if k == "reach" and q < 0.4:
                bell(226 + 72 * q, 429 + 159 * q, 0.52, 3 * u)
            f.c.save()
            f.c.rectangle(-300, -200, 1200, 690)
            f.c.clip()
            actor(
                "b" if k == "reach" else "g",
                158 + 113 * q,
                323 + 286 * q * q - 72 * sin(q * pi),
                0.75,
                t,
                "shock" if k == "reach" else "sad",
                1,
                0.41 * q,
                "point" if k != "well" else "ring",
                u,
                1 if k == "reach" else 0.83,
            )
            f.c.restore()
        rim(True)
    elif k == "gift":
        R(-165, -140, 800, 1200, "0f193588", None)
        L([-32, 582, 158, 509], ink, 56)
        L([-32, 582, 158, 509], "bc683a", 49)
        O(202, 502, 81, 36, "e6944d", ink, 3)
        for j in range(4):
            O(260, 485 + j * 11, 32 - j * 4, 9, "ed9d51")
        q = ease(u * 1.8)
        v = ease((u - 0.59) * 2.6)
        x = 328 - 108 * q
        y = 351 + 106 * q
        bell(x, y, 1.24, 0.11 * sin(7 * t))
        glow(x, y, 107, "ffb84155")
        L([540, 302, x + 92 * v, y - 43 - 79 * v], ink, 26)
        L([540, 302, x + 92 * v, y - 43 - 79 * v], "d98543", 21)
        O(x + 92 * v, y - 43 - 79 * v, 22, 15, "eda05c")
    else:
        rim(False)
        rim(True)
        end = k in ("hug", "dawn")
        actor("n", 160, 407, 0.89, t, "sad", 1, 0.1, "hug" if end else "")
        actor(
            "b",
            250 if end else 285,
            478,
            0.59,
            t,
            "sad" if k != "son" else "shock",
            -1,
            -0.22 if end else 0,
        )
        if end:
            L([131, 480, 172, 556, 254, 535], ink, 9)
            L([131, 480, 172, 556, 254, 535], "d88442", 5)
            O(254, 535, 7, 7, "d88442")
            bell(254, 561, 0.51)


@functools.cache
def noise(w):
    a = np.random.default_rng(8).normal(0, 3, (w * 16 // 9, w)).astype(np.int16)
    return np.repeat(a[:, :, None], 3, 2)


def draw(n, S, cuts, paint, w=720, legacy=False, moves=None, locked=False):
    j = int(np.searchsorted(cuts, n, "right")) - 1
    i, r, k, x, y, a, b, d, *vertical = S[j]
    t = n / 30
    u = (n - cuts[j]) / (cuts[j + 1] - cuts[j])
    mode, arc, roll = (moves or {}).get(k, ("glide", 0, 0))
    q = 0.5 if locked else travel(u, mode)
    if locked or mode == "hold":
        arc = roll = 0
    y += arc * sin(pi * q)
    h = w * 16 // 9
    surf = ca.ImageSurface(ca.FORMAT_RGB24, w, h)
    f.c = c = ca.Context(surf)
    c.scale(w / 450, w / 450)
    c.set_line_join(1)
    c.set_line_cap(1)
    if legacy and k == "tower":
        y -= 136 * (1 - q)
    if legacy and k == "jump":
        y += 68 * q
    if legacy and k == "lift":
        y -= 150 * q
    if legacy and k == "break":
        y += 128 * (q - 0.42)
    z = 4 * sin(65 * t) * exp(-8 * u) if legacy and k in ("boy", "empty", "fire") else 0
    push(
        225 + z,
        400,
        0.017 * sin(j + q * 2)
        + roll * sin(pi * q)
        + (0.08 * sin(pi * u) if legacy and k in ["fall", "jump", "turn"] else 0),
        a + (b - a) * q,
    )
    c.translate(
        -x - d * (q - 0.5),
        -y - (vertical[0] if vertical else 0) * (q - 0.5) - 6 * sin(q * pi),
    )
    paint(k, t, u)
    pop()
    if k not in (
        "photo",
        "gift",
        "dark",
        "boy",
        "voice",
        "lift",
        "rope",
        "saved",
        "shop",
    ):
        for m in range(22):
            X = (m * 101 + t * 9) % 490 - 20
            Y = (m * 187 - t * 12) % 870
            O(X, Y, 1.3, 1.3, "ffdc8a8a", None)
        if k in (
            "well",
            "run",
            "reach",
            "jump",
            "hug",
            "dawn",
            "tower",
            "lane",
            "fall",
            "point",
        ):
            for l in [-1, 1]:
                for m in range(12):
                    X = 225 + l * (144 + m * 8 - q * 40)
                    P(
                        [
                            X,
                            855,
                            X + l * 16,
                            793,
                            X + sin(t + m) * 12 - l * 34,
                            750 - 102 * abs(cos(m)),
                            X + 32 * l,
                            802,
                            X + 22 * l,
                            855,
                        ],
                        "10182bec",
                        None,
                    )
    g = ca.RadialGradient(225, 379, 128, 225, 379, 487)
    for z, col in [(0, "0d133300"), (0.64, "070c251f"), (1, "030921c4")]:
        g.add_color_stop_rgba(z, *rgba(col))
    R(0, 0, 450, 800, g, None)
    if n > cuts[-1] - 19:
        c.set_source_rgba(0.03, 0.04, 0.1, ease((n - cuts[-1] + 19) / 18))
        c.paint()
    arr = np.frombuffer(surf.get_data(), np.uint8).reshape(h, w, 4)
    return cv2.add(arr[:, :, :3], noise(w), dtype=cv2.CV_8U)
