---
name: perform-horror
description: Shape a restrained, expressive Hindi horror read with local Supertonic.
---

Start in voice with python prepare.py. Use the selected voice in audition.json for continuity. Audition one sentence of disbelief and one quiet conclusion before committing to a different preset. Use conversational Devanagari, one breath per line. Split long compounds and write numbers as spoken.
Copy the array structure in dastak.json into a new file. Assign grief for loss, dread for the impossible, memory for a familiar habit, hush for a half-spoken discovery, panic for a short escape, stunned for the aftermath and relief for understanding. Keep the pitch changes small. Hush is softened voiced speech. Do not promise a true whisper. Leave a gap for the first effect and a longer gap before the answer.
Render with python narrate.py cues.json --name Episode --style M1 --steps 10. Inspect Episode-Takes.json for rushed cues or dead gaps. Listen at normal speed, checking nasal vowels, names, intelligibility and continuity across edits. Shorten rushed text or extend the shot, then regenerate. Mark listening checks pending if playback is unavailable. Keep the dry track.
