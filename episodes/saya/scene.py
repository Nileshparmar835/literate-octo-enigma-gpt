"""साया. A closed winter room, a coat on a peg and the air nobody could see.

Local scenery, set dressing and blocking for the shared classic renderer.
Everything is drawn on the 450 x 800 stage. World x runs left to right across
the room: door, peg, brazier, cot, diya niche, window, vent.
"""

from classic_art import *

FLOOR = 560  # wall base. Feet of standing actors sit at y = FLOOR + depth.
HOOK = (250, 300)  # the peg. The coat and shawl hang from here.
SIGDI = (335, 612)
WINDOW = (724, 150, 152, 296)  # x, y, w, h of the glass opening
VENT = (768, 56, 64, 54)
NICHE = (505, 318, 70, 74)

# ---- palette -------------------------------------------------------------
PAL = {
    "night": dict(
        ceil=("0b0d1e", "1a1a33"), wall=("1d3558", "27456a", "1b2d4f"),
        dado="2a2a52", floor=("5a3447", "341f36", "1d1630"), beam="3a2638",
        sky=("0a1130", "2a4777", "4a6c9a"), blot="0a102418",
    ),
    "dusk": dict(
        ceil=("1c1a30", "3a2a40"), wall=("53517a", "6b6188", "4a4468"),
        dado="4a3a5c", floor=("8a4a4a", "553540", "35243a"), beam="52364a",
        sky=("3a4a86", "c0627a", "f2a678"), blot="2a183018",
    ),
    "day": dict(
        ceil=("5a3e3a", "8a5e4a"), wall=("e7b57a", "dca26a", "c58a58"),
        dado="9a5c44", floor=("b8744e", "8a5440", "5a3a34"), beam="7a4a3a",
        sky=("7fa8d8", "c9dcec", "fff0cc"), blot="5a2a1a18",
    ),
    "dawn": dict(
        ceil=("2a2a4a", "56446a"), wall=("8e86a8", "b09aa8", "7a6e90"),
        dado="5e4a68", floor=("94566a", "66405a", "3d2a48"), beam="544058",
        sky=("5a6ea8", "d98aa0", "ffd29c"), blot="3a203818",
    ),
}


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def seg(u, a, b):
    """Local 0..1 progress of u between a and b."""
    return ease(clamp((u - a) / (b - a)))


def hexa(h, a):
    return h[:6] + "%02x" % int(clamp(a) * 255)


# ---- generic furniture ---------------------------------------------------
def planks(x, y, w, h, cols, n, vertical=True, edge="1b1124"):
    if vertical:
        R(x, y, w, h, grad(x, y, x + w, y, *cols), edge, 3)
        for i in range(1, n):
            xx = x + i * w / n
            L([xx, y + 2, xx, y + h - 2], "1b112499", 2)
            L([xx + 4, y + 8, xx + 6, y + h * 0.4], "ffffff22", 1.4)
            L([xx - 6, y + h * 0.55, xx - 4, y + h - 10], "00000030", 1.4)
    else:
        R(x, y, w, h, grad(x, y, x, y + h, *cols), edge, 3)
        for i in range(1, n):
            yy = y + i * h / n
            L([x + 2, yy, x + w - 2, yy], "1b112499", 2)


def wall(m):
    p = PAL[m]
    R(-700, -500, 2600, 580, grad(0, -500, 0, 70, *p["ceil"]), None)
    for i in range(-6, 14):
        R(i * 150 - 40, -240, 18, 300, hexa("000000", 0.35), None)
    R(-700, 30, 2600, 38, p["beam"], ink, 3)
    L([-700, 40, 1900, 40], "ffffff20", 2)
    R(-700, 68, 2600, 500, grad(0, 68, 0, FLOOR, *p["wall"]), None)
    for j in range(60):
        x = (j * 173) % 1600 - 380
        y = 90 + (j * 97) % 420
        O(x, y, 26 + (j * 13) % 60, 9 + (j * 7) % 24, p["blot"], None)
    # peeling plaster with brick under it
    for x, y, a in [(640, 300, 1), (-60, 430, 0), (300, 420, 1), (560, 150, 0), (880, 320, 1)]:
        P([x, y, x + 26, y - 18, x + 58, y - 6, x + 72, y + 22, x + 40, y + 46, x + 6, y + 36],
          "a05a44" if a else "8a4a3c", "5a2a2a", 1.5)
        for k in range(3):
            L([x + 8, y + 8 + k * 10, x + 54, y + 4 + k * 11], "5a2a2a99", 1.2)
    # water stains and cracks
    for x in (130, 330, 620, 905):
        R(x, 68, 16, 130 + (x * 7) % 90, grad(x, 68, x, 260, "00000030", "00000000"), None)
    L([470, 70, 483, 150, 462, 210, 480, 290, 470, 360], "20101899", 2)
    L([483, 150, 510, 168, 524, 200], "20101899", 1.5)
    L([60, 300, 82, 350, 66, 410], "20101899", 1.6)
    # dado band and skirting
    R(-700, 512, 2600, FLOOR - 512, p["dado"], None)
    L([-700, 512, 1900, 512], "1b112499", 2.4)
    for i in range(-8, 30):
        L([i * 60, 512, i * 60 + 14, FLOOR], "0000001f", 2)
    R(-700, FLOOR - 4, 2600, 12, "24122e", None)


def floor(m):
    p = PAL[m]
    R(-700, FLOOR + 6, 2600, 800, grad(0, FLOOR, 0, 1100, *p["floor"]), None)
    for i in range(-12, 22):
        L([420 + i * 52, FLOOR + 6, 420 + i * 215, 1200], "1b112455", 2)
    for y in (586, 620, 664, 722, 800, 910, 1040):
        L([-700, y, 1900, y], "1b112444", 2)
    for j in range(40):
        x = (j * 211) % 1500 - 300
        y = 585 + (j * 59) % 330
        O(x, y, 18 + j % 9 * 3, 3, "ffffff0c", None)


def mat():
    P([372, 648, 726, 648, 780, 738, 330, 738], "7c4e4a", ink, 2.4)
    for i in range(14):
        a = i / 13
        L([372 + a * 354, 648, 330 + a * 450, 738], "d3935a88", 3)
    P([372, 648, 726, 648, 780, 738, 330, 738], None, ink, 3)


def trunk(x, y):
    push(x, y)
    R(-52, -62, 104, 62, grad(-52, 0, 52, 0, "264a7a", "4a86bf", "2a4f80"), ink, 3)
    R(-56, -76, 112, 20, grad(-56, 0, 56, 0, "2d5588", "5a9acd", "31588c"), ink, 3)
    for sx in (-34, 34):
        R(sx - 5, -76, 10, 76, "9aa8bb", ink, 1.6)
    R(-8, -52, 16, 16, gold, ink, 2)
    O(0, -44, 3, 3, ink, None)
    pop()


def lota(x, y, a=0, s=1):
    push(x, y, a, s)
    P([-18, 4, -26, -14, -22, -40, -10, -48, -13, -58, -8, -66, 8, -66, 13, -58, 10, -48, 22, -40, 26, -14, 18, 4, 8, 12, -8, 12],
      grad(-26, 0, 26, 0, "6a3a2a", "e0a040", "fff0a0", "d58a30", "7a4a2a"), ink, 2.4)
    L([-14, -48, -4, -52, 4, -52, 14, -48], "fff6b8", 2)
    L([20, -36, 42, -34, 40, -10, 22, -8], ink, 4)
    O(0, 12, 18, 4, "7a4a2a", ink, 2)
    pop()


def clock(x, y, hh=2.17, mm=10):
    O(x, y, 30, 30, "ece0b8", ink, 4)
    O(x, y, 25, 25, "fff6d8", "aa7a40", 1.5)
    for i in range(12):
        a = i * pi / 6
        L([x + 20 * sin(a), y - 20 * cos(a), x + 24 * sin(a), y - 24 * cos(a)], ink, 1.8)
    ah = hh * pi / 6
    am = mm * pi / 30
    L([x, y, x + 14 * sin(ah), y - 14 * cos(ah)], ink, 3.4)
    L([x, y, x + 21 * sin(am), y - 21 * cos(am)], ink, 2.4)
    O(x, y, 3, 3, "b42526", None)


def flame(x, y, size, t, cold=0.0):
    """A diya flame. size 0..1. cold tints the base blue as the air thins."""
    h = 8 + 34 * size
    w = 4 + 6 * size
    sway = 2.4 * sin(t * 9 + x) * (0.4 + size)
    glow(x, y - h * 0.4, 38 + 120 * size, hexa("ffb347", 0.35 + 0.5 * size))
    B([x, y, x - w, y - h * 0.35, x - w * 0.5 + sway * 0.4, y - h * 0.8, x + sway, y - h,
       x + w * 0.5 + sway * 0.4, y - h * 0.8, x + w, y - h * 0.35, x, y],
      "ffcf6a" if cold < 0.5 else "9fc6ff", 1.4,
      grad(x, y, x, y - h, "ff9e2c" if cold < 0.5 else "6a9bff", "ffe28a", "fffbe0"))
    O(x, y - 2, w * 0.55, h * 0.3, hexa("5a9bff", 0.35 + 0.5 * cold), None)


def niche_diya(fl, t, m="night", cold=0.0):
    x, y, w, h = NICHE
    P([x, y + h, x, y + 22, x + 9, y + 8, x + w / 2, y - 6, x + w - 9, y + 8, x + w, y + 22, x + w, y + h],
      grad(x, y, x, y + h, "0e0b18", "2a1822"), ink, 3.6)
    R(x - 8, y + h, w + 16, 10, "a86a46", ink, 3)
    cx = x + w / 2
    L([cx - 14, y + h, cx - 16, y + h - 6], "00000055", 1)
    B([cx - 18, y + h - 2, cx - 16, y + h - 16, cx + 16, y + h - 16, cx + 18, y + h - 2, cx + 8, y + h + 4,
       cx - 8, y + h + 4, cx - 18, y + h - 2], ink, 2.6, grad(cx - 18, 0, cx + 18, 0, "7a3a26", "d98a50", "8a4a30"))
    L([cx + 14, y + h - 12, cx + 24, y + h - 18], ink, 4)
    L([cx, y + h - 14, cx, y + h - 22], ink, 3)
    flame(cx, y + h - 22, fl, t, cold)


