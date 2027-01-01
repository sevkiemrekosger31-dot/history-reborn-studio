# How to add a Short or a film

This channel explains famous history by cutting it open: ships, tombs, machines, cities, disasters. Everything is drawn by our own code, spoken by a local voice and checked by tests. No paid service is used, and none may be added.

The model to copy for a Short is `shorts/hindenburg.py` or `shorts/saturn-v.py`. The model for a film is `films/titanic.py` with `films/titanic_ship.py`.

## 1. Choose the subject

- It must be something most Americans have already heard of, with a question that is hard to leave: *How did a lion appear out of nowhere?* A stranger should understand the title without any background.
- It must be worth seeing from the inside: a cross-section, a scale comparison, a chain of causes, a hidden mechanism.
- One subject, one video, for ever. Check `shorts/queue.json`, `films/queue.json`, `records/` and the titles on the channel. A Short is never a cut-down film, a film is never a long Short, and no video continues another. The tests reject repeats.
- Two videos in a row must not feel alike. Alternate the place, the century, the colours, the opening and the ending. Do not reuse the text or the scene order of an earlier video as a template.
- Do not take subjects of the sister channel KarmaVibe as "how it was built" videos (Burj Khalifa, Hoover Dam, Golden Gate, Panama Canal, Eiffel Tower, Statue of Liberty and similar giant structures).
- Avoid: living private people, ongoing wars and politics, anything that needs gore, conspiracy claims told as fact.

Ideas that fit (cross one out by adding it to the queue):
Shorts: the Trojan Horse, the Terracotta Army, the Enigma machine, the Berlin Wall, the Great Fire of London, the Black Death's rats and fleas, the guillotine, the Mayflower below deck, a medieval castle under siege, a pirate ship, Stonehenge, the Wright Flyer, the Challenger O-ring, Tunguska, Krakatoa, Machu Picchu, a Roman aqueduct, a Viking longship, the Great Wall inside, the San Francisco earthquake of 1906, the Triangle factory fire, Houdini's water tank, a U-boat, the Trinity test, Tower of London, Mount Rushmore's hidden room, Pearl Harbor's USS Arizona, the Library of Alexandria, the Bismarck, a WWI trench, the first subway, the Oregon Trail wagon, the ice trade.
Films: Apollo 13, the fall of Constantinople, D-Day in one day, Shackleton, Pearl Harbor, the Great Escape, the sinking of the Lusitania, how a castle was taken, the Black Death's road, the Manhattan Project, the Wright brothers' twelve seconds, the race to the South Pole, the Berlin Tunnel 57, the Donner Party, the Dust Bowl, the building of the transcontinental railroad, the fall of the Berlin Wall.

## 2. Research first

- Open the pages. A search snippet is not a source. Prefer museums, archives, universities, NASA, NIST, NPS, inquiries, then encyclopedias.
- A Short needs at least three different sources, a film at least eight. Every number, date and name that is spoken or drawn needs one. List them in `SOURCES` as (what it proves, link).
- When good sources disagree, say the careful version ("about", "at least", "somewhere between") or leave it out.
- Say so when something is simplified or unknown. Never invent dialogue, thoughts, documents or faces.

## 3. Write it to be heard

