# तीन दस्तकें · Three Knocks

[Watch the Hindi short](voice/Dastak-Hindi.mp4) · [Listen to the mix](voice/Dastak-Hindi.mp3) · [Read the performance cues](voice/dastak.json) · [Inspect the render checks](voice/Dastak-QA.json)

![32 shot midpoints in reading order](Dastak-Storyboard.jpg)

## Rebuild from a full clone

Use Linux or WSL, Python 3.12, FFmpeg with libx264, FFprobe, libcairo2 and libseccomp2. Install the dependencies once. The bundled models can then run offline.

    python -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt -r voice/requirements.txt
    python voice/prepare.py
    python -m unittest discover
    python build_dastak.py

The build overwrites the Dastak demo outputs. For a quick visual review run python horror.py alone. The renderer uses the same Cairo drawing library as Teen Yaar. The 32 shots cover 1,845 frames at 30 fps. The first tableau shows a garlanded photo. Two quick taps and a delayed third establish the mother's habit. The hand on the latch rules out wind. Camera direction reverses when the sound moves to the wardrobe. The falling roof explains the danger. The recording and childhood memory explain the warning.

## Ask Claude for another episode

> /direct-classic एक छोटे से बस अड्डे पर आख़िरी बस रोज़ एक खाली सीट के लिए रुकती है। इसकी नई हॉरर मिस्ट्री बनाओ। अंत में साफ़ बताना कि किसके लिए और क्यों। पहले स्क्रिप्ट और शॉट शीट दिखाओ, फिर उसी illustrated style में नए किरदार और जगह बनाकर हिंदी आवाज़, साउंड और पूरा वीडियो render करो।

Open this checkout in Claude Code. See CLAUDE.md for the routing list. Start with STORY.md for a research brief or a new script. The local story tool offers templates and optional writer integration. Claude must write the new scene artwork, animation and effects for a new plot. Running the example build always produces Three Knocks.

For an existing timed story run the following commands from voice.

    python narrate.py ../examples/horror-1/story.json --name DoorDraft
    python check.py DoorDraft

Genre selects a default performance arc for ten-beat scripts. A beat's mood field takes priority. For fine control use the four-column JSON format in dastak.json, including silent gaps for the effects. Build fresh picture and bed files of identical duration. Save them under cache with the names below, then run from voice.

    python narrate.py cues.json --name Episode --bed ../cache/Episode-bed.wav --video ../cache/Episode-picture.mp4
    python check.py Episode ../cache/Episode-picture.mp4

Keep a unique output name per production. Review the dry voice, timing log, SRT, stereo mix and final H.264/AAC movie. Supertonic speech is synthetic. Pitch, timing and energy controls approximate an acting direction. Listen before publishing. The score and illustrated imagery are generated locally. Reference analysis and contact sheets guide new work. They do not guarantee visual or speaker identity.
