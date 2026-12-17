# Chowk Hindi story studio

Python 3.10 or later. Use a UTF-8 environment. On Windows set PYTHONUTF8=1. The script tool needs only standard Python. The drawing packages are separate.

## Write a new premise with Claude

Open this folder in Claude Code and ask for a new story. Example request in Hindi follows.

> एक रात स्टेशन पर ट्रेन रुकी, लेकिन उसमें बैठे हर यात्री का नाम एक ही था। इस पर 75 सेकंड की डरावनी मिस्ट्री लिखो। सुराग पहले दिखाना। आख़िर में साफ़ बताना कि ऐसा क्यों हुआ। Hindi.txt, Hindi.srt और storyboard बनाओ। आवाज़ मत बनाना।

The agent should follow CLAUDE.md, research any factual premise as appropriate and write a new draft. These commands also work with a writer of your choice.

    python story.py horror-mystery --topic "एक ही नाम वाले यात्री" --seconds 75 --brief instructions.txt
    python story.py horror-mystery --topic "एक ही नाम वाले यात्री" --seconds 75 --import-json draft.json --out train

The first command produces a writing prompt. Give it to the writer and save the JSON response as draft.json. See examples/room/story.json for structure. Only title and beats with role, line, visual and sound are required. Import recalculates timing. Pass --notes Research.md on both commands to include your verified notes. The Python program does not browse.

## Optional local generation

If you already have Ollama running locally with a Hindi-capable model installed, replace MODEL_NAME with its local name.

    python story.py horror --topic "बंद सिनेमा की आखिरी टिकट" --model MODEL_NAME --seconds 70 --out cinema

This uses the loopback API on port 11434. The optional Ollama writing model is separate from the bundled Supertonic speech models. Review the result manually. Invalid structure raises an error and never silently falls back to a preset.

## Offline adaptations

    python story.py horror --seed 1 --name अर्जुन --out door
    python story.py mystery --topic बस --out ticket
    python story.py fiction --seed 0 --out kite
    python story.py horror-mystery --out lift

The seven authored plots live in plots.txt. Seeds 0 and 1 select hospital or door, theft or bus, kite or time shop respectively. The combined genre has one preset. Offline topics match keywords only. Use --brief or --model for new premises. Match gender and Hindi grammar when changing --name or --place. Never use --replace on a draft you want to preserve.

Hindi.txt contains narration without labels. Hindi.srt has estimated subtitle timings. Storyboard.md lists ten beats. shots.json splits the beats into suggested camera shots at 30 fps. story.json is the editable draft. Use --seconds between 30 and 300 to override estimated time. This changes pacing only for existing text. Rewrite the script if the speed warning appears.

The parser checks structure and timing. A human or agent must review the logic, originality and Hindi. The generated plans do not replace the existing Teen Yaar scenes. New characters, artwork, camera tracks, sound cues and animation still need direction before rendering. For a separate Hindi audio pass, follow voice/README.md.
