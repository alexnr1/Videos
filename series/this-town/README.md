# In this town... (new format, 28 Dec 2026, on test)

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
Credits left: about 345 until 14 Jan (a full script is about 430), so the next one needs a shorter script, a free voice, or to wait.