def vent(rag, t, m, stuff=1.0):
    """Roshandan above the window. rag 1 = blocked, 0 = open to the sky."""
    x, y, w, h = VENT
    R(x - 8, y - 8, w + 16, h + 16, "5a4a52", ink, 3)
    p = PAL[m]
    sky = grad(x, y, x, y + h, *p["sky"])
    R(x, y, w, h, sky, ink, 2.6)
    if m == "night":
        for k in range(5):
            O(x + 8 + k * 13, y + 10 + (k * 7) % 22, 1.2, 1.2, "fff6c8aa", None)
    for i in range(1, 4):
        R(x + i * w / 4 - 2, y, 4, h, "2c2230", None)
    for k in range(9):
        L([x + 4 + k * 3, y + h - 3, x + 18 + k * 5, y + h - 12 - (k * 5) % 9], "7a5a3a", 2)
    if rag > 0:
        q = rag
        cx = x + w / 2
        for sx in (-1, 0, 1):
            O(cx + sx * 16, y + 28 - 4 * q, 24 * q + 4, 20 * q + 4, "c4463f", ink, 2.6)
        for sx, ln in [(-14, 26), (6, 40), (20, 18)]:
            B([cx + sx, y + h - 6, cx + sx + 3, y + h + ln * 0.4, cx + sx - 3 + 2 * sin(t * 2 + sx),
               y + h + ln * 0.8, cx + sx, y + h + ln], ink, 5.5)
            B([cx + sx, y + h - 6, cx + sx + 3, y + h + ln * 0.4, cx + sx - 3 + 2 * sin(t * 2 + sx),
               y + h + ln * 0.8, cx + sx, y + h + ln], "c4463f", 2.6)


def view(x, y, w, h, m, t):
    """What the window or doorway shows: sky, moon, far roofs."""
    p = PAL[m]
    f.c.save()
    f.c.rectangle(x, y, w, h)
    f.c.clip()
    R(x, y, w, h, grad(x, y, x, y + h, *p["sky"]), None)
    if m == "night":
        glow(x + w * 0.66, y + h * 0.26, 90, "cfe6ff55")
        O(x + w * 0.66, y + h * 0.26, 15, 15, "eaf6ff", None)
        for k in range(9):
            O(x + (k * 37) % w, y + 10 + (k * 29) % 90, 1.3, 1.3, "fff6c8cc", None)
    elif m in ("dawn", "day"):
        glow(x + w * 0.3, y + h * 0.7, 120, "fff2c066")
    for j in range(8):
        hh = 52 + (j * 37) % 52
        R(x + j * w / 7 - 14, y + h - hh, w / 7 + 6, hh + 4, "12182e" if m == "night" else "46304a", None)
        if m == "night" and j % 2:
            R(x + j * w / 7, y + h - hh + 14, 7, 9, "ffb347", None)
    f.c.restore()


def door(op, m, t, bolt=1.0):
    x0, y0, w, h = 10, 124, 140, 436
    R(x0 - 12, y0 - 14, w + 24, h + 18, "3a2230", ink, 4)
    if op > 0.001:
        view(x0, y0, w, h, m, t)
        for k in range(8):
            L([x0 + 8 + k * 18, y0 + h - 130, x0 + 8 + k * 18, y0 + h], ink, 4)
        L([x0, y0 + h - 130, x0 + w, y0 + h - 130], ink, 7)
        R(x0, y0 + h - 8, w, 8, "4a3a4a", None)
    push(x0, y0)
    f.c.transform(ca.Matrix(1 - 0.9 * op, -0.22 * op, 0, 1, 0, 0))
    planks(0, 0, w, h, ("5a2f33", "a65a3a", "6a3439"), 4)
    for yy in (46, h - 70):
        R(0, yy, w, 14, "2a2430", ink, 2)
        for k in range(5):
            O(8 + k * 30, yy + 7, 2.4, 2.4, "9aa0ac", None)
    # the latch is high on the leaf
    R(w - 56, 60, 54, 22, "7a7a8a", ink, 2.4)
    R(w - 62 + 34 * (1 - bolt) * -1 + 0, 65, 44, 12, "c8c8d6", ink, 2)
    O(w - 22 - 34 * (1 - bolt), 71, 7, 7, "e8d068", ink, 2)
    pop()


def rail():
    y = HOOK[1] - 18
    R(120, y, 280, 18, grad(120, 0, 400, 0, "4a2a30", "9a5a3a", "5a3236"), ink, 3)
    for px in (150, 250, 350):
        R(px - 6, y + 8, 12, 14, grad(px - 6, 0, px + 6, 0, "6a3a2a", "c07a48", "6a3a2a"), ink, 2.4)
        O(px, y + 23, 6, 5, "b4693a", ink, 2.4)
    P([140, y + 26, 162, y + 26, 166, y + 68, 136, y + 70], "7a6a3a", ink, 2.4)


def coat(t, sway=0.0, ghost=0.0, stretch=1.0, reach=0.0, fall=0.0, lit=0.0):
    """The coat and white shawl on the peg. ghost 0..1 is the poisoned view of it."""
    x, y = HOOK[0], HOOK[1] + 4
    p1 = seg(fall, 0, 0.28)
    p2 = seg(fall, 0.28, 0.9)
    stretch = stretch * (1 - 0.62 * p2)
    tilt = sway + 0.1 * p1 + 0.2 * p2
    dx = 6 * p1 + 26 * p2
    y_end = FLOOR + 10 - 256 * stretch
    dy = (y_end - y) * p2 * p2
    reach = reach + 1.1 * p2
    push(x + dx, y + dy, tilt)
    f.c.scale(1 + 0.55 * p2, 1)
    st = stretch
    # body
    f.c.save()
    f.c.scale(1, st)
    P([-14, 10, -52, 30, -58, 120, -56, 246, -34, 252, -16, 246, 0, 256, 16, 247, 34, 253, 56, 246,
       60, 120, 52, 30, 14, 10],
      grad(-58, 0, 60, 0, "2a1c2c", "5a3c4a", "2a1c2c"), ink, 3)
    L([0, 52, 0, 250], "140c14", 1.8)
    for k in range(5):
        O(0, 70 + k * 36, 4, 4, gold if lit > 0.4 else "6a5a44", ink, 1)
    R(-46, 168, 34, 10, "3a2838", ink, 1.6)
    R(12, 168, 34, 10, "3a2838", ink, 1.6)
    for k in range(4):
        L([-48 + k * 30, 196, -46 + k * 30, 240], "00000033", 2)
    if ghost > 0:
        L([52, 30, 60, 120, 56, 246], hexa("b8f0ff", 0.55 * ghost), 2.4)
    f.c.restore()
    # sleeves swing outward as the thing reaches
    for sg in (-1, 1):
        push(sg * 52, 30, sg * reach)
        P([0, -2, -sg * 22, 2, -sg * 34, 128 * st, -sg * 12, 138 * st, sg * 2, 70],
          grad(-30, 0, 4, 0, "2a1c2c", "4a3242"), ink, 3)
        if ghost > 0.5:
            O(-sg * 22, 146 * st, 8, 11, hexa("dcd6cc", ghost), ink, 1.8)
            for fi in range(4):
                a = -0.6 + fi * 0.4
                L([-sg * 22, 150 * st, -sg * 22 + 17 * sin(a) * sg * -1, 150 * st + 22 * cos(a) + 8], hexa("dcd6cc", ghost), 2.2)
        pop()
    # the shawl over the peg, a long white drape
    P([-30, -6, -34, -30, -24, -52, -8, -62, 8, -62, 24, -52, 34, -30, 32, -6, 20, 4, 0, 8, -20, 4],
      grad(0, -62, 0, 8, "fff6dc", "efe2c4"), ink, 2.6)
    P([-30, -2, -46, 60, -54, 170 * st, -36, 202 * st, -22, 74, -14, 14], "f6eed6", ink, 2.6)
    P([30, -2, 42, 50, 36, 150 * st, 52, 178 * st, 54, 62, 16, 14], "efe4c8", ink, 2.6)
    L([-47, 70, -52, 168 * st], "c43a3a", 3)
    L([53, 66, 50, 172 * st], "c43a3a", 3)
    for k in range(5):
        L([-54 + k * 4, 170 * st, -56 + k * 4, 186 * st], "c43a3a", 1.6)
    L([-6, -2, -4, 12], "00000028", 2)
    if ghost > 0:
        g = ghost
        glow(0, -30, 90, hexa("a8f0ff", 0.32 * g))
        O(0, -30, 24, 29, hexa("eef2ee", g), hexa("1b1124", g), 2)
        for sx in (-9, 9):
            O(sx, -34, 5.4, 9.5 + 2 * sin(t * 2.2), hexa("0a0610", g), None)
        O(0, -12, 4.5, 8 + 3 * sin(t * 1.7), hexa("0a0610", g), None)
    pop()


def sparrow(x, y, s=1.0, dead=True):
    push(x, y, 2.95 if dead else 0, s)
    O(0, 0, 15, 9.5, "8c6542", ink, 2)
    P([-6, -2, 2, -9, 14, -3, 17, 3, 6, 5], "6a4a34", "5a3e2c", 1.6)
    for k in range(3):
        L([-2 + k * 5, -2, 2 + k * 5, 3], "d6b48a", 1.4)
    O(-14, -3, 7, 6.5, "9a7450", ink, 2)
    P([-20, -3, -27, 0, -20, 1.5], "e0b040", ink, 1.2)
    if dead:
        L([-16, -6, -12, -1], ink, 1.8)
        L([-16, -1, -12, -6], ink, 1.8)
    else:
        O(-15, -4, 1.7, 1.7, ink, None)
    for lx in (-2, 4):
        L([lx, 8, lx + 1, 17], "c8884a", 1.8)
    pop()


def cot_front():
    for x in (392, 676):
        R(x, 520, 22, 126, grad(x, 0, x + 22, 0, "5a2f33", "a55a3a", "6a3439"), ink, 3)
    R(380, 516, 332, 26, grad(0, 516, 0, 542, "b0623e", "7a4430", "5a2f33"), ink, 3)
    for k in range(16):
        O(392 + k * 20, 529, 2.2, 2.2, "e8c888", None)
    L([410, 542, 440, 592, 470, 542, 500, 592, 530, 542, 560, 592, 590, 542, 620, 592, 650, 542, 676, 592],
      "d8b878", 2.6)
    L([410, 592, 440, 542, 470, 592, 500, 542, 530, 592, 560, 542, 590, 592, 620, 542, 650, 592],
      "b89858", 2.2)


