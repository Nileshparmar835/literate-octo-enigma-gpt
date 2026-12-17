---
name: reference-similarity-analysis
description: Compare against reference motion for a Chowk Classic short.
---

# Compare against reference motion

Read README.md. Preserve the illustrated 2D style. Work on an episode copy.

Run analyze.py on a separate directory containing the final MP4. Compare median_abs_dx_dy_scale and median_candidate_gap_s with docs/metrics.json. Inspect face and wide shots side by side before deciding which moves to change.

## Check

Separate measured image motion from subjective style and actual camera travel. Record the result in the episode log with a frame or source.
