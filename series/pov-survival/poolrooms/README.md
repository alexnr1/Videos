# Can You Escape The Poolrooms? (POV choice survival, three.js 3D)

Original monster: **The Lifeguard** (no reflection; only the water shows where he really is).
Rules: 1. No running. 2. Never swim in dark water. 3. The water never lies.

## Pipeline (work folder: `work/pr`)
1. `entry.js` -> `three.bundle.js` (three r170 + EffectComposer, UnrealBloom, Reflector, RectAreaLight, RoomEnvironment) via
   `node_modules/.bin/esbuild entry.js --bundle --minify --format=iife --outfile=three.bundle.js`
2. Voice: ElevenLabs eleven_v4 (narrator Nathaniel, Lifeguard Lyan) -> `vo/*.mp3`; `whis.py` checks words.
3. `timeline.py` -> `beats.js`, `segs.txt`; `caps.py` -> `caps.json`; `python3 page.py` -> `ep.html`.
4. World: `world_base.js` (renderer, tiles, water shader), `areas.js` (halls A-E, lights, the Lifeguard rig),
   `world_post.js` (bloom + lens), `cam.js` (camera, moods), `story.js` (shots, UI, captions), `sched.js` (sound).
   Layers: 1 = seen directly only, 2 = seen only in reflections (the clue trick).
5. Stills: `node still.js st <times>`; render: `render.sh` (4 workers, 30 fps); audio: `node rec.js audio out/sfx.wav`; `mix.sh`.