def quilt(x0, x1, top):
    cols = ["b8473b", "2e6e7a", "e0a84a", "7a3a6a", "d9d0b8", "3a7a4a"]
    f.c.save()
    f.c.move_to(x0, 526)
    f.c.curve_to(x0 - 2, top + 20, x0 + 30, top, x0 + 90, top - 2)
    f.c.curve_to(x0 + 180, top - 4, x1 - 60, top + 10, x1, 524)
    f.c.close_path()
    f.c.clip_preserve()
    R(x0 - 10, top - 10, x1 - x0 + 20, 140, "b8473b", None)
    n = 0
    for r in range(4):
        for k in range(int((x1 - x0) / 32) + 1):
            R(x0 + k * 32 - 4, top - 6 + r * 20, 32, 20, cols[(r * 3 + k) % 6], "1b112488", 1.2)
            if (r + k) % 3 == 0:
                O(x0 + k * 32 + 12, top + r * 20 + 4, 3, 3, "fff0c4aa", None)
    f.c.restore()
    f.c.move_to(x0, 526)
    f.c.curve_to(x0 - 2, top + 20, x0 + 30, top, x0 + 90, top - 2)
    f.c.curve_to(x0 + 180, top - 4, x1 - 60, top + 10, x1, 524)
    finish(None, ink, 3.2)
    L([x0 + 70, top + 4, x0 + 90, 520], "00000044", 3)
    L([x0 + 150, top + 6, x0 + 170, 522], "00000033", 3)


def sigdi(t, heat=1.0, smoke=1.0):
    x, y = SIGDI
    glow(x, y - 30, 170, hexa("ff6a24", 0.42 * heat))
    P([x - 50, y - 40, x + 50, y - 40, x + 40, y + 8, x - 40, y + 8],
      grad(x - 50, 0, x + 50, 0, "1a1218", "5a4650", "1a1218"), ink, 3)
    O(x, y + 8, 40, 8, "261822", ink, 3)
    O(x, y - 40, 50, 13, "3a2824", ink, 3)
    O(x, y - 41, 43, 9, "7a2418", None)
    for k in range(10):
        cx = x - 36 + k * 8
        cy = y - 41 + 3 * sin(k * 2.1)
        O(cx, cy, 7.5, 4.4, "2a1612", None)
        O(cx, cy, 5.5, 3, hexa("ff8030", 0.55 + 0.45 * sin(t * 3 + k * 1.7) ** 2), None)
    for k in range(5):
        bx = x - 28 + k * 14
        hh = (7 + 6 * sin(t * 7 + k * 2.3) ** 2) * heat
        P([bx - 3, y - 42, bx - 2, y - 42 - hh * 0.6, bx + 1, y - 42 - hh, bx + 3, y - 42 - hh * 0.4, bx + 3, y - 42],
          "a8d8ffcc", None)
    for k in range(4):
        O(x - 30 + k * 20, y - 17, 5, 6.5, "120a12", None)
        O(x - 30 + k * 20, y - 17, 3, 4, hexa("ff6a24", 0.5 * heat), None)
    B([x - 52, y - 38, x - 70, y - 84, x + 70, y - 84, x + 52, y - 38], None, 3.4)
    L([x + 62, y + 2, x + 84, y + 6], "8a8a9a66", 8)
    for j in range(3):
        for k in range(4):
            a = (t * 0.28 + j / 3 + k * 0.02) % 1
            L([x - 14 + 10 * j + 6 * sin(a * 9 + j), y - 56 - a * 170,
               x - 14 + 10 * j + 14 * sin(a * 9 + j + 1), y - 56 - a * 170 - 26],
              hexa("dcdce8", 0.2 * smoke * (1 - a)), 7 * (1 - a * 0.5))


def dim(alpha, lights, tint="050716"):
    """Darken the world, then cut soft holes where light falls."""
    c = f.c
    r, g, b, _ = rgba(tint)
    c.push_group()
    c.set_source_rgba(r, g, b, alpha)
    c.rectangle(-900, -700, 3000, 2200)
    c.fill()
    c.set_operator(ca.OPERATOR_DEST_OUT)
    for x, y, rad, s in lights:
        gr = ca.RadialGradient(x, y, 0, x, y, rad)
        gr.add_color_stop_rgba(0, 0, 0, 0, s)
        gr.add_color_stop_rgba(0.55, 0, 0, 0, s * 0.55)
        gr.add_color_stop_rgba(1, 0, 0, 0, 0)
        c.set_source(gr)
        c.rectangle(x - rad, y - rad, 2 * rad, 2 * rad)
        c.fill()
    c.set_operator(ca.OPERATOR_OVER)
    c.pop_group_to_source()
    c.paint()


def fog(t, y0, a=0.1, n=7, h=10):
    for j in range(n):
        O((j * 131 + t * (6 + j)) % 1000 - 250, y0 + 34 * j, 150 + 9 * j, h, hexa("c8d6f0", a), None)


def window(sash, t, m):
    x, y, w, h = WINDOW
    R(x - 14, y - 14, w + 28, h + 30, "3a2230", ink, 4)
    view(x, y, w, h, m, t)
    hw = w / 2
    for side in (-1, 1):
        push(x if side < 0 else x + w, y)
        f.c.scale(-side, 1)
        f.c.transform(ca.Matrix(1 - 0.9 * sash, -0.1 * sash, 0, 1, 0, 0))
        R(7, 7, hw - 14, h - 14, "dff2ff1c", None)
        for r in range(3):
            for c in range(2):
                pw = (hw - 14 - 4) / 2
                ph = (h - 14 - 8) / 3
                px = 7 + c * (pw + 4)
                py = 7 + r * (ph + 4)
                L([px + 6, py + ph - 8, px + pw * 0.55, py + 8], "ffffff55", 2)
                L([px + 12, py + ph - 8, px + pw * 0.65, py + 18], "ffffff33", 1.4)
        for r in range(1, 3):
            R(5, 7 + r * ((h - 14) / 3) - 3, hw - 10, 6, "9a5a3a", ink, 1.6)
        R(hw - 14, 5, 6, h - 10, "9a5a3a", ink, 1.6)
        R(0, 0, hw, 7, "a65a3a", ink, 2)
        R(0, h - 7, hw, 7, "a65a3a", ink, 2)
        R(0, 0, 7, h, "a65a3a", ink, 2)
        R(hw - 7, 0, 7, h, "a65a3a", ink, 2)
        O(hw - 2, h / 2, 5, 11, "8a8a9a", ink, 2)
        pop()
    R(x - 22, y + h + 14, w + 44, 14, grad(0, y + h + 14, 0, y + h + 28, "c07a48", "7a4430"), ink, 3)


def shatter(p, t):
    if p <= 0:
        return
    cx, cy = 774, 292
    pts = []
    for i in range(12):
        a = i / 12 * 2 * pi
        r = (24 + 13 * ((i * 7) % 3)) * min(1, p * 5)
        pts += [cx + r * cos(a), cy + r * sin(a) * 1.25]
    P(pts, "0a1430aa", "eaf8ff", 2)
    for i in range(10):
        a = i * 0.65 + 0.3
        L([cx, cy, cx + 74 * cos(a) * min(1, p * 6), cy + 90 * sin(a) * min(1, p * 6)], "eaf8ffb0", 1.4)
    for j in range(22):
        ang = j * 2.399
        d = (70 + (j * 37) % 130) * p
        X = cx + cos(ang) * d
        Y = cy + sin(ang) * d * 0.8 + 150 * p * p
        push(X, Y, ang + p * 7)
        P([0, -10, 8, 8, -7, 6], "e8f8ffd0", "ffffff", 1.2)
        pop()


def net(t, gust, x0=716, x1=884):
    for k in range(2):
        a = x0 + k * (x1 - x0) / 2
        b = a + (x1 - x0) / 2
        o1 = (14 + 70 * gust) * sin(t * 3 + k)
        o2 = (10 + 60 * gust) * sin(t * 3.4 + k + 1) - 24 * gust
        P([a, 134, b, 134, b + o2, 422, a + o1, 428], "fff2e038", "ffffff55", 1.4)
        for q in range(1, 5):
            L([a + q * (b - a) / 5, 136, a + q * (b - a) / 5 + (o1 + o2) / 2 * 0.9, 424], "ffffff30", 1.6)
    L([x0 - 8, 134, x1 + 8, 134], "6a4a3a", 5)


def moonbeam(m, a=1.0):
    if m != "night":
        return
    P([724, 150, 876, 150, 1040, 900, 520, 900], grad(800, 150, 780, 900, hexa("cfe6ff", 0.0 + 0.22 * a), hexa("cfe6ff", 0.0)), None)
    P([724, 446, 876, 446, 1040, 900, 520, 900], grad(800, 446, 780, 900, hexa("cfe6ff", 0.18 * a), hexa("cfe6ff", 0.0)), None)


ST0 = dict(brazier=True, hidecoat=False, door=0.0, bolt=1.0, sash=0.0, broken=0.0, rag=1.0, fl=0.75, cold=0.0, heat=1.0,
           smoke=1.0, sparrow=None, coat={}, gust=0.0, lota=True, net=False, clock=True)


def room(m, t, **over):
    s = dict(ST0)
    s.update(over)
    wall(m)
    floor(m)
    mat()
    door(s["door"], m, t, s["bolt"])
    if s["clock"]:
        clock(402, 176)
        L([402, 206, 402, 226], "00000055", 2)
    rail()
    niche_diya(s["fl"], t, m, s["cold"])
    window(s["sash"], t, m)
    shatter(s["broken"], t)
    vent(s["rag"], t, m)
    trunk(92, 612)
    R(530, 612, 0, 0, None, None)
    if s["sparrow"]:
        sx, sy, dead = s["sparrow"]
        sparrow(sx, sy, 1.8, dead)
    if s["lota"]:
        lota(215, 700, -0.1, 1.0)
    if not s["hidecoat"]:
        coat(t, **s["coat"])
    if s["brazier"]:
        sigdi(t, s["heat"], s["smoke"])
    if s["net"]:
        net(t, s["gust"])
    moonbeam(m, 1.0)
    return s


KIT = {"n": ("103545", "15857d", "50cec0"), "b": ("294478", "417fc0", "7dbbea"),
       "d": ("8a8a9a", "e8e8f0", "ffffff"), "m": ("3a2a2a", "6a4a3a", "a07a5a")}


