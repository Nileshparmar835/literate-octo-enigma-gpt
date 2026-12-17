# Direct action first

Read this before writing the shot list for any genre. Look at the eight rows below in reading order. Each row shows one shot at the start, midpoint and end. The final frame fades out intentionally.

![Door and bells staging study](Chham-Opening.jpg)

## What went wrong in Chham

The opening narrated doors being shut while the camera showed already closed houses. Around 5–7 seconds the witness and grandmother remained in one wide composition. Near 17–21 seconds, an empty platform and small footprints carried the action. At 29–33 seconds two small figures shared the lower part of a mostly empty night frame. A closer view of the test and its consequence would convey more than another pan.

An optical flow comparison used analyze.py on 2,541 Chham frames and 2,264 Ghanti preview frames. Both were resized to 180 × 320. Median absolute horizontal displacement, vertical displacement and scale change on strong fits were 0.089 px, 0.085 px and 0.257% for Chham and 0.256 px, 0.138 px and 0.365% for Ghanti per frame. These include subject movement. Treat them as diagnostic context. Never tune to a quota by adding shake.

## How to direct a new episode

Read episodes/chham/scene.py for the working staging code. Give each shot an observable event, its location on screen and a reason to cut. Match the start and end of the movement to the recorded word or effect. Write down what is different in the image when the shot ends.

| Story beat | On-screen action | Camera decision |
|---|---|---|
| Dusk falls | Birds cross the lit roofs, a near lamp clears the view | Descend from the horizon toward the lane |
| Doors close | Two moving leaves squeeze a slit of light | Settle at the door before it shuts |
| Lock | Hand grips the bolt, slides and releases | Follow the metal to the catch |
| Warning | A speaker raises her finger toward the listener | Begin on both characters and favor the speaker |
| Danger | Her mouth moves, her brows tighten, her finger moves | Finish close enough to read her eyes |
| Listener | The witness turns and widens his eyes | Reverse to his reaction without crossing the eye line |
| Sound | Individual bells swing | Move in as the metallic sound starts |
| Aftermath | Rings spread across an empty lane | Pull away and leave time to interpret the sound |

For a vehicle scene substitute ignition, tyre compression, launch, roadside tracking and the passenger's response. For a mystery show the physical test, the result and the witness drawing a conclusion. Never reuse a door or bell just to satisfy a shot count.

## Controls

Use blocking.move(cue, fraction, key, (x0,y0,zoom0), (x1,y1,zoom1)). Centers are world coordinates. Use a distinct key per shot with different behavior. Set MOVES in scene.py to a dictionary mapping each key to (timing, vertical arc in stage units, extra roll in radians). Glide eases a traverse. Catch holds the start and end around a quick correction. Settle decelerates into a clue. Follow tracks steady travel. Hold fixes the midpoint with the base tilt. For example

    from blocking import move
    S = [move(0,0,'brace',(145,430,1.1),(270,350,1.55))]
    MOVES = {'brace': ('settle', -15, .018)}

Use matching endpoints for an intentional hold. Keep the action readable with the camera still. For each set, layer a landmark, local light, shadows, usable props and foreground. Inspect small-scale faces and physical contact at full resolution. If motion distracts from the evidence, simplify the move.

## Automatic review

Run board and inspect direction.json. The renderer samples five poses per shot with camera progress fixed. It measures changed pixels, edge density, planned travel and shot lengths. Repeated low activity, sparse imagery, centered framing or long takes can block HD. These heuristics apply to sequences of four or more shots. One quiet insert is fine. Rain, changing light and animated scenery can increase the activity reading without good acting. Check the actual boards and proof movie, especially shots with a single facial expression. Repair the relevant shot numbers and repeat board, proof and render. Do not lower thresholds or add noise to force a pass.

The uploaded soundtrack and video remain outside the repository. For a local reconstruction with the source at the project root, extract the opening into episodes/chham/mix.wav before running the normal three stages.

    ffmpeg -v error -y -i Chham-Hindi.mp4 -t 11.5 -af "afade=t=out:st=11.28:d=0.22" -ar 44100 -ac 2 -c:a pcm_s24le episodes/chham/mix.wav

The included image and scene source are sufficient for studying the shot design. Both Ghanti and Lantern remain self-contained.
