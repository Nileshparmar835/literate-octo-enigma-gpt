# साया — voice reference

- Engine: local Supertonic through `voice/narrate.py`, voice M1 (same narrator for all lines), 12 steps. Take seeds are `160 + cue index`, so a re-run with the same line text gives the same take.
- Script: `cues.json`, 23 cues, plain daily-life Hindi (see the everyday-hindi-narration skill). Timing windows did not change between v1 and v2, so `shots.json`, the sound bed and the picture stayed as they were.
- Moods per cue: dread, story, story, memory, hush, hush, tense, story, hush, question, tense, setup, panic, panic, tense, shock, stunned, reveal, story, low, story, grief, relief.
- Cue 14 ("हाथ में लोटा आया। मैंने खिड़की पर फेंक दिया!") uses `tense` instead of `panic`. With `panic` this line clipped at full scale and `voice/check.py` refused it. Fix by mood or wording, never by loosening check.py.
- Measured: voice 86.58 s, rms -17.6 dB, pitch 101 / 139 / 189 Hz (low / median / high), 27 pauses per minute, max tempo 1.018. Mix peak 0.91.
- Files: `take-Voice.wav` (dry narration), `take-Mix.wav` (voice over `bed.wav`), `take-Takes.json` (per-take data), `take-Hindi.srt`, `take-QA.json`.
- Limit: the voice is synthetic and was checked by level and timing, not by listening on a small speaker.
