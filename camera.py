"""Portable camera tracks for a 450 x 800 portrait gate. No drawing dependencies."""

from math import sin, cos, pi, log, exp, radians, isfinite
import json, bisect, sys, csv
from pathlib import Path


def smooth(x):
    x = max(0, min(x, 1))
    return x * x * (3 - 2 * x)


def sample(row, u):
    keys = row["keys"]
    i = max(0, min(len(keys) - 2, bisect.bisect_right([p[0] for p in keys], u) - 1))
    a, b = keys[i : i + 2]
    f = (u - a[0]) / (b[0] - a[0])
    v = f * 0.22 + 0.78 * smooth(f)
    x, y, z, r, yaw = [l + (h - l) * v for l, h in zip(a[1:], b[1:])]
    z = exp(log(a[3]) * (1 - v) + log(b[3]) * v)
    return x, y, z, r, yaw


def pose(row, u):
    x, y, z, r, yaw = sample(row, u)
    # Enter from opposite edge of the same sweep. Limit transition to 4 frames.
    n = max(1, round(row["seconds"] * 30) - 1)
    dx = dy = 0
    for edge, d, sign in [("in", u, -1), ("out", 1 - u, 1)]:
        if edge not in row:
            continue
        a = radians(row[edge])
        w = sign * (1 - smooth(d * n / 4))
        dx += w * cos(a)
        dy += w * sin(a)
    return x + dx * 103 / z, y + dy * 103 / z, z, r, yaw, dx, dy


def projected(row, u, pt):
    x, y, z, r, yaw, *_ = pose(row, u)
    a = radians(r)
    px = (pt[0] - x) * z
    py = (pt[1] - y) * z
    return 225 + px * cos(a) - py * sin(a), 400 + px * sin(a) + py * cos(a)


# Presets define a view relative to a supplied target including its fitted scale.
presets = {
    "establish": [(-106, -138, 0.76, 2, -12), (0, 0, 1, 0, 0)],
    "follow": [(0, 0, 1.05, 0, -6), (0, 0, 1.08, 0, 6)],
    "orbit": [(-21, 8, 0.94, -3, -27), (16, -3, 1.12, 2, 28)],
    "reveal": [(0, -65, 0.87, -2, 8), (0, 0, 1.2, 0, 0)],
    "reaction": [(-33, 22, 0.83, 1, 0), (0, 0, 1.17, 0, 0)],
    "pullback": [(0, 0, 1.2, 0, 0), (0, 0, 0.76, 0, 0)],
    "read": [(0, 0, 0.97, 0, 0), (0, 0, 1, 0, 0)],
    "detail": [(35, 19, 0.84, -1, 12), (0, 0, 1.24, 0, 0)],
}


def compile_brief(beats):
    out = []
    for beat in beats:
        b = dict(beat)
        mode = b.pop("move")
        path = b.pop("path")
        keys = []
        if len(path) < 2:
            raise ValueError("provide start and end")
        for i, (x, y, fit) in enumerate(path):
            u = i / (len(path) - 1)
            A, B = presets[mode]
            dx, dy, s, r, a = [v + (w - v) * u for v, w in zip(A, B)]
            keys.append([u, x + dx / fit, y + dy / fit, fit * s, r, a])
        b["keys"] = keys
        b["move"] = mode
        if "out" in (out[-1] if out else {}):
            b["in"] = out[-1]["out"]
        out.append(b)
    validate(out)
    return out


def validate(rows):
    if not rows:
        raise ValueError("empty timeline")
    for i, row in enumerate(rows):
        keys = row["keys"]
        if row["seconds"] < 0.4 or keys[0][0] != 0 or keys[-1][0] != 1:
            raise ValueError(i)
        if any(a[0] >= b[0] for a, b in zip(keys, keys[1:])):
            raise ValueError(i)
        for key in keys:
            if (
                len(key) != 6
                or not all(map(isfinite, key))
                or key[3] <= 0
                or abs(key[5]) > 75
            ):
                raise ValueError((i, key))
        if row.get("in") != (rows[i - 1].get("out") if i else None):
            raise ValueError(("transition mismatch", i))
        for a, b, x, y, margin in row.get("protect", []):
            for j in range(31):
                u = a + (b - a) * j / 30
                X, Y = projected(row, u, (x, y))
                if not (margin < X < 450 - margin and margin < Y < 800 - margin):
                    raise ValueError(("unsafe focus", i, u, X, Y))
    if "out" in rows[-1]:
        raise ValueError("unpaired transition")


def export(rows, dest):
    validate(rows)
    with open(dest, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow("frame shot u x y zoom roll yaw whip_x whip_y".split())
        k = 0
        for j, r in enumerate(rows):
            n = round(r["seconds"] * 30)
            for i in range(n):
                u = i / (n - 1)
                w.writerow([k, j + 1] + [round(v, 5) for v in (u, *pose(r, u))])
                k += 1


if __name__ == "__main__":
    if len(sys.argv) == 3:
        src, dst = map(Path, sys.argv[1:])
        rows = compile_brief(json.loads(src.read_text()))
        dst.write_text(json.dumps(rows, indent=2, ensure_ascii=False))
        export(rows, dst.with_suffix(".csv"))
    else:
        export(json.load(open("episode.json")), "docs/CameraFrames.csv")
