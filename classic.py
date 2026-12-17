"""Run from the checkout root. Scene modules are trusted local Python."""

import hashlib
import argparse, json, re, runpy, subprocess, wave
from pathlib import Path
import cv2, numpy as np
from classic_art import draw
from shot_review import report


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def timeline(rows, takes, length):
    require(len(takes) > 0 and len(rows) > 0, "Missing voice or shots")
    last = 0
    for cue in takes:
        require(
            last <= cue["start"] < cue["end"] <= length + 0.001 and cue["line"].strip(),
            "Overlapping, missing or late dialogue",
        )
        last = cue["end"]
    times = (
        [0]
        + [max(a["end"], b["start"] - 0.09) for a, b in zip(takes, takes[1:])]
        + [length]
    )
    cuts = []
    for i, r, k, x, y, a, b, d, *vertical in rows:
        require(
            len(vertical) <= 1 and np.isfinite(vertical).all(),
            "Use one vertical travel value",
        )
        require(
            isinstance(i, int) and 0 <= i < len(takes) and 0 <= r < 1 and k,
            "Invalid cue index, fraction or scene",
        )
        require(
            0.55 <= min(a, b) <= max(a, b) <= 5 and np.isfinite([x, y, d]).all(),
            "Invalid camera",
        )
        cuts.append(round(30 * (times[i] + r * (times[i + 1] - times[i]))))
    cuts.append(round(30 * length))
    require(
        cuts[0] == 0 and min(np.diff(cuts)) >= 6,
        "Start at zero and leave at least six frames per shot",
    )
    return cuts


def load(slug):
    require(re.fullmatch("[a-z][a-z0-9_-]*", slug), "Use a simple episode slug")
    folder = Path("episodes") / slug
    mod = runpy.run_path(str(folder / "scene.py"))
    takes = json.loads((folder / "takes.json").read_text(encoding="utf8"))
    with wave.open(str(folder / "mix.wav")) as w:
        require(
            w.getnchannels() == 2 and w.getframerate() == 44100,
            "Use 44.1 kHz stereo PCM WAV",
        )
        seconds = w.getnframes() / w.getframerate()
    rows = mod["S"]
    cuts = timeline(rows, takes, seconds)

    def frame(i, width, locked=False):
        return draw(
            i,
            rows,
            cuts,
            mod["paint"],
            width,
            slug == "ghanti",
            mod.get("MOVES"),
            locked,
        )

    out = Path("cache") / slug
    out.mkdir(parents=True, exist_ok=True)
    return folder, out, rows, cuts, frame, takes


