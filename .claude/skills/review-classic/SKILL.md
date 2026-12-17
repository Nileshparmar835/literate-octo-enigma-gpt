---
name: review-classic
description: Inspect each new episode against the two visual references and fix defects before delivery.
---

Read docs/Direction.md and open docs/Chham-Opening.jpg as an image. Compare the blocking code in episodes/chham/scene.py. For each narrated action show a physical change, then show who notices it. Include camera start and end, gesture, prop position and cut motivation in the shot plan. Inspect cache/SLUG/direction.json after board. Fix the listed shot numbers before rendering HD. Keep any deliberate quiet shots legible. Use blocking.move for new camera paths.


Compare docs/Classic-Opening.jpg and Dastak-Storyboard.jpg to all cache/SLUG/board-*.jpg pages. Write episodes/SLUG/review.md with one row per numbered shot. Record frame range, visible action, reference example, issue, correction and recheck. The last frame of the film intentionally fades.

Check at thumbnail size for silhouette, mood, subject scale and a clear clue. Inspect close-ups at full size for displaced limbs, detached props, disappearing outlines, duplicated faces and collisions. Look at both sides of each cut. Verify unique landmarks, screen direction, wind, light source and shadows. Repair a repeated camera path or unexplained location jump at the source.
Play proof.mp4 when possible. Read the shot IDs in shots.json against takes.json. Check that a listener can follow the cause, that sounds match contacts and that consonants survive the score. If playback is unavailable, inspect decoded frames and timing and mark listening pending.
Read candidate.json after rendering. Validate the last reveal in the actual MP4. A technical pass only confirms decode, duration, frame count, stereo, format and simple image continuity. It cannot certify drawing quality, emotional delivery or style similarity. Regenerate both boards and footage after fixing defects.