def puppet(who, x, y, s, t, mood="doubt", look=1, tilt=0.0, l=(-51, 165), r=(54, 161), walk=0.0,
           lid=0.0, props=None):
    """The same rig as classic_art.actor, with free hands, a walk and closed eyes.

    who: n narrator, b boy, d doctor, m miner. l and r are hand targets in rig space."""
    kid = who == "b"
    a = sin(t * 7.5) * walk
    moving = walk != 0
    push(x, y - abs(a) * 8 * s, tilt, s)
    if moving:
        for i in (-1, 1):
            h = i * 48 * a
            v = 251 - 26 * max(0, -i * cos(t * 7.5))
            L([i * 14, 164, h * 0.46 + 20, 210, h, v], ink, 7)
            O(h, v, 11, 4, ink)
    if kid:
        O(0, -24, 56, 45, ink)
    person(0, 0, who == "n", t, mood, look, 0.05 * sin(2 * t), True,
           "front" if moving else False, KIT[who])
    if kid or who == "d":
        hair = ink if kid else "cfcfd8"
        for i in range(5):
            O(-41 + i * 20, -42 - 9 * cos(i - 2), 16, 14, hair, ink if not kid else None, 1.4)
    if lid > 0:
        for sx in (-1, 1):
            ex = sx * 16 + (-7 if who == "n" else 7) + look * 3 * sin(2.7 * t)
            O(ex, 4 + 2 * (1 - lid), 8.5, 3 + 5.5 * lid, "d98842", None)
            if lid > 0.6:
                L([ex - 6, 6, ex, 8.5, ex + 6, 6], ink, 2.4)
    for sign, (hx, hy) in [(-1, l), (1, r)]:
        d = hypot(hx - 34 * sign, hy - 78)
        ex = 34 * sign + (hx - 34 * sign) * 0.45 + sign * max(0, 70 - d) * 0.45
        ey = 78 + (hy - 78) * 0.55 + max(0, 66 - d) * 0.3
        pts = [34 * sign, 78, ex, ey, hx, hy]
        L(pts, ink, 7)
        L(pts, "ca7439", 3.6)
        O(hx, hy, 5, 5, "ec984a")
    if props:
        props()
    pop()


def spectacles(x, y, s):
    push(x, y, 0, s)
    for sx in (-1, 1):
        O(sx * 16 - 7, 5, 12, 11, "ffffff22", "5a4a3a", 2.4)
    L([-11, 4, -5, 4], "5a4a3a", 2)
    pop()


def bolster(x, y):
    O(x, y, 52, 24, "ece0c0", ink, 3)
    L([x - 34, y - 6, x + 10, y - 14], "ffffff66", 3)


def sleeper(t, state, mood="doubt", lid=0.0, look=1, drift=0.0):
    """Bhola in the cot. asleep: lying with head on the pillow. up: sitting, quilt over the legs."""
    f.c.save()
    f.c.rectangle(250, 0, 600, 528)
    f.c.clip()
    if state == "asleep":
        bolster(440, 496)
        puppet("n", 444, 462, 0.84, t, mood, look, -1.18 + drift, lid=lid)
    elif state == "up":
        bolster(430, 462)
        puppet("n", 452 + drift * 20, 402, 0.92, t, mood, look, -0.07 + drift * 0.1, lid=lid)
    elif state == "hold":  # head in both hands
        bolster(430, 462)
        puppet("n", 452, 408, 0.92, t, mood, look, 0.1 * sin(t * 3) + drift, l=(-40, 28), r=(46, 26), lid=lid)
    f.c.restore()
    quilt(430 if state != "asleep" else 480, 708, 452)
    cot_front()


def roll(cx, cy, ang):
    push(cx, cy, ang)


# ---- the lane outside -----------------------------------------------------
WIN_X = (560, 150, 104, 134)


def lane(m, t, lit=1.0, rag=True):
    p = PAL[m]
    R(-420, -520, 1900, 1160, grad(0, -520, 0, 620, *p["sky"]), None)
    if m == "night":
        glow(700, 40, 150, "cfe6ff44")
        O(700, 40, 24, 24, "eaf6ff", None)
        for k in range(26):
            O(-300 + (k * 71) % 1400, -120 + (k * 53) % 520, 1.5, 1.5, "fff6c8bb", None)
    else:
        glow(60, 470, 280, "ffd9a066")
    for j in range(11):
        x = -380 + j * 150
        h = 70 + (j * 47) % 80
        R(x, 560 - h, 140, h + 70, "2a2440" if m == "night" else "5a4466", None)
        R(x + 20, 540 - h, 16, 22, "2a2440" if m == "night" else "5a4466", None)
        if m == "night" and j % 3 == 1:
            R(x + 40, 580 - h, 12, 16, "ffb347", None)
    # tree behind the stairs
    L([-170, 640, -166, 300], "2a1c28", 18)
    for k in range(9):
        O(-180 + 36 * sin(k * 1.9), 250 + 28 * k % 120, 62, 38, "1c2a3a", None)
    # the building
    R(200, 340, 590, 290, grad(0, 340, 0, 630, "c9a070", "a07850"), ink, 4)
    for k in range(7):
        L([200, 372 + k * 38, 790, 372 + k * 38], "00000022", 2)
    R(250, 392, 330, 228, "6a6a7c", ink, 4)  # shutter
    for k in range(13):
        L([250, 400 + k * 17, 580, 400 + k * 17], "4a4a5a", 3)
    R(250, 392, 330, 12, "3a3a4a", ink, 2)
    R(236, 348, 360, 38, "2a3a5a", ink, 3)
    title(416, 367, "मास्टर दर्ज़ी", 21, "f2e3b0")
    for k in range(3):
        R(612 + k * 56, 410, 40, 150, ["b8473b", "2e6e7a", "e0a84a"][k], ink, 2.6)
        L([612 + k * 56, 436, 652 + k * 56, 436], "00000044", 2)
    R(200, 110, 590, 236, grad(0, 110, 0, 345, "dcb584", "bd9068"), ink, 4)
    for x, y in [(240, 160), (330, 270), (720, 130), (700, 300)]:
        P([x, y, x + 36, y - 10, x + 60, y + 12, x + 40, y + 36, x + 6, y + 28], "a05a44", "5a2a2a", 1.4)
    R(180, 84, 630, 34, "6a4a3a", ink, 4)
    for k in range(20):
        L([186 + k * 31, 88, 190 + k * 31, 114], "00000033", 2)
    # the room window, warm from inside
    x, y, w, h = WIN_X
    R(x - 12, y - 12, w + 24, h + 24, "3a2230", ink, 4)
    R(x, y, w, h, grad(x, y, x, y + h, "ffcf7a", "e0893c"), ink, 3)
    glow(x + w / 2, y + h * 0.7, 220, hexa("ffb347", 0.45 * lit))
    for r_ in range(2):
        L([x, y + (r_ + 1) * h / 3, x + w, y + (r_ + 1) * h / 3], "6a3a2a", 4)
    L([x + w / 2, y, x + w / 2, y + h], "6a3a2a", 5)
    R(x - 20, y + h + 12, w + 40, 12, "7a4430", ink, 3)
    # the vent with a red rag stuffed in it
    vx, vy = x + 20, y - 78
    R(vx - 6, vy - 6, 76, 62, "5a4a52", ink, 3)
    R(vx, vy, 64, 50, "1a1a2c", ink, 2.4)
    if rag:
        for q in range(3):
            O(vx + 14 + q * 18, vy + 24, 14, 16, "c4463f", ink, 2.4)
        L([vx + 22, vy + 40, vx + 26, vy + 66, vx + 20, vy + 84], "c4463f", 5)
    else:
        for k in range(7):
            L([vx + 4 + k * 5, vy + 46, vx + 18 + k * 6, vy + 34 - (k * 5) % 9], "7a5a3a", 2)
    # the landing, door and stairs
    R(20, 342, 190, 16, "5a3a34", ink, 3.4)
    R(50, 190, 120, 152, "3a2230", ink, 4)
    planks(58, 198, 104, 144, ("5a2f33", "a65a3a", "6a3439"), 3)
    O(146, 270, 5, 5, "e8d068", ink, 2)
    for k in range(5):
        L([26 + k * 40, 342, 26 + k * 40, 296], ink, 5)
    L([22, 296, 208, 296], ink, 7)
    L([22, 296, 208, 296], "9a5a3a", 3.4)
    for k in range(9):
        X = 22 - k * 30
        Y = 358 + k * 31
        R(X - 30, Y, 56, 12, "9a8070", ink, 3)
        R(X - 30, Y + 12, 56, 19, "6a5448", ink, 2.4)
    L([20, 296, -250, 586], ink, 7)
    L([20, 296, -250, 586], "9a5a3a", 3.4)
    # ground
    R(-420, 620, 1900, 400, grad(0, 620, 0, 1000, "7a6a5c", "3a3038"), None)
    for k in range(12):
        L([-420 + k * 160, 650 + (k % 3) * 22, -300 + k * 160, 650 + (k % 3) * 22], "ffffff12", 3)
    O(520, 700, 150, 18, "3a4a7a88" if m == "night" else "5a6a9a77", None)
    # lamp post
    R(960 - 190, 380, 10, 250, "2a2430", ink, 2.4)
    R(760 - 14, 370, 38, 26, "3a3240", ink, 3)
    glow(766, 384, 160, "ffd27a55")
    O(766, 386, 8, 10, "fff0b0", None)


def wisp(x, y, r, a, ph):
    O(x + 10 * sin(ph), y, r, r * 0.55, hexa("c9f0b0", a), None)


