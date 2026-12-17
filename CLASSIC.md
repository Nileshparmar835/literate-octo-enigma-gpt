# Direct a new episode in Claude Code

[Camera and acting guide](docs/Direction.md) · [Eight-shot example](docs/Chham-Opening.jpg). Before planning a new film, study the action and camera together. Use the shared renderer and check direction.json before delivery.

Open the repository root. In a new Claude Code session try this request.

> /direct-classic आख़िरी बस की खाली सीट पर एक नई हॉरर मिस्ट्री बनाओ। पहले स्क्रिप्ट और शॉट शीट दिखाओ, फिर काम जारी रखो। घंटी जैसे चेहरे, कैमरा और रात की रोशनी रखो। असली वजह अंत में दिखाओ। हिंदी में आवाज़, साउंड और पूरी HD MP4 दो।

In a chat without slash commands, ask the agent to open CLAUDE.md and .claude/skills/direct-classic/SKILL.md and execute them from the checkout. Rendering needs local file access and a Python shell.

## First run

Use Linux or WSL with Python 3.12, FFmpeg, FFprobe, libcairo2 and libseccomp2. Use a full checkout for narration. From the root run these once in a virtual environment.

    python -m pip install -r requirements.txt -r voice/requirements.txt
    python voice/prepare.py
    python -m unittest discover

The included Ghanti mix and timing log allow previewing both examples without TTS. The lantern example is an alternate 8.33 second opening of Ghanti. The complete Ghanti example has 40 shots. Examples use previously recorded sound. Do not reuse their mix or script for new episodes.

    python classic.py lantern board
    python classic.py lantern proof
    python classic.py lantern render

![Opening reference with three samples per shot](docs/Classic-Opening.jpg)

Inspect each row left to right. The first shot moves past the foreground lamp, the second isolates the bell, the third changes the witness's expression and the last reveals the missing clapper. The last cell fades to black. For the full reference run the same commands with ghanti.

## New story

1. Create episodes/SLUG with a new lower-case slug. Keep assets there. Read episodes/lantern/scene.py and classic_art.py for the complete contract. Do not edit the original movies or global timing files.
2. Write cues.json as UTF-8. Use a timed story.json from STORY.md or arrays of onset, latest end, spoken Hindi and mood. Direct individual breaths when tension matters. For example

       [
         [0.1,2.8,"उस सीट पर कोई नहीं था।","dread"],
         [3.2,6.2,"फिर कंडक्टर ने टिकट किसे दिया?","question"]
       ]

3. Run python prepare_episode.py SLUG. Inspect take-Takes.json, take-Voice.wav and take-Hindi.srt. Shorten rushed lines. Use the measured end times. Author a new 44100 Hz stereo bed.wav matching the WAV duration. Leave gaps for location sounds. Run python prepare_episode.py SLUG --score to regenerate the ducked mix and timing. The dry build is available for tests. Final delivery should include the score unless the brief requests dry audio.
4. Write scene.py exporting S and paint(k,t,u). Use the following row layout.

       S = [
           (0, 0, "wide", 225, 400, .96, 1.15, 50),
           (0, .61, "ticket", 260, 440, 1.8, 2.2, 0, 35),
           (1, 0, "reaction", 135, 374, 1.7, 2.1, -18),
       ]

   Values are cue index, fraction into that cue window, scene key, midpoint x and y, initial and final zoom, horizontal travel and optional vertical travel. Positive travel follows increasing coordinates. The engine derives cut frames from takes.json at 30 fps. Start with cue 0 fraction 0. Leave six frames or more per shot. Each cue window ends near the next spoken onset. Inspect shots.json for exact frames.

   In paint, t is absolute time in seconds and u runs from zero toward one within the shot. Use absolute time for rain or breathing and local progress for actions. Use classic_art.actor, land, lamp and tree2, plus episode-specific scenery and blocking. Keep the 450 × 800 stage. If the story needs new art, extend the scene locally. The engine supplies easing, camera transforms, grain, edge shading, fade and encoding. It cannot invent a new scene from dialogue alone.

5. Run board, proof and render with the new slug in that order. Read every cache/SLUG/board-*.jpg page and inspect proof.mp4 before HD. Write review.md inside the episode directory. Changes to the episode inputs or core drawing code invalidate earlier steps. Regenerate affected audio before rebuilding when cues change.
6. Review cache/SLUG/candidate.mp4 and candidate.json. Only use the outputs of a successful current run. The automated checks cover format, duration, frame count and extended near-static or empty images. Human visual and listening checks remain essential. Export the episode sources, separate SRT, dry WAV and mix with the checked HD movie.

Run local scene modules only from trusted sources. They are Python programs. The root demo rebuild commands elsewhere in this repository are specific to Teen Yaar or Dastak.
