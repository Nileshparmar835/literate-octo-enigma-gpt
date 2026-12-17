# Hindi voice direction

This edition uses the ten voice styles and Supertonic 3 ONNX weights from [Nileshparmar835/models](https://github.com/Nileshparmar835/models/tree/81cd45dc1250ea12fbcc5db886b9ad28f18b4e8f). All 26 upstream files are bundled. Check models/LICENSE for the Open RAIL-M terms. The weights are unchanged. The renderer joins the two split ONNX networks in numerical order.

## Setup

Run from the voice directory in a Python 3.12 environment with FFmpeg, and FFprobe. Linux needs libseccomp2. The tested Linux configuration denies network sockets during inference and disables ONNX telemetry. On other platforms only offline flags and ONNX telemetry controls apply.

    python -m pip install -r requirements.txt
    python prepare.py

Preparation verifies all Git blob hashes, joins the supplied parts and verifies both assembled SHA-256 hashes. Allow about 350 MiB for the two generated networks. A damaged checkout fails before inference. Restore any missing file from Git. See [the horror build](../STUDIO.md) for a complete example. The new performance directions are grief, dread, memory, hush, panic, stunned and relief.

## Generate

The supplied audition.json selects M1. Running python audition.py compares the five male presets again using two Hindi lines. The order of Five-Voices.mp3 is M1 through M5. The distance combines the three pitch percentiles with a small timing penalty and is not a speaker identity or quality score. The nine reference files were measured as mixed tracks. Music can affect the estimates. No speaker embedding or original dialogue was taken from those clips.

    python narrate.py teen-yaar.json --name Teen-Yaar --style M1 --steps 9 --video ../demo/Teen-Yaar-Classic.mp4 --bed ../demo/mela.wav
    python check.py Teen-Yaar ../demo/Teen-Yaar-Classic.mp4
    python narrate.py kamra-teaser.json --style M1 --steps 10 --name Kamra-Zero
    python teaser.py

For a full episode from an existing script use the following command.

    python narrate.py ../examples/room/story.json --name Room --style M1

Use --style M1 through M5 or F1 through F5. Give each episode its own --name. The script exports dry WAV, SRT and timing JSON. Supplying an instrumental --bed adds the stereo mix. An optional --video uses stream copy for the picture and replaces the audio. The bed and picture must have the same length. Supply --length in seconds when dubbing without a bed.

## Direction

For tighter delivery, use the list format in teen-yaar.json. Each row contains onset seconds, latest stop, spoken Hindi, and mood. The order is fixed. Separate questions, reactions and reversals. Use question for a curious lift, story for exposition, tease for banter, shock for an interruption, setup for anticipation, reveal for the answer, punch for a joke, and low or tense for horror. Other options include bright, fast and warm.

The engine resynthesizes off-time cues using an adjusted rate. It then applies restrained changes to voiced pitch contours, trims silence, levels each phrase and ducks the bed. If the console flags a fast cue, shorten the line or give it more time. Keep a pause over the crossing bell. Review pronunciations manually. Existing illustrated faces are not lip synced.