def cutaway(t, gas, labels=0.0, shrink=0.0, hot=1.0):
    """Cross-section of the shut room. gas 0..1 fills from the ceiling down."""
    R(-300, -400, 1800, 1500, "0e1626", None)
    for k in range(30):
        O(-260 + (k * 97) % 1500, -300 + (k * 61) % 1300, 1.6, 1.6, "ffffff22", None)
    R(-300, 676, 1800, 600, grad(0, 676, 0, 1276, "3a2a26", "1a1216"), None)
    for k in range(9):
        L([-300, 700 + k * 52, 1500, 690 + k * 52 + 10 * (k % 3)], "00000033", 3)
    R(100, 74, 800, 28, "6a4a3a", ink, 4)
    R(120, 96, 760, 580, "2a1f2e", ink, 5)
    R(160, 136, 680, 490, grad(0, 136, 0, 626, "f4dfae", "d9b684"), ink, 4)
    R(160, 560, 680, 66, "8a5440", ink, 3)
    for k in range(10):
        L([160 + k * 68, 560, 140 + k * 76, 626], "00000030", 2)
    # door, window, vent
    R(176, 300, 56, 260, "7a4a3a", ink, 3)
    R(730, 280, 70, 190, "bfe6ff", ink, 4)
    L([765, 280, 765, 470], ink, 4)
    L([730, 375, 800, 375], ink, 4)
    R(690, 150, 110, 70, "5a4a52", ink, 3)
    R(700, 160, 90, 50, "151a30", ink, 2)
    for q in range(3):
        O(722 + q * 24, 186, 15, 17, "c4463f", ink, 2.4)
    # cot and sleeper
    R(470, 520, 300, 22, "b0623e", ink, 3)
    for X in (480, 750):
        R(X, 542, 18, 18, "7a4430", ink, 2.4)
    P([495, 520, 700, 520, 710, 482, 560, 470, 500, 488], "b8473b", ink, 3)
    puppet("n", 500, 462, 0.5, t, "sad", 1, -1.1, lid=0.9)
    # peg with coat
    R(300, 215, 70, 10, "9a5a3a", ink, 2.4)
    P([312, 226, 360, 226, 356, 330, 316, 330], "2a1c2c", ink, 2.6)
    P([304, 226, 322, 226, 318, 292, 306, 292], "f6eed6", ink, 2)
    # brazier
    P([380, 520, 440, 520, 434, 556, 386, 556], "3a2a30", ink, 3)
    O(410, 520, 30, 8, "7a2418", ink, 2)
    for k in range(6):
        O(392 + k * 7, 520, 4, 2.6, hexa("ff8030", 0.5 + 0.5 * sin(t * 3 + k) ** 2 * hot), None)
    glow(410, 520, 90, hexa("ff6a24", 0.4 * hot))
    # the gas: invisible in life, drawn here only so we can see where it sits
    top = 140
    depth = 90 + 420 * gas
    for j in range(46):
        X = 170 + (j * 83) % 660
        Y = top + (j * 47) % int(max(1, depth))
        wisp(X + 10 * sin(t * 0.8 + j), Y, 70, 0.34 * min(1, gas * 3), t * 0.7 + j)
    R(160, 136, 680, depth * 0.55, hexa("9fd88a", 0.22 * gas), None)
    for k in range(5):
        a = (t * 0.3 + k / 5) % 1
        L([410 + 8 * sin(a * 9 + k), 510 - a * 360, 410 + 12 * sin(a * 9 + k + 1), 480 - a * 360],
          hexa("c9f0b0", 0.45 * (1 - a) * min(1, gas * 4 + 0.2)), 8)
    if labels > 0:
        for (X, Y, msg) in [(690, 112, "बंद रोशनदान"), (690, 252, "बंद खिड़की"), (410, 590, "अँगीठी"), (410, 168, "ज़हरीली गैस")]:
            R(X - 92, Y - 19, 184, 38, hexa("0e1626", 0.85 * labels), None)
            title(X, Y, msg, 24, hexa("ffe9a8", labels))


# ---- the clinic ------------------------------------------------------------
def clinic(t):
    R(-300, -300, 1500, 900, grad(0, -300, 0, 560, "9bc4b4", "7fae9e"), None)
    R(-300, 440, 1500, 60, "4a7a72", ink, 3)
    R(-300, 500, 1500, 400, grad(0, 500, 0, 900, "c8b898", "8a7a68"), None)
    for k in range(-4, 14):
        L([k * 110, 500, k * 150 - 150, 900], "00000022", 2)
    # window with morning light
    R(560, 120, 150, 210, "3a2a2a", ink, 4)
    R(570, 130, 130, 190, grad(0, 130, 0, 320, "bfe6ff", "fff0cc"), ink, 2)
    L([635, 130, 635, 320], ink, 4)
    L([570, 225, 700, 225], ink, 4)
    P([570, 330, 700, 330, 900, 700, 420, 700], grad(630, 330, 640, 700, "fff0c855", "fff0c800"), None)
    # shelf of bottles
    R(60, 150, 260, 14, "7a4a3a", ink, 3)
    for k, c in enumerate(["b8473b", "2e6e7a", "e0a84a", "3a7a4a", "7a3a6a", "d9d0b8"]):
        R(76 + k * 40, 100, 26, 50, c + "dd", ink, 2.4)
        R(82 + k * 40, 90, 14, 12, "ece0c0", ink, 2)
    # poster: a head in profile with a tick
    R(330, 120, 150, 200, "efe6cc", ink, 3.4)
    O(405, 190, 40, 46, "f0b08a", ink, 2.6)
    P([380, 244, 430, 244, 440, 300, 372, 300], "e8e8f0", ink, 2.4)
    title(405, 142, "सेहत", 18, "7a2418")
    # examination couch and desk
    R(-60, 470, 240, 36, "5a7a9a", ink, 3.4)
    for X in (-40, 150):
        R(X, 506, 14, 120, "4a4a5a", ink, 2.4)
    R(450, 470, 300, 18, "9a5a3a", ink, 3.4)
    R(470, 488, 16, 160, "7a4430", ink, 2.4)
    R(710, 488, 16, 160, "7a4430", ink, 2.4)
    R(500, 440, 70, 30, "fff6dc", ink, 2.4)
    L([520, 454, 550, 454], "6a6a7a", 1.6)
    L([590, 468, 640, 440, 660, 470], "3a3a4a", 4)
    O(590, 468, 5, 5, "c8c8d6", ink, 2)


def stool(x, y):
    R(x - 34, y, 68, 12, "9a5a3a", ink, 3)
    for sx in (-26, 0, 26):
        L([x + sx, y + 12, x + sx * 1.3, y + 96], ink, 8)
        L([x + sx, y + 12, x + sx * 1.3, y + 96], "7a4430", 4)


# ---- the mine --------------------------------------------------------------
def cage(x, y, sag, t):
    L([x, y - 90, x, y - 44], ink, 5)
    P([x - 34, y, x - 30, y - 38, x, y - 50, x + 30, y - 38, x + 34, y], "c9a44a33", ink, 3)
    for k in range(-3, 4):
        L([x + k * 10, y, x + k * 10 * 0.9, y - 44 + abs(k) * 2], ink, 2)
    R(x - 36, y, 72, 8, "7a4430", ink, 3)
    L([x - 22, y - 18, x + 22, y - 18], "5a4430", 3)
    if sag < 0.5:
        push(x, y - 30 + 3 * sag, 0.0)
        O(0, 0, 15, 12, "ffd23a", ink, 2.2)
        O(-13, -8, 8, 7, "ffe060", ink, 2)
        P([-20, -8, -27, -5, -20, -3], "e08a30", ink, 1.2)
        O(-14, -9, 1.6, 1.6, ink, None)
        P([4, -3, 14, 2, 8, 8], "e6b422", None)
        pop()
    else:
        push(x + 4, y - 10, 1.5 * min(1, (sag - 0.5) * 3))
        O(0, 0, 15, 12, "ffd23a", ink, 2.2)
        O(-13, -8, 8, 7, "ffe060", ink, 2)
        L([-16, -12, -11, -6], ink, 1.8)
        L([-16, -6, -11, -12], ink, 1.8)
        pop()


def mine(t, sag=0.0):
    R(-300, -300, 1500, 1200, grad(0, -300, 0, 800, "07080f", "1c1424"), None)
    P([60, 640, 60, 220, 120, 120, 390, 70, 660, 120, 720, 220, 720, 640], "0b0912", None)
    for X in (110, 670):
        R(X - 14, 170, 28, 480, "5a3a28", ink, 3)
        L([X - 6, 180, X - 6, 630], "ffffff14", 3)
    R(96, 110, 600, 40, "6a4430", ink, 3.6)
    for k in range(6):
        L([140 + k * 100, 114, 150 + k * 100, 146], "00000044", 2)
    R(0, 640, 780, 100, grad(0, 640, 0, 740, "2a2430", "120e18"), None)
    L([120, 700, 650, 700], "7a7a88", 4)
    L([100, 726, 670, 726], "7a7a88", 4)
    for k in range(13):
        R(110 + k * 44, 692, 12, 40, "4a3226", ink, 1.6)
    for k in range(11):
        O(80 + (k * 97) % 640, 600 + (k * 31) % 100, 14 + k % 4 * 5, 8, "14101a", None)
    glow(430, 420, 330, hexa("ffcf6a", 0.30))
    P([330, 380, 330, 470, 560, 430, 560, 330], grad(330, 400, 560, 400, "fff0b844", "fff0b800"), None)
    cage(560, 418, sag, t)
    L([560, 150, 560, 330], ink, 4)


def miner(t, x=300, y=380, s=1.0):
    puppet("m", x, y, s, t, "doubt", 1, 0.0, l=(-40, 120), r=(60, 20))
    push(x, y - 40 * s, 0, s)
    P([-62, -6, -52, -40, 0, -54, 52, -40, 62, -6, 40, -12, -40, -12], "c9a44a", ink, 3)
    O(0, -10, 14, 10, "fff6c8", ink, 2.4)
    pop()
    glow(x, y - 70 * s, 180, "fff0b844")


import math


def hand(x, y, ang, grip=0.0, scale=1.0):
    push(x, y, ang, scale)
    for k in range(4):
        fx = -7 + k * 4.6
        ln = 17 * (1 - 0.7 * grip) + (k % 2) * 3
        L([fx, -6, fx + (k - 1.5) * 1.6 * (1 - grip), -6 - ln], ink, 6.4)
        L([fx, -6, fx + (k - 1.5) * 1.6 * (1 - grip), -6 - ln], "ec984a", 3.4)
    L([-9, 2, -17 + 4 * grip, -6 - 8 * (1 - grip)], ink, 6.6)
    L([-9, 2, -17 + 4 * grip, -6 - 8 * (1 - grip)], "ec984a", 3.6)
    O(0, 2, 11.5, 12, "ec984a", ink, 2.2)
    pop()


def reach_arm(pts, grip=0.0, w=15, scale=1.0):
    """A teal kurta sleeve running along pts, ending in an open or closing hand."""
    hx, hy = pts[-2], pts[-1]
    px, py = pts[-4], pts[-3]
    d = math.atan2(hy - py, hx - px)
    wx, wy = hx - 13 * math.cos(d) * scale, hy - 13 * math.sin(d) * scale
    body = list(pts[:-2]) + [wx, wy]
    L(body, ink, w + 5)
    L(body, "15857d", w)
    L(body, "ffffff1c", w * 0.35)
    nx, ny = -math.sin(d), math.cos(d)
    L([wx + nx * w * 0.62, wy + ny * w * 0.62, wx - nx * w * 0.62, wy - ny * w * 0.62], ink, 8)
    L([wx + nx * w * 0.62, wy + ny * w * 0.62, wx - nx * w * 0.62, wy - ny * w * 0.62], "f6eed6", 4)
    hand(hx, hy, d + math.pi / 2, grip, scale)


SHOTS = {}


def shot(name, rollf=None, pivot=(400, 400)):
    def reg(fn):
        SHOTS[name] = (fn, rollf, pivot)
        return fn

    return reg


def paint(k, t, u):
    fn, rl, pv = SHOTS[k]
    ang = rl(t, u) if rl else 0.0
    if ang:
        push(pv[0], pv[1], ang)
        f.c.translate(-pv[0], -pv[1])
    fn(t, u)
    if ang:
        pop()


def cot_empty():
    bolster(440, 496)
    quilt(480, 708, 452)
    cot_front()


