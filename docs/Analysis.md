# Nine Hindi animation references • visual study

All 16,605 decoded frames measured at nominal 30 fps. Independent FFprobe decode counts agreed for each file. Six container estimates were high by three frames each. Duration below uses decoded frames. The nine JPG sheets contain 12 distributed samples each, taken on a five-frame grid. Visual readings refer to samples. The CSV files contain automated measurements for every decoded frame, without hand labels for individual joints.

|ID|Topic|Frames|Seconds|Possible cuts|Median gap s|Median absolute scale change % per frame|
|---|---|---:|---:|---:|---:|---:|
|R01|Tanker|2017|67.23|32|2.13|0.1778|
|R02|Expressway|1845|61.50|29|2.0|0.5038|
|R03|Reflective strips|1780|59.33|20|2.23|0.3711|
|R04|Winter fields|1979|65.97|36|1.7|0.252|
|R05|Heater|1927|64.23|28|2.07|0.3317|
|R06|Leh taxi|1879|62.63|38|1.67|0.3756|
|R07|Mixer|1921|64.03|48|1.6|0.1829|
|R08|Angithi|1837|61.23|38|1.63|0.3423|
|R09|Tea diary|1420|47.33|27|1.63|0.2771|

## How to read the measurements

Each CSV starts at frame zero. Time equals frame index divided by nominal FPS. Luma and saturation are spatial averages on 0–255 scales. Delta measures average absolute grayscale change. The analyzer tracks up to 110 Lucas–Kanade features at 180 × 320 and fits a similarity transform with RANSAC. Translation is image motion at the frame centre in reduced pixels. Multiply by four for the nominal source scale. Positive x moves right, positive y moves down. Scale is a percentage change from the preceding frame. Positive rotation is clockwise. The residual is the average remaining tracked displacement in reduced pixels. It includes animation, depth, blur and tracking error.

At inlier fractions at or below 0.26 the code leaves motion at zero. Summary scale uses fits above 0.5. Candidate cuts use delta above 24 with less than 0.32 support. The summary combines candidates within five frames of a retained hit. Blur may cause false positives and similar shots can hide cuts. Global motion can follow a prominent moving object. Neither true focal length nor camera position in metres is recoverable here. See metrics.json for the exact source filenames, nominal estimates and candidate frame IDs.

## Shot design findings

### R01 • Tanker

Snow, pines and converging road edges situate a brightly banded tanker. Elevated turns alternate with broadside views and a transparent tank. Track a single vehicle feature through the change of angle.

![Tanker](R01.jpg)

### R02 • Expressway

A bright sign establishes scale. Day turns to headlight pools and cab reactions. A high angle makes the raised road line legible. Reserve lens rushes for a change of risk.

![Expressway](R02.jpg)

### R03 • Reflective strips

Fields and market buildings surround the cart. Lateral streaks give way to night headlights, then cream diagram panels. Use the same prop color on both sides of the cut.

![Reflective strips](R03.jpg)

### R04 • Winter fields

Golden crops contrast with a deep blue night and moon. Overhead farmland gives way to descending arrows and a water versus soil graphic. Shift viewpoint when the explanation changes scale.

![Winter fields](R04.jpg)

### R05 • Heater

A blue exterior, orange room, open doors and a large dial give four clear depths. Narrow stick limbs sit below round faces with hat trim. Frame observers through a doorway before a reaction close-up.

![Heater](R05.jpg)

### R06 • Leh taxi

Signs, mountain silhouettes and roads provide orientation. Diagonal blur separates locations. A front-facing driver and a high road view alternate human and geographic scale.

![Leh taxi](R06.jpg)

### R07 • Mixer

Dense red and yellow wedding décor surrounds the counter. Angular floor stripes lead to the cook. A much tighter jar view isolates the mechanism. Reduce surrounding contrast during the insert.

![Mixer](R07.jpg)

### R08 • Angithi

Street lights trace the night lane. A shutter and rooftop shot frame the building before a red internal cutaway. A diagram overlays the room and the window returns at the end.

![Angithi](R08.jpg)

### R09 • Tea diary

Pen and notebook, laughing faces, café sign, vendor and brain graphic form a chain of evidence. The page gets its own close-up. The returning counter view settles the story.

![Tea diary](R09.jpg)

