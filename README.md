# Chowk · Illustrated Hindi stories

[Camera and acting guide](docs/Direction.md) · [Eight-shot example](docs/Chham-Opening.jpg). Before planning a new film, study the action and camera together. Use the shared renderer and check direction.json before delivery.
**New episodes in Claude Code** — [Start here](CLASSIC.md). Use the shared Ghanti renderer with /direct-classic. The examples below rebuild individual older films.


[Three Knocks • horror film](voice/Dastak-Hindi.mp4) · [32 shots and rebuild instructions](STUDIO.md) · [Teen Yaar with narration](voice/Teen-Yaar-Hindi.mp4) · [Claude workflows](CLAUDE.md)

All 26 upstream Supertonic model files are included in voice/models. The first local voice run verifies the files and joins the two split networks. See [license](voice/models/LICENSE).

## Teen Yaar Classic

**Expressive Hindi edition** — [Voice setup and commands](voice/README.md) · [Narration script](voice/teen-yaar.json) · [Five voice presets](voice/Five-Voices.mp3)

[Watch the demo](demo/Teen-Yaar-Classic.mp4) · [Preview sheet](Teen-Yaar-Classic-Preview.jpg) · [Hindi sample](Kamra-Zero.txt) · [Storyboard](Kamra-Zero-Storyboard.md) · [Writing guide](STORY.md)

![Teen Yaar storyboard](Teen-Yaar-Classic-Preview.jpg)

For new horror, mystery and fiction scripts, start with [STORY.md](STORY.md). The film rebuild below applies to Teen Yaar only.

Three friends travel to the kite fair. The auto driver wins by taking the overbridge while a train delays his friends. The fictional route is shown from above at 34 seconds. Running time is 49.5 seconds, 25 shots, 30 fps, 720 × 1280. All drawing is procedural 2D with layered perspective. The original demo below is the clean version. The Hindi edition is generated in voice.

## Build on Linux or WSL

Install FFmpeg with libx264, FFprobe, libcairo2, Python 3.12 and Noto Sans Devanagari Bold. Set HINDI_FONT to the TTF location if different from the path in film.py. Use a Pillow build with RAQM.

    python -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    python direct.py
    python film.py preview
    python film.py
    python music.py
    python finish.py
    python review.py

The final MP4 and stereo mix are in the demo folder. finish.py checks the two streams, all frame dimensions, total frame count and 25 midpoint renders against the encoded images. docs/Decode.txt lists frame numbers and pixel errors followed by frame count and duration.

## Keep the illustrated style

Use CLAUDE.md for the 34 local workflows. Copy the project before adapting it. The timeline rows hold seconds, optional story notes and shot descriptions. Notes are not burned in as subtitles. Signs and dialogue cards are drawn in film.py. Edit scene_fn, the individual location drawings and the matching moves in direct.py together. Update music.py for retimed bells and effects. Camera positions are measured in a 450 × 800 drawing space. Use an explicit front or side redraw for an angle change. Preview the 25-shot grid before rendering. Adapt the column count in finish.py if the new shot count isn't a multiple of five.

With a populated cache, python film.py 7 9 rerenders just two zero-based shots. Then run python finish.py again. Use a full build after timing edits. review.py flags upper-frame similarities with the Classic baseline for visual review. An unchanged build should match itself. Crowds, sky and camera framing can change the hash, so verify background reuse by eye.

## Reference review

docs/Analysis.md and R01 through R09 cover the nine reference films. The Classic scan is in docs/scans/R10.csv. Running python analyze.py INPUT_FOLDER will replace scan results. Keep a backup. The estimated median shot interval is 1.8 s versus 1.7 s in the references. Median absolute scale change is 0.346 percent per frame versus 0.33 percent. Horizontal and vertical image shifts are still larger at 0.279 and 0.388 reduced pixels versus 0.157 and 0.104. The tracker includes subject motion. These are not similarity scores.

The classic version uses the earlier cast, outlines, patterned clothes, directional cuts, reaction close-ups and physical signs. The gate, train, flyover and route diagrams are new. The side and overhead drawings simplify geography. Character motion is hand-programmed. New episodes need new drawings and timing.