def night_lights(fl=0.75, heat=1.0, moon=1.0):
    out = [(335, 590, 300 * heat + 40, 0.9 * min(1, heat + 0.1)), (540, 350, 90 + 190 * fl, 0.85 * min(1, fl + 0.25))]
    if moon:
        out.append((800, 300, 280, 0.55 * moon))
    return out


def lit_night(alpha=0.62, **kw):
    dim(alpha, night_lights(**kw), "050716")


def throb(x, y, t, col="e0383899", n=3, base=50, span=90):
    for k in range(n):
        r = base + ((t * 55 + k * span / n) % span)
        a = 1 - (r - base) / span
        f.c.save()
        f.c.arc(x, y, r, 0, 2 * pi)
        r_, g_, b_, _ = rgba(col)
        f.c.set_source_rgba(r_, g_, b_, 0.55 * a)
        f.c.set_line_width(4)
        f.c.stroke()
        f.c.restore()


def swirl(x, y, t, size=120, col="ffffff", a=0.35):
    r_, g_, b_, _ = rgba(col + "ff")
    f.c.save()
    f.c.set_source_rgba(r_, g_, b_, a)
    f.c.set_line_width(3)
    f.c.move_to(x, y)
    for i in range(1, 90):
        ang = i * 0.22 + t * 2.4
        rad = size * i / 90
        f.c.line_to(x + rad * cos(ang), y + rad * sin(ang) * 0.8)
    f.c.stroke()
    f.c.restore()


def dust(x, y, t, u, n=14, spread=90):
    for j in range(n):
        a = j * 2.399
        d = (20 + (j * 31) % spread) * ease(u)
        O(x + cos(a) * d, y - 6 - abs(sin(a)) * d * 0.5 - 24 * u, 9 + j % 4 * 2, 6, hexa("d9cdb8", 0.4 * (1 - u)), None)


# 1 ---------------------------------------------------------------------------
@shot("ext_night")
def _(t, u):
    lane("night", t)
    for j in range(5):
        O((j * 167 + t * 9) % 1300 - 300, 560 + j * 22, 220, 12, "c8d6f018", None)
    dim(0.5, [(610, 215, 260, 0.95), (766, 384, 190, 0.8), (700, 40, 200, 0.2)], "050716")


@shot("hook", lambda t, u: 0.012 * sin(t * 1.3))
def _(t, u):
    room("night", t, sash=0.0, fl=0.62, cold=0.3,
         coat=dict(ghost=0.9, stretch=1.07 + 0.015 * sin(t * 1.5), sway=0.012 * sin(t * 1.1)))
    sleeper(t, "asleep", "shock", lid=0.0, look=-1)
    lit_night(0.62, fl=0.62)


@shot("stairs")
def _(t, u):
    lane("dusk", t, 0.8)
    X = -190 + 205 * ease(u)
    Y = 358 + (22 - X) * 31 / 30
    s = 0.8
    puppet("n", X, Y - 251 * s - 4, s, t, "sad", 1, 0.05, l=(-51, 150), r=(66, 120), walk=0.9,
           props=lambda: (O(78, 170, 26, 22, "d9b46a", ink, 2.6), L([60, 156, 96, 156], "a6783a", 2.4)))
    for j in range(7):
        O(X + 40 + j * 12, Y - 150 - j * 9, 8 + j, 4 + j * 0.4, hexa("e6eefa", 0.35 * (1 - j / 8)), None)
    dim(0.26, [(766, 384, 220, 0.7), (610, 215, 200, 0.5)], "1a1030")


@shot("enter")
def _(t, u):
    room("dusk", t, sash=1.0, door=1.0, fl=0.8)
    cot_empty()
    X = 60 + 120 * ease(u)
    puppet("n", X, 372, 1.0, t, "", 1, 0.03, l=(-60, 150), r=(76, 118), walk=0.5,
           props=lambda: R(60, 150, 0, 0, None, None))
    dim(0.2, [(335, 560, 330, 0.8), (540, 350, 200, 0.7), (60, 380, 220, 0.5)], "1a1030")


# 2 ---------------------------------------------------------------------------
@shot("window_close")
def _(t, u):
    room("dusk", t, sash=1 - seg(u, 0.12, 0.82), fl=0.8)
    cot_empty()
    puppet("n", 668, 352, 1.0, t, "", 1, -0.02, l=(-52, 150), r=(98, 10 + 8 * sin(u * 6)), walk=0)
    dim(0.2, [(335, 560, 330, 0.8), (540, 350, 200, 0.7), (800, 300, 220, 0.4)], "1a1030")


@shot("vent_stuff")
def _(t, u):
    room("dusk", t, sash=0.0, rag=seg(u, 0.2, 0.9), fl=0.8)
    cot_empty()
    e = seg(u, 0.05, 0.6)
    hx = 792 - 8 * (1 - e) + 3 * sin(t * 9) * (1 - e)
    hy = 112 + 70 * (1 - e)
    reach_arm([690, 300, 746, 200, hx, hy], grip=0.7 * e, w=17)
    if u < 0.62:
        O(hx - 6, hy - 18, 13, 11, "c4463f", ink, 2.4)
        L([hx - 14, hy - 12, hx - 20, hy + 6], "c4463f", 5)
    dim(0.2, [(335, 560, 330, 0.8), (540, 350, 200, 0.7), (800, 120, 190, 0.6)], "1a1030")


# 3 ---------------------------------------------------------------------------
@shot("hang_coat")
def _(t, u):
    e = seg(u, 0.1, 0.75)
    room("dusk", t, sash=0.0, hidecoat=True, fl=0.8)
    cot_empty()
    push(0, 0)
    f.c.translate(0, -(1 - e) * 70)
    coat(t, sway=0.05 * (1 - e) * sin(t * 6))
    pop()
    puppet("n", 214, 324, 1.25, t, "", 1, 0.03, l=(-50, 150), r=(24 + 8 * e, -20 - 22 * (1 - e) + 38 * (1 - e)))
    dim(0.22, [(335, 560, 320, 0.8), (540, 350, 200, 0.7)], "1a1030")


@shot("brazier_light")
def _(t, u):
    h = seg(u, 0.25, 0.85)
    room("dusk", t, sash=0.0, heat=h, smoke=h)
    cot_empty()
    puppet("n", 258, 412, 1.0, t, "", 1, 0.32, l=(-50, 150), r=(118, 168))
    mx, my = 258 + 0.95 * 118 - 40, 412 + 0.95 * 168 - 38
    flame(mx + 40, my + 30, 0.28 * (1 - h) + 0.12, t * 1.4, 0)
    dim(0.28 * (1 - h * 0.6), [(335, 600, 120 + 260 * h, 0.4 + 0.5 * h), (540, 350, 200, 0.7)], "1a1030")


@shot("sealed")
def _(t, u):
    room("night", t, sash=0.0, fl=0.7, heat=1.0)
    sleeper(t, "asleep", "doubt", lid=0.95)
    lit_night(0.6, fl=0.7)
    for j in range(5):
        O((j * 211 + t * 10) % 1200 - 200, 640 + j * 26, 200, 8, "c8d6f012", None)


# 4 ---------------------------------------------------------------------------
@shot("eyes_open")
def _(t, u):
    room("night", t, sash=0.0, fl=0.55, cold=0.3,
         coat=dict(ghost=0.4 * seg(u, 0.5, 1), stretch=1.0))
    lid = 1 - seg(u, 0.18, 0.5)
    sleeper(t, "asleep", "shock" if lid < 0.5 else "sad", lid=lid, look=-1)
    lit_night(0.66, fl=0.55)


@shot("corner_reveal", lambda t, u: 0.015 * sin(t * 2))
def _(t, u):
    g = 0.2 + 0.75 * seg(u, 0.1, 0.9)
    room("night", t, sash=0.0, fl=0.5, cold=0.4, coat=dict(ghost=g, stretch=1.0 + 0.06 * g, sway=0.01 * sin(t)))
    sleeper(t, "asleep", "shock", lid=0.0, look=-1)
    lit_night(0.64, fl=0.5)


# 5 ---------------------------------------------------------------------------
@shot("tall_shape", lambda t, u: 0.02 * sin(t * 1.6), (250, 380))
def _(t, u):
    room("night", t, sash=0.0, fl=0.45, cold=0.5,
         coat=dict(ghost=1.0, stretch=1.1 + 0.08 * seg(u, 0, 1) + 0.01 * sin(t * 2), sway=0.012 * sin(t * 1.3)))
    cot_empty()
    lit_night(0.68, fl=0.4, heat=0.8)
    fog(t, 600, 0.12, 6, 12)


@shot("fear_face")
def _(t, u):
    room("night", t, sash=0.0, fl=0.4, cold=0.5, coat=dict(ghost=1.0, stretch=1.14))
    sleeper(t, "up", "shock", lid=0.0, look=-1, drift=0.0)
    lit_night(0.66, fl=0.4, heat=0.8)


# 6 ---------------------------------------------------------------------------
@shot("headache", lambda t, u: 0.04 * sin(t * 3.0), (450, 410))
def _(t, u):
    room("night", t, sash=0.0, fl=0.4, cold=0.6, coat=dict(ghost=0.5, stretch=1.1))
    sleeper(t, "hold", "sad", lid=0.15, look=0)
    lit_night(0.66, fl=0.4)
    throb(452, 400, t)


@shot("flame_dim")
def _(t, u):
    room("night", t, sash=0.0, fl=0.95 - 0.7 * ease(u), cold=ease(u), coat=dict(ghost=0.3))
    cot_empty()
    lit_night(0.62, fl=0.95 - 0.7 * ease(u))


# 7 ---------------------------------------------------------------------------
@shot("morning_door")
def _(t, u):
    room("dawn", t, sash=0.0, door=1.0, fl=0.3, heat=0.4, smoke=0.4)
    sleeper(t, "hold", "sad", lid=0.3, look=0)
    puppet("b", 92, 392, 1.0, t, "sad", 1, 0.02, l=(-50, 150), r=(76, 100 + 4 * sin(t * 3)))
    dim(0.14, [(335, 560, 330, 0.7), (60, 380, 260, 0.6)], "2a2040")


@shot("chhotu_close")
def _(t, u):
    room("dawn", t, sash=0.0, door=1.0, fl=0.3, heat=0.4)
    cot_empty()
    puppet("b", 142, 372, 1.25, t, "sad", 1, 0.03, l=(-50, 150), r=(88, 46 + 20 * sin(t * 2)))
    dim(0.14, [(335, 560, 330, 0.7), (60, 380, 260, 0.6)], "2a2040")


