"""Validate the bundled upstream tree, then assemble both networks offline."""

import hashlib, os, tempfile
from pathlib import Path

BASE = Path(__file__).resolve().parent
ROOT = BASE / "models"
REV = "81cd45dc1250ea12fbcc5db886b9ad28f18b4e8f"
FILES = {
    line.split()[1]: line.split()[0]
    for line in (BASE / "model-hashes.txt").read_text().splitlines()
}
JOINED = {
    "vector_estimator": "883ac868ea0275ef0e991524dc64f16b3c0376efd7c320af6b53f5b780d7c61c",
    "vocoder": "085de76dd8e8d5836d6ca66826601f615939218f90e519f70ee8a36ed2a4c4ba",
}


def digest(p, git=False):
    h = (
        hashlib.sha1(b"blob " + str(p.stat().st_size).encode() + b"\0")
        if git
        else hashlib.sha256()
    )
    with p.open("rb") as f:
        while b := f.read(1024 * 1024):
            h.update(b)
    return h.hexdigest()


def prepare():
    for file, h in FILES.items():
        p = ROOT / file
        if not p.is_file() or digest(p, True) != h:
            raise ValueError(
                f"Missing or damaged model file {file}. Restore from the repository."
            )
    for network, want in JOINED.items():
        out = ROOT / "onnx" / (network + ".onnx")
        if out.exists() and digest(out) == want:
            continue
        parts = sorted(
            f for f in FILES if f.startswith("onnx/" + network + ".onnx.part-")
        )
        with tempfile.NamedTemporaryFile(
            dir=out.parent, suffix=".joining", delete=False
        ) as dest:
            tmp = Path(dest.name)
            for file in parts:
                with (ROOT / file).open("rb") as src:
                    while block := src.read(1024 * 1024):
                        dest.write(block)
        if digest(tmp) != want:
            tmp.unlink()
            raise ValueError(network)
        os.replace(tmp, out)
    print("Verified", len(FILES), "files and both assembled networks at", REV)


if __name__ == "__main__":
    prepare()
