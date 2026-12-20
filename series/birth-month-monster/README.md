# Your Birth Month Picks Your Monster

95 s vertical horror list at Camp Hollow Pines: twelve kids, twelve monsters, one rule each; five months reach sunrise.
Delivered: `videos/2026-12-20-birth-month-monster/`.

Pipeline (run inside `work/bmm/`, with `series/midnight-breach/` for `lib.py`, `characters/`, and `work/months/sound.js`, `work/fullnight/fsched.js`):
1. `script.json`: narration (ElevenLabs, Nathaniel, eleven_v4), clips `vo/c1-c6.mp3`; `whis.py` checks them and writes `vo/whisper.json`.
2. `timeline.py`: segments at tempo 1.1 into `beats.js` and `segs.txt`; `caps.py` builds `caps.json`.
3. `sets.py` / `layers.py` / `ras.js`: backgrounds; `cast2.py`: Siren Head, Slit-Mouthed Woman, Bloody Mary and the 12 month kids.
4. `build.sh`: builds `ep.js` and `ep.html` (page.py); `story.js` is the shot list, `sched.js` the sound.
5. `render.sh` (4 workers + `node rec.js audio out/sfx1.wav`), `mix.sh` (VO + SFX, -14.5 LUFS).
