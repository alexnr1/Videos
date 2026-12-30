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

## Next ideas
A slide that gets longer, a swing that gets higher, a lift that never stops going down, a trampoline that doubles every bounce, a wave that doubles. Change the place, the joke and the ending each time.
