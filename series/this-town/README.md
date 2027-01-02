# In this town... (new format, 28 Dec 2026, on test)

> **Read `references/README.md` section Q first: that is the level every town video has to reach (user, 30 Dec 2026).**
> New town videos use the ink-toy look: `series/pov/town.js` (blocky people with acting faces) on the POV drawing engine. First one: `series/pov/ep20-shadows/`. Second: `series/pov/ep21-lies/` (every lie makes you one centimeter shorter).

The user's pick from a reel they sent ("same format and style we just change the idea"). Blocky toy people in a bright 3D world, one absurd
rule a whole town lives by, a calm kid narrator, a new shot every 1-3 seconds, **one joke per sentence and you see every joke**.
Full breakdown of the format: `references/README.md`, reference J.

- `town3d.py`: `Doll` (blocky person: faces, hair, hats, beards, `.pose()`, `.tip()` tiptoe, `.say()` mouth), `Dog`, `Giant`, `cottage`, `puff` trees, `cloud`,
  `board` / `card` signs, `Fluff` (feathers always drifting), `sdf` sculpting. The same shape twice shares one mesh, so a town builds in seconds.
- `cap.py`: one-word captions (lime, thick black edge, Fredoka font, OFL licence in `font/`).
- `ep1-giant/scenes.py`: every shot is `f() -> up(u, k)` with u = seconds into the shot and k = 0..1. `SHOTS` sets the lengths; retime it to the voice.
- Render: `cd ../inside-3d; ../../work/b3d/bin/python render3d.py ../this-town/ep1-giant key t t` (final-quality single frames) or `run all`.
  It keeps finished frames in `build/f`: delete that folder after changing a scene.
- Own characters, own jokes, own world every time. Never the Roblox name or logo, never the reference's story, town, animals or lines.
- Every episode needs a different rule, a different giant thing and a different ending.
- AI label: YouTube No, TikTok No, Instagram Yes (cartoon look, AI voice).

## Making an episode, in order
1. One ElevenLabs take of the whole script ("Adam", see the voice note below, about 430 credits) saved as `voice.mp3`.
2. `voice.py`: makes the voice younger (up 4 semitones), tightens the pauses, checks every word, writes `timing.json` (words and shot starts). `scenes.py` reads its shot lengths from there.
3. `sound.py`: all music and effects in code, one sound per joke, and the mix.
4. Look at each shot at its start, middle and end, then the full render (about 6 s a frame, 2.5 hours, delete `build/f` first).
5. `finish.py <ep>`: captions, sharpening, sound, subtitles.

**Frame rate:** this style is made at 60 fps (user, 28 Dec 2026): `FPS=60 render3d.py ../this-town/<ep> run <shot>` writes `build/f60`, then `FPS=60 finish.py <ep>`. 24 fps looked laggy on fast camera moves.

**The voice everyone uses (looked up 28 Dec 2026):** no creator has confirmed it; the usual answer is ElevenLabs stock voice **Adam** (`pNInz6obpgDQGcFmaJgB`) sped up like a tape so it also goes higher.
Measured against the reference recording: Adam at 1.2x is the closest (0.76, the reference against itself 0.87), Chris (`iP95p4xoKVk53GoZ742B`) 0.70, our Johnny Kid 0.64. The reference talks at 226-263 words a minute, little silence.
Recipe: `asetrate=48000*1.2,aresample=48000`, then short pauses. **The user picked Adam (28 Dec): use it for every town video.** Ep 1 has it: `ep1-giant/voice_adam.py` fits a new recording to a finished
picture (phrase by phrase) and moves the captions, so no new render is needed. For a new episode, record Adam first, let `voice.py` make the timing from it (no slowing down, 226+ words a minute) and build the picture on that.
Credits left: about 345 until 14 Jan (a full script is about 430), so ep 2 used a 640-letter script (320 credits). About 25 left until 14 Jan: the next town video needs a free voice or has to wait.

