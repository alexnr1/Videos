# POV: true stories where it happens to YOU

Format of reference H (`references/H-pov-diabetes/NOTES.md`): first person, your own hands in the shot, place + date + clock on top, one falling or rising number on the left,
one or two short sentences per shot with one key word in a red box, eyelid blinks between days. **No narrator, so no voice credits.** 55-70 s.

- `kit.js`: three.js world with hand-inked outlines (edges found from depth and normals, slightly wobbling), toon shading, `person()` (modular rig: head, face canvas, arms and legs with IK, hats), `myHand()` (your hands, camera space), `eye()` camera, `lidsAt()` blink, the HUD and boxed captions, snow, breath, flying dirt.
- `build.py <episode>`: `beats.json` (id, length, place, clock, number, caption; `*word*` = red box, `|` = new line, `blink`) -> timing + page. Set-up once: `mkdir -p work/pov && cd work/pov && npm init -y && npm i three@0.170.0 @fontsource/baloo-2`.
- Then the shared engine: `still.mjs`, `sweep.mjs`, `bed.mjs` + `mix.py`, `render.mjs`, `qa.py` in `series/midnight-breach/engine/`. A frame takes about 1-1.5 s here (software 3D), so a 67 s video renders in roughly 10-15 minutes.
- The number's name ("YOUR FEAR") is in `overlay()` in `kit.js`; change it per story.

## Episodes
1. `ep1-christmas-truce`: the Christmas truce, 1914. The last shot explains the first one (someone out there is aiming high too).

## Ideas (check the facts first)
The last hour of Pompeii; the Halifax explosion telegraph operator (1917); a ship's cook on Shackleton's *Endurance*; the first person to get insulin is reference H's story, so not that one.