def board(out, rows, cuts, frame):
    tiles = []
    for j, (a, b) in enumerate(zip(cuts, cuts[1:])):
        samples = [frame(i, 144) for i in [a, (a + b) // 2, b - 1]]
        tile = np.hstack(samples)
        tile = cv2.copyMakeBorder(
            tile, 25, 0, 0, 0, cv2.BORDER_CONSTANT, value=(23, 18, 15)
        )
        cv2.putText(
            tile,
            f"{j+1:02}  {rows[j][2]}   {a} - {b-1}",
            (6, 18),
            0,
            0.49,
            (153, 221, 255),
            1,
            cv2.LINE_AA,
        )
        tiles.append(tile)
    for i in range(0, len(tiles), 8):
        page = tiles[i : i + 8]
        if len(page) % 2:
            page.append(np.zeros_like(page[0]))
        path = out / f"board-{i//8+1:02}.jpg"
        require(
            cv2.imwrite(
                str(path),
                np.vstack([np.hstack(page[n : n + 2]) for n in range(0, len(page), 2)]),
            ),
            str(path),
        )
        print(path, flush=True)
    (out / "shots.json").write_text(
        json.dumps(
            [
                dict(first=a, endExclusive=b, scene=row[2], cue=row[0])
                for a, b, row in zip(cuts, cuts[1:], rows)
            ],
            indent=2,
        )
    )


def render(folder, out, cuts, frame, proof):
    w = 270 if proof else 720
    h = w * 16 // 9
    name = "proof" if proof else "candidate"
    dst = out / (name + ".mp4")
    tmp = out / (name + ".partial.mp4")
    cmd = (
        f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {w}x{h} -r 30 -i - -i".split()
        + [str(folder / "mix.wav")]
        + "-map 0:v -map 1:a -c:v libx264 -preset veryfast -threads 3 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart".split()
        + [str(tmp)]
    )
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as p:
        for n in range(cuts[-1]):
            p.stdin.write(frame(n, w).tobytes())
    require(p.returncode == 0, "FFmpeg failed")
    report = audit(tmp, cuts, w, h)
    tmp.replace(dst)
    (out / (name + ".json")).write_text(json.dumps(report, indent=2))
    print(dst, report)


def audit(path, cuts, w, h):
    meta = json.loads(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(path)]
        )
    )["streams"]
    require(
        [m["codec_name"] for m in meta] == ["h264", "aac"] and meta[1]["channels"] == 2,
        "Missing H264 or AAC stereo",
    )
    require(
        all(abs(float(m["duration"]) - cuts[-1] / 30) < 0.06 for m in meta),
        "Audio/video drift",
    )
    cap = cv2.VideoCapture(str(path))
    require(abs(cap.get(cv2.CAP_PROP_FPS) - 30) < 0.01, "Frame rate mismatch")
    i = still = flat = 0
    prev = None
    while True:
        ok, im = cap.read()
        if not ok:
            break
        require(im.shape[:2] == (h, w), "Wrong resolution")
        small = cv2.resize(im, (90, 160), interpolation=cv2.INTER_AREA)
        still = (
            still + 1
            if prev is not None and cv2.absdiff(prev, small).mean() < 0.15
            else 0
        )
        flat = flat + 1 if small.std() < 4 else 0
        require(
            still < 18 and flat < 9, f"Possible frozen or empty sequence near frame {i}"
        )
        prev = small
        i += 1
    cap.release()
    require(i == cuts[-1], f"Decoded {i} of {cuts[-1]} frames")
    subprocess.run(
        ["ffmpeg", "-v", "error", "-xerror", "-i", str(path), "-f", "null", "-"],
        check=True,
    )
    return dict(frames=i, seconds=i / 30, shots=len(cuts) - 1, width=w, height=h)


def fingerprint(folder):
    h = hashlib.sha256()
    for path in sorted(
        [
            Path("classic.py"),
            Path("classic_art.py"),
            Path("blocking.py"),
            Path("shot_review.py"),
            Path("film.py"),
            Path("camera.py"),
            *folder.rglob("*"),
        ]
    ):
        if (
            not path.is_file()
            or "__pycache__" in path.parts
            or path.name == "review.md"
        ):
            continue
        h.update(str(path).encode())
        h.update(hashlib.sha256(path.read_bytes()).digest())
    return h.hexdigest()


def produce(slug, mode):
    folder, out, rows, cuts, frame, takes = load(slug)
    key = fingerprint(folder)

    def fresh(step):
        stamp = out / (step + ".sha256")
        require(
            stamp.exists() and stamp.read_text() == key,
            f"New or changed sources. Run python classic.py {slug} {step} and inspect the result.",
        )

    if mode == "board":
        for path in out.glob("board-*.jpg"):
            path.unlink()
        board(out, rows, cuts, frame)
        report(out, rows, cuts, frame)
    else:
        fresh("board")
        if mode == "render":
            fresh("proof")
            issues = report(out, rows, cuts, frame)
            require(
                not issues,
                "Review direction.json and restage the flagged sequences before HD export.",
            )
        render(folder, out, cuts, frame, mode == "proof")
    require(key == fingerprint(folder), "Inputs changed during build")
    (out / (mode + ".sha256")).write_text(key)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("episode")
    p.add_argument("mode", choices=["board", "proof", "render"])
    a = p.parse_args()
    produce(a.episode, a.mode)
