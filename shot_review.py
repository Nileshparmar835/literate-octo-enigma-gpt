"""Check what moves when the camera is held still. No semantic model needed."""

import cv2, numpy as np
import json


def inspect(rows, cuts, frame):
    notes = []
    for j, (a, b, row) in enumerate(zip(cuts, cuts[1:], rows)):
        i, r, k, x, y, z, Z, dx, *dy = row
        span = (
            ((abs(dx) / 450) ** 2 + ((dy or [0])[0] / 800) ** 2) ** 0.5 * (z + Z) * 0.5
        )
        scale = abs(Z / z - 1)
        # Ignore first/last frames and fade. Sample the same viewport each time.
        times = np.linspace(a + 1, max(a + 2, min(b - 2, cuts[-1] - 20)), 5, dtype=int)
        samples = [
            cv2.cvtColor(frame(int(t), 126, True), cv2.COLOR_BGR2GRAY) for t in times
        ]
        delta = np.ptp(np.stack(samples), axis=0)
        active = float(np.mean(delta > 24))
        detail = float(np.mean(cv2.Canny(samples[2], 40, 100) > 0))
        notes.append(
            dict(
                shot=j + 1,
                key=k,
                seconds=round((b - a) / 30, 2),
                travel=round(span, 4),
                zoom=round(scale, 4),
                active=round(active, 4),
                edges=round(detail, 4),
            )
        )
    return notes


def problems(rows):
    n = len(rows)
    if n < 4:
        return []
    issues = []
    for key, predicate, limit, msg in [
        (
            "action",
            lambda s: s["active"] < 0.006,
            0.5,
            "Almost no visible action with camera locked. Animate the physical event or reaction.",
        ),
        (
            "framing",
            lambda s: s["travel"] < 0.04,
            0.7,
            "Repeated centered shots. Follow a subject or reveal a new point of interest.",
        ),
        (
            "detail",
            lambda s: s["edges"] < 0.014,
            0.6,
            "Sparse frames. Inspect foreground, light, props and background depth.",
        ),
        (
            "pace",
            lambda s: s["seconds"] > 3.5,
            0.5,
            "Repeated long shots. Check for an insert or a reaction at the change of information.",
        ),
    ]:
        ids = [s["shot"] for s in rows if predicate(s)]
        if len(ids) / n >= limit:
            issues.append(dict(check=key, shots=ids, fix=msg))
    return issues


def report(out, rows, cuts, frame):
    data = inspect(rows, cuts, frame)
    issues = problems(data)
    path = out / "direction.json"
    path.write_text(json.dumps(dict(shots=data, issues=issues), indent=2))
    print(path, issues or "No repeated pattern detected")
    return issues