# 8 ---------------------------------------------------------------------------
@shot("legend", lambda t, u: 0.01 * sin(t * 5), (250, 380))
def _(t, u):
    room("night", t, sash=0.0, fl=0.5, cold=0.5, coat=dict(ghost=1.0, stretch=1.1, sway=0.01 * sin(t)))
    cot_empty()
    dim(0.6, [(250, 400, 240, 0.8)], "4a2e10")
    fog(t, 560, 0.16, 5, 14)
    f.c.save()
    f.c.rectangle(-900, -700, 3000, 2200)
    f.c.set_source_rgba(0.55, 0.38, 0.18, 0.28)
    f.c.set_operator(ca.OPERATOR_OVER)
    f.c.fill()
    f.c.restore()
    for j in range(8):
        X = (j * 197 + t * 140) % 900 - 100
        L([X, 60, X + 4, 700], "ffffff0c", 2)


@shot("chhotu_sad")
def _(t, u):
    room("dawn", t, sash=0.0, door=1.0, fl=0.3, heat=0.4)
    cot_empty()
    puppet("b", 118, 392, 1.0, t, "sad", 1, 0.03, l=(-50, 150), r=(70, 96))
    puppet("n", 362, 392, 1.0, t, "shock", -1, -0.02, l=(-40, 40), r=(52, 150))
    dim(0.14, [(335, 560, 330, 0.7), (60, 380, 260, 0.6)], "2a2040")


# 9 ---------------------------------------------------------------------------
@shot("sparrow_close")
def _(t, u):
    room("dawn", t, sash=0.0, fl=0.2, heat=0.3, sparrow=(768, 592, True))
    cot_empty()
    for j in range(5):
        L([760 + j * 7, 590 + j * 2, 770 + j * 9 + 4 * sin(t + j), 580 + j * 7], "8c6542", 2.4)
    dim(0.2, [(800, 520, 260, 0.9), (335, 600, 220, 0.4)], "2a2040")


@shot("sparrow_wide")
def _(t, u):
    room("dawn", t, sash=0.0, fl=0.2, heat=0.3, sparrow=(768, 592, True))
    cot_empty()
    puppet("n", 640, 376, 1.0, t, "shock", 1, 0.36, l=(-50, 150), r=(120, 174 + 6 * sin(t * 2)))
    dim(0.18, [(800, 520, 280, 0.9), (335, 600, 220, 0.4)], "2a2040")


# 10 --------------------------------------------------------------------------
@shot("flame_gutter")
def _(t, u):
    gut = 0.42 + 0.14 * sin(t * 6) - 0.34 * seg(u, 0.35, 0.95)
    room("night", t, sash=0.0, fl=max(0.05, gut), cold=0.9, coat=dict(ghost=0.5, stretch=1.08))
    cot_empty()
    lit_night(0.68, fl=max(0.05, gut))


@shot("heavy_eyes", lambda t, u: 0.025 * sin(t * 1.7), (450, 430))
def _(t, u):
    room("night", t, sash=0.0, fl=0.2, cold=0.9, coat=dict(ghost=0.55, stretch=1.1))
    sleeper(t, "asleep", "sad", lid=0.55 + 0.35 * seg(u, 0, 1) + 0.2 * sin(t * 4) * 0.2, look=-1)
    lit_night(0.68, fl=0.2)


# 11 --------------------------------------------------------------------------
@shot("third_night")
def _(t, u):
    room("night", t, sash=0.0, fl=0.4, cold=0.5, coat=dict(ghost=0.35), clock=True)
    cot_empty()
    for k in range(3):
        p_ = seg(u, 0.05 + k * 0.2, 0.2 + k * 0.2)
        L([300 + k * 22, 190, 300 + k * 22 + 3, 190 + 72 * p_], "f4f4f0", 7)
        L([300 + k * 22 - 3, 190, 300 + k * 22, 190 + 68 * p_], "ffffff77", 2.4)
    lit_night(0.62, fl=0.4)


@shot("resolve")
def _(t, u):
    room("night", t, sash=0.0, fl=0.4, cold=0.5, coat=dict(ghost=0.9, stretch=1.1))
    sleeper(t, "up", "doubt", lid=0.0, look=-1, drift=-0.02)
    lit_night(0.64, fl=0.4)


# 12 --------------------------------------------------------------------------
@shot("approach", lambda t, u: 0.07 * sin(t * 1.4) + 0.03 * u, (300, 420))
def _(t, u):
    room("night", t, sash=0.0, fl=0.3, cold=0.7,
         coat=dict(ghost=1.0, stretch=1.08 + 0.16 * ease(u), reach=0.55 * seg(u, 0.25, 1), sway=0.02 * sin(t * 3)))
    cot_empty()
    lit_night(0.7, fl=0.3, heat=0.7)
    swirl(300, 640, t, 260, "ffffff", 0.22 * seg(u, 0.2, 1))


@shot("dizzy_face", lambda t, u: 0.09 * sin(t * 2.2), (452, 410))
def _(t, u):
    room("night", t, sash=0.0, fl=0.3, cold=0.7, coat=dict(ghost=1.0, stretch=1.2, reach=0.5))
    sleeper(t, "up", "shock", lid=0.0, look=-1, drift=0.05 * sin(t * 2))
    lit_night(0.66, fl=0.3, heat=0.7)
    swirl(452, 402, t, 90, "ffe9a8", 0.55)
    throb(452, 400, t, "ff6a4a99")


# 13 --------------------------------------------------------------------------
@shot("crawl", lambda t, u: 0.04 * sin(t * 2.2), (250, 600))
def _(t, u):
    room("night", t, sash=0.0, fl=0.3, cold=0.7, coat=dict(ghost=1.0, stretch=1.2, reach=0.5))
    cot_empty()
    X = 470 - 300 * ease(u)
    puppet("n", X, 626, 0.8, t, "shock", -1, -1.38, l=(-30, -64), r=(36, -66), walk=0.55)
    lit_night(0.68, fl=0.3, heat=0.7)


@shot("latch_high", lambda t, u: 0.025 * sin(t * 2.4), (100, 300))
def _(t, u):
    room("night", t, sash=0.0, fl=0.3, cold=0.7, coat=dict(ghost=0.0), door=0.0)
    hy = 440 - 100 * seg(u, 0, 0.85) + 5 * sin(t * 9)
    reach_arm([230, 760, 168, 600, 124, hy], grip=0.0, w=17)
    L([120, 190, 120, 290], "ffe9a844", 16)
    O(118, 186, 20, 20, "ffe9a822", None)
    lit_night(0.66, fl=0.3, heat=0.7)


# 14 --------------------------------------------------------------------------
@shot("lota_grab")
def _(t, u):
    room("night", t, sash=0.0, fl=0.3, cold=0.7, coat=dict(ghost=0.0), lota=True)
    e = seg(u, 0.1, 0.62)
    hx = 330 - 98 * e
    hy = 612 + 38 * e
    reach_arm([470, 430, 400, 560, hx, hy], grip=seg(u, 0.55, 0.85), w=19, scale=1.15)
    dim(0.66, [(215, 700, 230, 0.95), (335, 600, 200, 0.5)], "050716")


@shot("throw")
def _(t, u):
    e = seg(u, 0.3, 0.92)
    room("night", t, sash=0.0, fl=0.3, cold=0.7, coat=dict(ghost=1.0, stretch=1.22, reach=0.6), lota=False)
    cot_empty()
    wind = seg(u, 0.0, 0.3)
    swing = seg(u, 0.3, 0.45)
    puppet("n", 340, 380, 1.0, t, "shock", 1, -0.14 + 0.42 * swing,
           l=(-50, 150), r=(66 - 30 * wind + 70 * swing, -44 + 138 * wind - 190 * swing))
    if u > 0.3:
        px = 410 + 365 * e
        py = 330 - 230 * sin(pi * e) + 36 * e
        for j in range(6):
            qe = max(0, e - j * 0.022)
            O(410 + 365 * qe, 330 - 230 * sin(pi * qe) + 36 * qe, 7, 4.5, hexa("fff0a0", 0.35 * (1 - j / 6)), None)
        lota(px, py, 11 * e, 1.05)
    lit_night(0.6, fl=0.3, heat=0.7, moon=1.2)


# 15 --------------------------------------------------------------------------
@shot("smash")
def _(t, u):
    p_ = seg(u, 0.12, 0.95)
    f.c.save()
    f.c.translate(5 * sin(t * 70) * exp(-8 * u), 3 * cos(t * 60) * exp(-8 * u))
    room("night", t, sash=0.0, broken=p_, fl=0.5 + 0.4 * p_, cold=0.6 * (1 - p_), coat=dict(ghost=1.0 - 0.4 * p_, stretch=1.22),
         lota=False, net=True, gust=seg(u, 0.1, 0.8))
    cot_empty()
    if u < 0.14:
        lota(774 - 120 * (0.14 - u) / 0.14 * 4, 292 + 30 * (0.14 - u) * 4, 9, 0.8)
    f.c.restore()
    lit_night(0.62, fl=0.6, moon=1.4)
    if u < 0.2:
        f.c.set_source_rgba(1, 1, 1, 0.5 * (1 - u / 0.2))
        f.c.rectangle(-900, -700, 3000, 2200)
        f.c.fill()


@shot("air_rush", lambda t, u: 0.012 * sin(t * 8), (430, 420))
def _(t, u):
    room("night", t, sash=0.0, broken=1.0, fl=1.0 - 0.1 * sin(t * 9) ** 2, cold=0.0,
         coat=dict(ghost=0.7 * (1 - seg(u, 0.4, 1)), stretch=1.14, reach=0.9, sway=0.05 * sin(t * 6)),
         lota=False, net=True, gust=1.0, heat=1.0)
    sleeper(t, "up", "shock", lid=0.0, look=1, drift=0.02)
    lit_night(0.55, fl=1.0, moon=1.4)


# 16 --------------------------------------------------------------------------
@shot("figure_falls", lambda t, u: 0.015 * sin(t * 7) * (1 - u), (270, 400))
def _(t, u):
    room("night", t, sash=0.0, broken=1.0, fl=1.0, coat=dict(ghost=0.35 * (1 - u), stretch=1.1, fall=seg(u, 0.1, 0.95)),
         lota=False, net=True, gust=0.6)
    cot_empty()
    puppet("n", 424, 392, 1.0, t, "shock", -1, 0.02, l=(-40, 130), r=(40, 130))
    lit_night(0.55, fl=1.0, moon=1.5)


@shot("coat_on_floor")
def _(t, u):
    room("night", t, sash=0.0, broken=1.0, fl=1.0, coat=dict(ghost=0.0, fall=1.0), lota=False, net=True, gust=0.3)
    cot_empty()
    dust(296, 580, t, u)
    lit_night(0.5, fl=1.0, moon=1.5)


