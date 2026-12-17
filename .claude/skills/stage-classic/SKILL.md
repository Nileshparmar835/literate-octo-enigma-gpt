---
name: stage-classic
description: Stage a new scene with the Ghanti rig, layered backgrounds and physical acting.
---

Read docs/Direction.md and open docs/Chham-Opening.jpg as an image. Compare the blocking code in episodes/chham/scene.py. For each narrated action show a physical change, then show who notices it. Include camera start and end, gesture, prop position and cut motivation in the shot plan. Inspect cache/SLUG/direction.json after board. Fix the listed shot numbers before rendering HD. Keep any deliberate quiet shots legible. Use blocking.move for new camera paths.


Read the complete episodes/lantern/scene.py. Import from classic_art. Keep all episode-specific art in episodes/SLUG/scene.py. The engine sets film.c once per frame. Use push and pop in balanced pairs. Do not replace the camera context or flatten the frame into a picture.

Block a 450 × 800 stage. Sketch a horizon, a foot line and a safe area for eyes and clue. A standing actor at scale s places feet about 262*s below its face. Put feet at ground Y by choosing y=Y-262*s. Keep this equation through cuts and cast a contact shadow. Stage behind the actor first. Add hair outline, collar, sleeve motif and one signature accessory for a new cast. Distinguish characters by silhouette and posture at thumbnail size.

Use actor('n',x,y,s,t,mood,look,tilt,act,u) for the turbaned adult, 'b' for the child and 'g' for the ghost. The ghost can carry a bell during run or point. Use film.person with a custom kit and film.arm for other roles. Select doubt, shock, sad or happy deliberately. A gaze anticipates a head turn, then shoulders follow. Have one hand touch a prop when it matters. The torch and ring actions draw their own props. Check the hand in all three board cells. For walking or running move the pelvis through space and match stride to distance. For close-ups keep the pupil and brow visible at both ends.

Land provides a painted lane or field. Build new architecture, furniture and shadows on top or use your own local background. Set a different foreground speed from the horizon. An establishing shot must orient the audience before a detail disappears out of frame. Read each shot muted. If the action is only camera movement, add a visible test, reaction or prop change.
