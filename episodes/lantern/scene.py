"""Alternate opening of Ghanti. Example of a new set layer and a custom reaction."""

from classic_art import land, actor, temple, lamp, P, L, O, glow, sin, ease, ink

# Cue, fraction, stage, center x/y, first/last scale, horizontal travel.
S = [
    (0, 0, "approach", 232, 380, 0.84, 1.04, 104),
    (0, 0.53, "sound", 271, 350, 1.25, 1.66, 8),
    (1, 0, "reaction", 145, 429, 1.62, 2.37, -25),
    (2, 0, "evidence", 275, 323, 2.24, 2.88, 0),
]


def paint(k, t, u):
    # Keep the boy and the bell on opposite sides of the frame.
    land(t, 0.5, "temple")
    temple("tower" if k == "approach" else "temple", t, u)
    if k == "reaction":
        actor(
            "n",
            145,
            425,
            1,
            t,
            "doubt" if u < 0.22 else "shock",
            1,
            -0.18 * ease(u * 2),
            "torch",
            u,
        )
    if k == "approach":
        actor("n", 144, 439, 0.84, t, "doubt", 1, -0.09, "", u)
        x = 41 - 110 * ease(u)
        L([x, -100, x, 313], ink, 11)
        lamp(x, 319, t)
        for j in range(14):
            y = 595 + j * 22
            P([x - 113, y, x + 48 + 12 * sin(t + j), y - 26, x - 80, y + 30], "0c1c2f")
    if k == "sound":
        glow(275, 325, 120, "ffda7a42")
        for side in (-1, 1):
            for j in range(2):
                x = 275 + side * (78 + 11 * j + 7 * sin(10 * t))
                L([x, 305, x + side * 7, 323, x, 342], "fae3a4", 2)
