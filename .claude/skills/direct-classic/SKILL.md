---
name: direct-classic
description: Make a complete Hindi illustrated story video in the Ghanti and Dastak style. Use for /direct-classic, horror, mystery, comedy, fiction or a new animated short.
---

Read docs/Direction.md and open docs/Chham-Opening.jpg as an image. Compare the blocking code in episodes/chham/scene.py. For each narrated action show a physical change, then show who notices it. Include camera start and end, gesture, prop position and cut motivation in the shot plan. Inspect cache/SLUG/direction.json after board. Fix the listed shot numbers before rendering HD. Keep any deliberate quiet shots legible. Use blocking.move for new camera paths.


Episode request: $ARGUMENTS

Work from the repository root. If the request is for a script only, follow STORY.md and stop after writing. For video, execute the entire production below. Keep the existing examples unchanged. Read CLASSIC.md for the actual commands and data contracts.

1. Calibrate. Open docs/Classic-Opening.jpg and Dastak-Storyboard.jpg as images. Run python classic.py lantern board and inspect cache/lantern/board-01.jpg. Read episodes/lantern/scene.py and inspect the corresponding functions in classic_art.py. If an import fails, install the documented dependencies. If the repo is incomplete, identify the missing files before attempting a substitute. Do not silently deliver a reduced design.
2. Write. Choose a new folder under episodes. Document the question, the evidence and why the ending follows. Use research-premise for real-world claims, write-original-story and audit-mystery. Select direct-horror, direct-mystery or direct-fiction. Keep one fresh premise, recurring cast and original locations. Write colloquial Hindi. Give each shot a specific physical change.
3. Record. Read perform-horror for suspense or narrate-hindi for other genres. Create cues.json and run prepare_episode.py. Read the real takes. Use the dialogue timing to space the shots and place Foley. Listen to at least the hook and reveal if playback is supported. Keep the same actor for the narrator. Repair rushed speech before animating.
4. Stage. Read stage-classic and plan-camera. Write a local scene.py. Use the actual shared actor rig, drawing primitives and camera pass. Each location needs its own landmark, light, foreground and supporting action. For a fresh setting write local scenery functions. Use the demo footage only to compare results. Avoid photo slides, captions as scenery, static avatars and uniform zoom loops.
5. Inspect. Follow review-classic. Show the script and numbered boards, then keep working unless the user requested an approval stop. Render a proof, inspect it and repair mistakes. Score the episode and rerun the board when timing changes. Render HD and review the decoded result.
6. Deliver the checked candidate, boards, Hindi script, SRT and editable episode folder. Identify checks that could not be performed. If the final build fails, report the failure and keep any usable preview clearly labeled.