- **Short: 24 to 32 seconds, 75 to 95 words, 10 to 12 lines. The checks refuse more than 34 seconds.** Among the first 20 new Shorts of this channel and of DarkPsychology, those under 34 seconds got a median of 392 views, the longer ones 79 (1 January 2027). One idea per Short; leave every other good fact out.
- **The second line raises the stakes.** In the King Tut Short a quarter of the viewers left at second 4 or 5, when line 2 only described box one, and 57 % swiped away. So line 2 never explains where, when, who or how big (*This is Mount Rushmore. Each head is about sixty feet tall.*). It makes the surprise bigger or stranger. Put the year and the place inside a line that already tells something, or into the counter on the screen.
- To shorten a finished Short, replace a line by `('', None, 0)`: it is skipped, and the numbers of the other lines stay valid.
- Film: 5 to 10 minutes, as long as the subject deserves and no longer, 90 to 150 lines, 6 to 12 chapters.
- The first line starts within 0.12 s and states the surprise with its object: *This giant was gone in 34 seconds.* No greeting, no "in this video", no "did you know".
- Every line is a new picture. Every line gives a reason to hear the next one. Plain words, short sentences, spoken American English.
- A film opens with the whole question in 20 seconds, then answers it in steps, and raises a new question before each chapter ends. Give it one idea that surprises even people who know the story.
- A Short ends on a line that runs into its own first line, so the replay is seamless.
- Caption markup: `*gold*` for the word that matters, `|` for a caption break, at most 8 words per caption in a Short and 11 in a film. Give a spoken version when numbers must be read in a special way.
- Do not ask for likes or subscriptions. Do not mention other videos.

## 4. Draw it

- Work in real units (feet) and draw real proportions. Put a person in the picture for scale.
- `studio/cut.py` is the kit: `Art` for prepared drawings, `f.art(..., keep=)` to peel a skin away, `f.world()` for live vector drawing, `f.track()` for the camera, `f.fire`, `f.puffs`, `f.cloud`, `f.rain`, `f.burst`, `f.big` for a headline, `f.hud` for a counter, `f.label`, `f.tag`, `f.arrow`.
- Time everything from the lines: `f.k(line, delay, span)` and `f.since(line)`. Never from fixed seconds, because the voice decides the length.
- The first frame already shows the finished, dramatic picture, large, with a headline of two to four words. Something moves in the first half second.
- Change the view, the scale or the light on every line. Let the headline and the counter carry the number the narrator says.
- Keep the caption strip free (y 1330 to 1460 in a Short, 930 to 1010 in a film) and the lowest quarter of a Short free of anything important.
- People are plain figures. No realistic faces, no blood, no bodies. Respect the dead: show the event, not suffering.
- Never copy a film, a game, a logo, a poster or a photograph.
- The cover is composed on purpose: one huge subject, one arrow or ring at most, two to four words that raise the question. It must be readable at the size of a thumbnail.
- The channel page cuts 150 px off the top and the bottom of a Short cover. Keep every word of the cover between y 170 and 1750.
- `sound(m)` places effects on the lines. Give every cut, impact and number a sound, and choose a mood that differs from the last video.

## 5. Check it

```sh
python -m pip install -r studio/requirements.txt       # needs ffmpeg, libcairo2, fontconfig, gcc
python -m studio.film shorts/NAME.py sheet             # look at every line, then fix, then look again
python -m studio.film shorts/NAME.py at 0 3.2 11       # full-size frames of the doubtful moments
python -m studio.film shorts/NAME.py cover
python -m studio.film shorts/NAME.py voice             # every line is spoken and heard back
python -m studio.film shorts/NAME.py make              # the whole video with all checks
python -m unittest tests.test_stock
python stock.py
```

Look at the pictures yourself. Fix overlapping words, empty halves, tiny subjects, objects that float, sink through floors or leave the frame, and anything that contradicts the narration.

Then add the name to the end of `shorts/queue.json` or `films/queue.json`. The order in the file is the order on the channel: place it so that neighbours differ.

## 6. YouTube rules we follow

From YouTube's monetisation policy on repetitive and mass-produced content (https://support.google.com/youtube/answer/1311392):

- Most of every video must be its own: its own story, its own drawings, its own point. A shared look and intro is allowed, a shared script with swapped names is not.
- No slideshows, no reading out of articles, no reused footage or music.
- Every video must teach something real and say where it comes from.
- Pictures must not pass as real footage of a disaster. Ours are clearly drawings, the description says so, and uploads stay marked as synthetic.
- Titles and covers promise only what the video shows.