# 17 --------------------------------------------------------------------------
@shot("reveal_wide")
def _(t, u):
    room("dawn", t, sash=0.0, broken=1.0, fl=0.4, coat=dict(fall=1.0), lota=False, net=True, gust=0.2)
    cot_empty()
    puppet("n", 470, 394, 1.0, t, "smile", -1, 0.02, l=(-30, 130), r=(40, 150))
    dim(0.14, [(335, 560, 330, 0.7), (800, 300, 260, 0.8)], "2a2040")


@shot("compare")
def _(t, u):
    wipe = 150 + 220 * ease(u)
    f.c.save()
    f.c.rectangle(-900, -700, wipe + 900, 2200)
    f.c.clip()
    room("night", t, sash=0.0, fl=0.3, cold=0.8, coat=dict(ghost=1.0, stretch=1.22, reach=0.5))
    cot_empty()
    lit_night(0.7, fl=0.3, heat=0.7)
    f.c.restore()
    f.c.save()
    f.c.rectangle(wipe, -700, 3000, 2200)
    f.c.clip()
    room("dawn", t, sash=0.0, broken=1.0, fl=0.4, coat=dict(), lota=False, net=True, gust=0.2)
    cot_empty()
    dim(0.12, [(800, 300, 260, 0.8)], "2a2040")
    f.c.restore()
    L([wipe, -300, wipe, 900], "fff4cc", 4)
    L([wipe, -300, wipe, 900], "fff4cc44", 14)


# 18 --------------------------------------------------------------------------
@shot("doctor_say")
def _(t, u):
    clinic(t)
    puppet("n", 300, 410, 1.0, t, "sad", 1, -0.03, l=(-46, 44), r=(50, 152))
    puppet("d", 540, 398, 1.05, t, "nod", -1, 0.02, l=(-50, 150), r=(-80, 70 + 14 * sin(t * 3)))
    spectacles(540, 398, 1.05)
    dim(0.06, [(640, 220, 300, 0.4)], "2a2040")


@shot("cutaway_a")
def _(t, u):
    cutaway(t, gas=seg(u, 0.0, 0.95), labels=seg(u, 0.25, 0.6))


# 19 --------------------------------------------------------------------------
@shot("no_smell")
def _(t, u):
    room("day", t, sash=0.0, broken=1.0, fl=0.3, coat=dict(), lota=False, net=True, gust=0.1, brazier=False)
    cot_empty()
    puppet("n", 300, 380, 1.1, t, "sad", 1, -0.05 + 0.05 * sin(t * 5))
    for k in range(3):
        L([352 + k * 8, 392 - k * 6, 366 + k * 8, 396 - k * 6], "fff0c8cc", 2.4)
    for j in range(7):
        a = (t * 0.6 + j / 7) % 1
        O(350 + 70 * a + 6 * sin(t * 3 + j), 390 - 20 * a, 14 * (1 - a * 0.5), 6, hexa("c9f0b0", 0.4 * (1 - a) * (1 - u)), None)


@shot("blur_vision", lambda t, u: 0.03 * sin(t * 2.5), (250, 420))
def _(t, u):
    room("night", t, sash=0.0, fl=0.3, cold=0.7, hidecoat=True)
    cot_empty()
    for k, (dx, al) in enumerate([(-14, 0.35), (14, 0.35), (0, 1.0)]):
        f.c.save()
        f.c.translate(dx * (0.5 + 0.5 * sin(t * 3 + k)) * (1.4 - 0.4 * u), 0)
        f.c.push_group()
        coat(t, ghost=0.4 * al, stretch=1.0 + 0.05 * k)
        f.c.pop_group_to_source()
        f.c.paint_with_alpha(al)
        f.c.restore()
    lit_night(0.68, fl=0.3, heat=0.7)
    throb(250, 420, t, "ffffff1e", 2, 120, 150)


# 20 --------------------------------------------------------------------------
@shot("mine_cage")
def _(t, u):
    mine(t, sag=seg(u, 0.2, 0.9))
    miner(t, 362, 420, 0.95)


@shot("sparrow_link")
def _(t, u):
    room("dawn", t, sash=0.0, fl=0.2, heat=0.3, sparrow=(768, 592, True))
    cot_empty()
    for j in range(8):
        a = (t * 0.2 + j / 8) % 1
        O(700 + 160 * a, 440 + 150 * sin(a * 6 + j), 2, 2, "fff0c8aa", None)
    dim(0.2, [(800, 520, 260, 0.9), (335, 600, 220, 0.4)], "2a2040")


# 21 --------------------------------------------------------------------------
@shot("window_open")
def _(t, u):
    room("day", t, sash=1.0, broken=1.0, rag=0.0, fl=0.1, lota=False, net=True, gust=0.3, brazier=False)
    cot_empty()
    puppet("n", 640, 380, 1.0, t, "sad", 1, 0.03, l=(-50, 150), r=(70, 150))
    puppet("b", 760, 400, 0.9, t, "sad", -1, -0.03, l=(-50, 150), r=(60, 150))
    dim(0.05, [(800, 300, 340, 0.6)], "4a3a20")


@shot("aunt_peg")
def _(t, u):
    room("day", t, sash=1.0, broken=1.0, rag=0.0, fl=0.1, lota=False, net=True, gust=0.3, brazier=False)
    cot_empty()
    for j in range(16):
        a = (t * 0.12 + j / 16) % 1
        O(120 + 600 * a, 250 + (j * 53) % 300 + 24 * sin(t + j), 2.2, 2.2, "fff6d8bb", None)
    dim(0.04, [(800, 300, 340, 0.6)], "4a3a20")


# 22 --------------------------------------------------------------------------
@shot("final_wide")
def _(t, u):
    room("day", t, sash=1.0, broken=1.0, rag=0.0, fl=0.1, lota=False, net=True, gust=0.25, brazier=False)
    sleeper(t, "up", "smile", lid=0.0, look=1, drift=0.0)
    dim(0.04, [(800, 300, 360, 0.6)], "4a3a20")


@shot("final_ext")
def _(t, u):
    lane("dawn", t, 0.5, rag=False)
    x, y, w, h = WIN_X
    hop = 9 * abs(sin(t * 5)) if int(t * 1.2) % 2 else 0
    sparrow(x + 40, y + h - 18 - hop, 1.9, False)
    dim(0.02, [(610, 220, 300, 0.4)], "4a3a20")


# cue, fraction, scene, camera x, y, zoom start, zoom end, travel, vertical travel
S = [
    (0, 0.00, "ext_night", 440, 300, 0.78, 1.02, -50),
    (0, 0.55, "hook", 330, 400, 1.0, 1.28, -20),
    (1, 0.00, "stairs", 40, 420, 0.95, 1.18, 130, -90),
    (1, 0.52, "enter", 220, 400, 0.95, 0.78, 140),
    (2, 0.00, "window_close", 740, 330, 1.25, 1.55, 20),
    (2, 0.50, "vent_stuff", 790, 130, 2.0, 2.6, -20),
    (3, 0.00, "hang_coat", 262, 340, 1.1, 1.45, 20),
    (3, 0.48, "brazier_light", 300, 500, 1.4, 1.75, 40),
    (3, 0.80, "sealed", 440, 400, 0.78, 0.9, 20),
    (4, 0.00, "eyes_open", 452, 470, 2.2, 2.7, 0),
    (4, 0.52, "corner_reveal", 380, 400, 1.2, 1.05, -150),
    (5, 0.00, "tall_shape", 250, 370, 1.15, 1.8, 0),
    (5, 0.58, "fear_face", 450, 430, 1.9, 2.4, 0),
    (6, 0.00, "headache", 452, 420, 2.1, 2.6, 0),
    (6, 0.55, "flame_dim", 540, 360, 2.4, 3.0, 0),
    (7, 0.00, "morning_door", 260, 410, 0.85, 1.05, 60),
    (7, 0.52, "chhotu_close", 170, 400, 1.9, 2.3, 30),
    (8, 0.00, "legend", 250, 400, 1.2, 1.7, 0),
    (8, 0.55, "chhotu_sad", 240, 410, 0.9, 1.15, 40),
    (9, 0.00, "sparrow_close", 770, 560, 3.4, 2.7, 0, -120),
    (9, 0.55, "sparrow_wide", 700, 470, 1.15, 1.4, -30),
    (10, 0.00, "flame_gutter", 540, 360, 2.6, 3.2, 0),
    (10, 0.55, "heavy_eyes", 452, 440, 2.0, 2.4, 0),
    (11, 0.00, "third_night", 400, 270, 2.2, 1.7, 50, 140),
    (11, 0.52, "resolve", 440, 430, 1.4, 1.9, -20),
    (12, 0.00, "approach", 330, 400, 1.0, 1.7, -70, -60),
    (12, 0.52, "dizzy_face", 452, 410, 2.3, 2.8, 0),
    (13, 0.00, "crawl", 330, 580, 1.15, 1.45, -190),
    (13, 0.55, "latch_high", 120, 400, 1.6, 1.4, 0, -150),
    (14, 0.00, "lota_grab", 255, 680, 2.4, 2.9, 20),
    (14, 0.55, "throw", 510, 400, 0.86, 0.8, 20),
    (15, 0.00, "smash", 790, 300, 1.5, 1.25, 0),
    (15, 0.50, "air_rush", 440, 420, 0.9, 1.1, -30),
    (16, 0.00, "figure_falls", 270, 420, 1.15, 1.0, 40),
    (16, 0.58, "coat_on_floor", 290, 520, 1.55, 1.3, 20),
    (17, 0.00, "reveal_wide", 300, 440, 1.0, 1.3, 20),
    (17, 0.50, "compare", 250, 400, 1.05, 1.15, 0),
    (18, 0.00, "doctor_say", 420, 410, 1.0, 1.3, 20),
    (18, 0.50, "cutaway_a", 440, 400, 0.85, 0.85, 230),
    (19, 0.00, "no_smell", 320, 400, 2.0, 2.5, 40),
    (19, 0.50, "blur_vision", 250, 420, 1.3, 1.85, 0),
    (20, 0.00, "mine_cage", 445, 400, 1.1, 1.3, 30),
    (20, 0.52, "sparrow_link", 700, 520, 1.7, 1.2, -70, -30),
    (21, 0.00, "window_open", 650, 390, 1.3, 1.55, 40),
    (21, 0.52, "aunt_peg", 250, 380, 1.0, 1.65, 0),
    (22, 0.00, "final_wide", 440, 420, 1.35, 0.78, 0),
    (22, 0.55, "final_ext", 600, 260, 1.0, 1.9, -30, 40),
]
