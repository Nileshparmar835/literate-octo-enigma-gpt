"""Run python analyze.py <folder of mp4 files> from the project root."""

import cv2 as c, numpy as np, sys, csv, json
from pathlib import Path
from multiprocessing import Pool

c.setNumThreads(1)


def scan(pair):
    i, p = pair
    cap = c.VideoCapture(str(p))
    fps = cap.get(5)
    n = round(cap.get(7))
    w, h = map(int, [cap.get(3), cap.get(4)])
    prev = None
    data = []
    samples = []
    cuts = []
    while True:
        ok, b = cap.read()
        if not ok:
            break
        k = len(data)
        b = c.resize(b, (180, 320), interpolation=c.INTER_AREA)
        if k % 5 == 0:
            samples.append(b)
        a = c.cvtColor(b, c.COLOR_BGR2GRAY)
        d = x = y = z = r = ratio = res = 0
        if prev is not None:
            d = c.absdiff(a, prev).mean()
            pts = c.goodFeaturesToTrack(prev, 110, 0.012, 7)
            if pts is not None and len(pts) > 6:
                q, s, e = c.calcOpticalFlowPyrLK(
                    prev, a, pts, None, winSize=(17, 17), maxLevel=2
                )
                m = (s.ravel() > 0) & (e.ravel() < 24)
                if m.sum() > 6:
                    M, inl = c.estimateAffinePartial2D(
                        pts[m], q[m], ransacReprojThreshold=1.4
                    )
                    if M is not None:
                        ratio = inl.sum() / len(pts)
                        if ratio > 0.26:
                            x, y = M @ [90, 160, 1] - [90, 160]
                            z = np.hypot(*M[:, 0]) - 1
                            r = np.degrees(np.arctan2(*M[::-1, 0]))
                            res = np.linalg.norm(
                                c.transform(pts[m], M) - q[m], axis=2
                            ).mean()
        cut = int(d > 24 and ratio < 0.32)
        if cut and (not cuts or k - cuts[-1] > 5):
            cuts.append(k)
        data.append(
            [
                k,
                k / fps,
                a.mean(),
                c.cvtColor(b, c.COLOR_BGR2HSV)[:, :, 1].mean(),
                d,
                x,
                y,
                z * 100,
                r,
                ratio,
                res,
                cut,
            ]
        )
        prev = a
    base = f"docs/scans/R{i+1:02}"
    np.savetxt(
        base + ".csv",
        data,
        delimiter=",",
        fmt=["%d"] + ["%.5f"] * 10 + ["%d"],
        comments="",
        header="frame,t_nominal,luma,saturation,delta,dx180,dy320,scale_pct,rotation_deg,inlier_fraction,local_residual_px,cut_candidate",
    )
    samples = [samples[a] for a in np.linspace(0, len(samples) - 1, 12, dtype=int)]
    c.imwrite(base + ".jpg", np.vstack([np.hstack(samples[j : j + 6]) for j in (0, 6)]))
    A = np.array(data)
    v = A[A[:, 9] > 0.5]
    return dict(
        file=p.name,
        size=[w, h],
        fps=fps,
        decoded=len(data),
        expected=n,
        candidate_frames=cuts,
        median_candidate_gap_s=round(
            np.median(np.diff([0] + cuts + [len(data)])) / fps, 2
        ),
        strong_fit_pct=round(len(v) * 100 / len(A), 1),
        median_abs_dx_dy_scale=np.round(np.median(abs(v[:, 5:8]), 0), 4).tolist(),
        median_luma=np.median(A[:, 2]),
    )


if __name__ == "__main__":
    Path("docs").mkdir(exist_ok=True)
    Path("docs/scans").mkdir(exist_ok=True)
    with Pool(3) as pool:
        results = pool.map(scan, enumerate(sorted(Path(sys.argv[1]).glob("*.mp4"))))
    Path("docs/scans/metrics.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=2)
    )