## Ep 2: the counting town (`ep2-count/`, 29 Dec 2026), a scary one
41 people are counted at nine every night, then there are 42. The boy telling it is the extra one and never works it out.
- Clues to keep right if anything is re-rendered: everybody has a number on the chest, a lantern and foggy breath, **he has none of the three**; no plate; not in the family photo; the drawing.
- Scary version of the format: a slower voice (about 120 words in 62 s), silence where the joke would be, the number that goes wrong, last 8 s without words.
- `scenes.py` has its own night kit: `thouse` (crooked timber houses), `tower`, `Fog`, `Breath`, `lantern`, `Board` (flip card), `bedset`, `hallway`, `kitchen`, `crowd`.
- `voice.py` builds the timing from the one take with a pause for each line (`PL`), plus the townspeople's numbers from the free voices (`people/`).
- `STEP=2` in `render3d.py` renders every other frame first (a complete 30 fps video to check), then run again for the rest. About 6 s a frame.
- Everybody has their own number (`nm()`): 23 is always Mister Pim, 1 Dad, 41 Mum, 36 the bearded man. Viewers hunt for clues, so check numbers before a render.
- `render60.sh <shots>` renders in two passes; after the 2 h shell limit start it again, it carries on.

## What the best one we have seen does (user's reel, 30 Dec 2026: 1.9M views on a brand-new page's first video)
A town where people look like whatever their parents drew. Notes on the craft only: never use its rule, people, town, objects or ending.
- **It is a sad story, not a joke list.** The rule gets 9 seconds, the rich get 8, and from 0:18 it is all one boy, his mum and one thing he wants.
- **The rule is really about love.** The boy is laughed at because of something his mum did as well as she could. Everybody watching has felt that.
- **One small mystery is planted and never explained** (something the mum always hides). It is the reason for the comments and for the second video.
- **The rule's weak point is told early, as a boring fact** (0:07), and then it causes the disaster at 0:58. Clue first, payoff at the end.
- **He gets what he wants, and it hurts the person he did it for.** Then it all goes wrong in front of everyone, and it stops on the worst second.
- About 185 words a minute, calm voice, short plain sentences ("One sheet of paper. One night. No second try."), a new picture every 1.5 to 3 s, one or two words on screen.
- Look: soft daylight, real cloth and wood textures on blocky toys, big shiny eyes, close-ups of hands doing things. The first picture is a pencil touching paper.
- **For our next town story:** one kid, one person they love, one thing they want, a weakness told early, one secret left open. Jokes only in the first 15 seconds.

## Ep 3: the cat town (`ep3-cat/`, 30 Dec 2026), the bright 3D look the user asked for
A funny one: the user sent a page of giant fluffy animals over tiny toy towns and said "i mean this". Bright, shiny, saturated 3D, **no ink lines**.
- `cat3d.py`: one furry cat (`sit`, `stand`, `curl`) with real hair strands, eyes that follow, lids, ears, paws that reach a point, tail. Coat is cached in `build/cache`. Copy `furry()` for another animal.
- `world.py`: the whole town on one map (bowl, hall, school, church, water tower, lighthouse, post office), people with bells on their collars, clouds, forest. Houses block low cameras: use `clear=[((x, y), radius)]`.
- `scenes.py`: 50 shots, `S0[name]()` gives `up(seconds, 0-1)`; `st.py <outdir> <height> name:.3,.9` renders quick stills by shot name, `sheet.py` joins them.
- `render60.sh`: SPP=3 looks the same as 5 and takes half the time (about 6 s a frame, 8 hours in all on 4 cores).
- Voices are free (Chatterbox); sound in code (`sound.py`) apart from one real meow (ElevenLabs, `build/meow.wav`).
- The joke pays off with early facts: the bowl, the lighthouse that is off, "nobody moves a sleeping cat, that's the law".
- Lessons from the finish: check caption spots against signs and faces (`CAPY` per shot); `finish.py` now keeps the file under 95 MB by itself; from high up a grey seam shows where sea meets sky (lake shot, painted out by hand), so give the sea a far edge the colour of the horizon next time.

## Ep 5: the dog town (`ep5-dog/`, 1-2 Jan 2027), the animal look with a strong story
The user's ask: "one of those animals ones where they live on it and it has a strong story". Biscuit, a dog the size of a mountain, has walked for sixty years; her collar tag turns out to be Grandpa's gold table.
- `dog3d.py`: one furry dog (`stand`, `lie`, `walk`, `neck`, `look`, `eyes`, `ears`, `mouth`, `wag`, `paw`). `place.py`: the town on her back, the ear house, the tail, day and night.
- Early facts that pay off: the round gold table, the lamp in the ear, "nobody builds on the tail", "almost home, girl".
- Same render as ep 3: `render60.sh` (about 6 s a frame, 8 hours, start it again after each 2 h limit), then `FPS=60 finish.py ep5-dog`.
- Needs about 7 GB for the frames: delete an older episode's `build/f60` first (only once its video is pushed).
- Lesson: check the emotional shot at full size before the long render. The first hug had her turned away and washed pink; both faces turned a little to the camera, closer, with half the light, fixed it.
