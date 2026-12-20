# Midnight Breach: The Wendigo (sources)

Grandma's log cabin in a blizzard. Clue: Grandma only ever calls you "Pumpkin"; the one by the fire says your real name,
so it is the Wendigo, and the real Grandma is the voice outside. The door carving ("When it calls your name... don't...")
points at it.

- `script.json`: narration (Nathaniel C) + Grandma's lines g1-g3 (Michelle C), ElevenLabs eleven_v4.
- `sets.py`: exterior, interior (fireplace, window, beam), carved door, treeline, view through the window, log wall.
- `page.py`: reel + reveal, live items (fire, table, rocking chair, window frame, carving, sampler, lantern, snow, dust).
- `story.js`: every shot, timed to the voice word stamps. Rig: `series/midnight-breach/characters/wendigo.py`.
- `sched.js` + `mix.sh`: synth bed + ElevenLabs SFX (wind, fire, knock, rocking chair, bones, growl, claws).
- Work folder was `work/kram`; build with `build.sh`, stills with `still.js`, render with `render.sh`, then `mix.sh`.
