# What if: first-person simulations (new 30 Dec 2026, on test, Now It's You)

One silly question, shown from your own eyes in one unbroken shot, and it keeps getting bigger (reference N in `references/README.md`). Bright toy-like 3D, your hands in frame,
two-line tilted captions (white on top, yellow number below), real physics, 60 fps, 61-70 s. The user: anything goes, "there is no copying ... its gotta be a good one". So popular scenarios are fine;
the car, town, people, jokes, ending and sound are always our own (no mascot, name or shots from other pages).

## How it is made (fast: about 1 s a frame, no Blender)
- `kit.js`: sun, sky, shadows, houses, trees, cars, the two-wheel car physics (`sim`), captions. `../pov/real3.js` people (MakeHuman, CC0) are put in with normal light by `build.py`.
- `<episode>/film.js`: the whole film as one function of time. `people.py` -> `python ../pov/real/export.py <episode>` makes `build/people.js` first.
- `phys.mjs <ep>`: the physics alone in under a second (length, landings, heights). Do all timing here.
- `build.py <ep>`, then `still.mjs <ep> <out> t1 t2 ...`, then `sheet.py <folder> <columns> <width>`. `still.mjs <ep> info` writes `build/info.json` for the sound.
- `<ep>/sound.py` (`work/tts/cb/bin/python`): engine, wind and every landing come from the car's real path. Voice lines: Chatterbox, `vo.json` = id, time, loudness.
- `node ../midnight-breach/engine/render.mjs <ep> --jobs 3` (needs `build/timing.json`, made from `info.json`): about 45 min for 67 s at 60 fps here.

## What worked in ep 1 (speed bumps)
- The biggest one stands at the end of the road in frame one, so you know what is coming.
- Something loose in the car (the duck) floats every time you fly: it shows the physics without a word.
- One person in every scene (the bump worker with the sign) and a last joke: after 300 m, a 5 cm bump sends you into the sea, where he holds up SLOW DOWN.
- Two depth passes (world, then cabin) stop far roads from flickering.

**Numbers (31 Dec, posted 12:00):** 376K on Instagram and 125.5K on TikTok by 18:41 (18K and 2K+ in the first two hours, 171K and 86.5K after four), where the last six videos had stayed under 500. Comments are about the car's suspension and the duck: he is the mascot of this series, give him a small gag every time.

## Ep 2: potholes (`ep2-pothole/`, kit `videos/2027-01-01-pothole/`)
- Goal from the user: people should feel it in their stomach. So: a silent pause at the edge, then real free fall (wind from nothing to a roar, a low note that slides down with you, everything loose floats).
- The film is split up: `path.js` (ride and timing, test with `phys2.mjs`), `street.js` (town with holes cut in it), `under.js` (rock layers, caves, the other side of the world), `../car.js` (the shared car cabin; use it again), `film.js`. `episode.json` `parts` lists the extra files.

## Ep 3: a swing that gets higher (`ep3-swing/`, kit `videos/2027-01-03-swing/`)
- `path.js`: every pass is a pendulum arc and the rope gets longer on the way back (`node phys3.mjs ep3-swing 1` prints it). `town.js`: town, park, playground, city centre, harbour. `air.js`: balloon, plane, ray-traced planet (1 km to deep space), astronaut, and `duckG` (any size of our duck; `big` = mum). `cues.py`: voice times tied to the path.
- At the front the body leans less than the rope (`rb` in `film.js`), or the horizon hides behind your legs. At the top of the back swing the view widens, that is the stomach feeling.
- A mystery runs through it: a voice asks "Higher?" every time, her shadow is there in frame one, and the last seconds show who it is. Do this again: a question at the start that only the end answers.
- `shots.sh <ep> <name> t1 t2 ...` = build + stills in 3 browsers + sheet; `proxy.sh <ep> from to step <name>` = movement check; `vocheck.py` = word check of the voice.
- **Two faults only the finished film showed:** flat ground layers blinked (polygonOffset is not reliable here), and the zoom snapped when it followed the speed. Fix, copy it: `PAINT()` / `PAINTM()` paint the ground layers in a fixed order (renderOrder, no polygonOffset), and `FVS` smooths the zoom over the whole film.
- `blink.py <mp4> 60` finds blinks, jumps and repeated frames. Run it on every segment before sending; clouds, cuts and titles are fine, look at anything else.

## Next ideas
A slide that gets longer, a lift that never stops going down, a trampoline that doubles every bounce, a wave that doubles. Change the place, the joke and the ending each time.

**Numbers, 1 Jan 2027, 10:16 (22 h after posting):** speed bumps 903K Instagram, 204.1K TikTok, 13K YouTube (our Shorts there usually stop around 1K; 256 subscribers). Followers only went 356 to 441 on Instagram and 3,123 to 3,164 on TikTok since 18:41 the day before, so the profile and pinned comment matter. Bitten (posted about 21:00): 4,521 TikTok, 6,467 Instagram, while the operation, giant and shadow towns sit at 265 to 327 on TikTok.

**1 Jan, 13:26:** speed bumps hit 1M on Instagram (463 followers, new bio is live). Potholes, posted 12:00: 1,716 on Instagram after about 1 h 25, and 94 likes and 8 comments on TikTok by 13:30.

**1 Jan, 19:18:** potholes after 7 h: 62.8K TikTok, 9,583 Instagram. Speed bumps: 254K TikTok, 1.1M Instagram. Bitten 4,815 / 7,190. Followers 3,201 TikTok, 499 Instagram. So the format works twice on TikTok; the towns and the operation still sit at 289 to 360 there.

**2 Jan, 10:10:** YouTube pushed it too: speed bumps 122K there (13K a day earlier, our YouTube record), potholes 18K. TikTok 274.5K and 90.6K. YouTube subscribers 256 to 348 in a day, TikTok followers 3,212. Bitten: 4,881 TikTok, 2.8K YouTube. The AI-clip train guard (1 Jan, posted about 21:40): 251 TikTok, 74 YouTube, about 10K Instagram.

## Long video 1: five cars vs the growing speed bump (`long1-five-cars/`, 2 Jan 2027)
The user said yes ("Yeahh we can try") and loves the pictures ("Nah they look so good lol"). 16:9, 6:44, 60 fps, for Now It's You; linked as "Related video" from the speed bumps and potholes Shorts (Shorts-feed hours don't count towards ads, long-video hours do).
Proof the subject works long: BeamNG Nation's "Cars vs Massive Speed Bumps" had about 152M views in three years (sportskeeda.com, vidiq.com). Ours is a knock-out with characters, not random crashes, and the clue (a little road round the bump) is in every round.
- `script.py` lines and voices (free local voice, no ElevenLabs), `timing.py`, `words.py`; `people.py` then `patch.py` (always re-run patch after export); `cars.js`, `cars2.js`, `phys.js` (side-view physics), `world.js`, `play.js` (rounds, poses, scoreboard, captions), `film.js` (every scene and camera).
- Pictures: `cuts.sh <name> <from> <to>` one still per camera cut; `at.sh <name> t...` stills at exact times (`NOB=1` skips the build). `../prof.mjs` and `../tris.mjs` show what makes a frame slow: the duck crowd and far trees had 7 of 11 million triangles.
- `sound.py` makes all music, engines and effects; `mixcheck.py` checks the voice over the music line by line, `mixcheck.py words a b` the words.
- Render with 4 jobs (about 3 hours, `max_mb: 420` keeps the pieces sharp), then `finish.sh` makes the under-95 MB file. `thumb.mjs` thumbnails, `deliver.py` subtitles.

