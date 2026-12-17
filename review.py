import json, cv2 as cv
from pathlib import Path
from film import shots, ends, draw

p = Path("docs/baseline.json")
hashes = []
for j, end in enumerate(ends):
    start = ends[j - 1] if j else 0
    im = draw(int((start + end) // 2), 180)
    a = cv.resize(
        cv.cvtColor(im[:144], cv.COLOR_BGR2GRAY), (9, 8), interpolation=cv.INTER_AREA
    )
    hashes.append("".join(str(int(x)) for x in (a[:, 1:] > a[:, :-1]).flatten()))
if not p.exists():
    p.write_text(json.dumps(hashes))
old = json.loads(p.read_text())
matches = {
    j + 1: [k + 1 for k, t in enumerate(old) if sum(x != y for x, y in zip(h, t)) <= 5]
    for j, h in enumerate(hashes)
}
Path("docs/matches.json").write_text(json.dumps(matches, indent=2))
print("Check similar sky and background views in docs/matches.json")
