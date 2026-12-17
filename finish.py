from film import *
import pathlib
from pathlib import Path

Path("cache/list.txt").write_text(
    "".join(f"file '{i:02}.mp4'\n" for i in range(len(shots)))
)
movie = "Teen-Yaar-Classic.mp4"
subprocess.run(
    f"ffmpeg -loglevel error -y -f concat -safe 0 -i cache/list.txt -i mela.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af volume=-1.5dB -movflags +faststart {movie}".split(),
    check=True,
)
data = json.loads(
    subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_streams", "-of", "json", movie]
    )
)["streams"]
assert [r["codec_name"] for r in data] == ["h264", "aac"]
assert (
    data[0]["avg_frame_rate"] == "30/1"
    and abs(float(data[0]["duration"]) - float(data[1]["duration"])) < 0.04
)
cap = cv2.VideoCapture(movie)
count = 0
frames = []
ids = set((a + b) // 2 for a, b in zip([0] + list(ends), ends))
while True:
    ok, f = cap.read()
    if not ok:
        break
    assert f.shape == (1280, 720, 3)
    if count in ids:
        frame = cv2.resize(f, (225, 400), interpolation=cv2.INTER_AREA)
        expected = cv2.resize(draw(count), (225, 400), interpolation=cv2.INTER_AREA)
        error = cv2.absdiff(frame, expected).mean()
        print(count, round(error, 2))
        assert error < 6
        frames.append(frame)
    count += 1
assert count == ends[-1]
cv2.imwrite(
    "Teen-Yaar-Classic-Preview.jpg",
    np.vstack([np.hstack(frames[j : j + 5]) for j in range(0, len(frames), 5)]),
    [cv2.IMWRITE_JPEG_QUALITY, 95],
)
print(count, count / 30)
