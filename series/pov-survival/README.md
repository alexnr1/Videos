# POV Survival (3D, low-poly horror-game look)

Interactive first-person survival nights: 4 choices per night, each with a fair clue planted earlier (rules on the wall,
"taller than the pines", sound, water), a 3-2-1 countdown, the wrong picks shown as quick deaths, then the right one.
Score pips (SURVIVED 0/4) and an end card asking viewers to comment their score.

Pipeline (`night-1/`, work folder `work/n1/`):
1. `script.json` narration (ElevenLabs Nathaniel + the monster's mimic lines in Lyan), checked with `whis.py`.
2. `timeline.py` builds beats (tempo 1.05, countdown gaps) -> `beats.js`, `segs.txt`; `caps.py` -> `caps.json`.
3. `world.js`: three.js scene (cabin, woods, lake, dock, canoe, Siren Head rig, first-person hands), all modelled and textured in code.
4. `story.js`: shots, choice cards, countdown, banners, stamps, captions. `page.py` inlines three.js (npm `three@0.170.0`) + SVG overlay.
5. `render.sh` (4 workers, Chromium SwiftShader WebGL, 540x960 pixel-scaled to 1080x1920), `rec.js audio`, `mix.sh` (mimic voice is pitched, filtered and echoed).
