---
name: everyday-hindi-narration
description: Write and revise Hindi narration for every video in plain daily-life spoken Hindi (चिड़िया, कबूतर), not literary or Sanskritised words.
---

# Everyday Hindi narration (रोज़ की बोलचाल की हिंदी)

Use this for every Hindi video, in every genre (horror, mystery, fiction, comedy, travel), before voice is recorded. Apply it to new scripts, to cues.json and to any rewrite. It adds to narrate-hindi and write-hindi-fiction and does not replace them.

## Rule

Write the way a person talks at home, in the street, at the tea stall or on a phone call. If a neighbour, a child or an auto driver would not say the word in normal talk, replace it. When two words mean the same, pick the one heard in daily life.

## Word choice

- Birds and animals: चिड़िया, कबूतर, कौआ, तोता, चूहा, बिल्ली, कुत्ता. Not गौरैया, पारावत, काक, मूषक, मार्जार, श्वान.
- Home objects: कपड़ा, चादर, कंबल, खूँटी, लोटा, बाल्टी, ताला, कुंडी, खिड़की, दरवाज़ा, छत, फ़र्श.
- Verbs, spoken form: मर गया, जला लिया, फेंक दिया, रेंगकर गया, ठूँस दिया, टाँग दिया, गिर पड़ा, बुझ गया. Not प्राण त्यागना, प्रज्वलित करना, प्रक्षेपित करना, सुलगाना.
- Say सिरदर्द, चक्कर, धुँधला दिखना, ज़हरीली गैस, डॉक्टर, अस्पताल, पुलिस, स्कूल, बस, फ़ोन, बिजली, पंखा. Everyday English words that are already part of Hindi talk stay as they are. Do not coin a pure-Hindi substitute for them.
- Avoid: शिकार, चीथड़ा, प्रतीत होना, अत्यंत, किंचित्, समीप, तत्पश्चात्, परंतु, अतः, ततः, भयावह, निवास, कक्ष, वस्त्र, भोजन, जल. Use लगना, बहुत, ज़रा सा, पास, फिर, पर, इसलिए, डरावना, घर, कमरा, कपड़ा, खाना, पानी.
- Numbers, dates and units as people say them: तीसरी रात, आधी रात, दिसंबर की ठंड, दो बजे, सौ रुपये. Spell out abbreviations.

## Sentence style

- Short lines, one idea each, about 4 to 10 words. Spoken rhythm, with a full stop or a question mark between ideas.
- Use natural spoken forms: था, थी, गया, आया, बोला, नहीं था, बस, पर, और, फिर, तभी.
- Characters talk in the same plain Hindi: भैया, आंटी, जी, अरे. No stage-speak.
- Keep facts exact. A medical or science fact keeps its qualifier (शायद, अक्सर, ज़्यादातर). Do not simplify it into a wrong statement.
- The picture shows the same thing the word names. If a line says चिड़िया, the shot shows a small bird that people recognise. Change the scene if the narration word changes the object.

## Steps

1. Draft or open the cues and read each line aloud once. Mark every word that sounds like a book.
2. Replace each marked word from the list above, or with the word you would use on a phone call.
3. Keep each cue's timing window. If a new line is longer, shorten it instead of moving shots.
4. Update the story or audit file to the same wording, so the text and the voice agree.
5. Record the voice. Run check.py and fix any clipping by shortening the line, changing its punctuation or choosing another mood. Do not loosen check.py.
6. Compare the new shots.json with the old one. If timings changed, regenerate the sound bed and the mix. If not, keep the bed.
7. Rebuild the board, proof and render. Look at the frames for the lines that changed.

## Check before delivery

- A scan of cues.json finds none of the avoid-list words.
- Each line is clear when heard once, with no dictionary needed.
- The picture and the word name the same object.
- Tell the user which words were swapped, in one short list.
