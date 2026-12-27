# Blocks: our own block-world physics videos

"Which mob survives?" type videos. Everything is ours: pixel textures, mobs, map, sound. **Never use Minecraft's textures, mobs that are
only theirs (creeper, enderman), its name or logo in the video or as a hashtag that looks official.**

**Fast:** the light is baked once (about 3 min), each fall is simulated in 0.1 s, a 62 s video renders in about 5 minutes.

How to make one (from `series/blocks/`, python = `work/b3d/bin/python -W ignore`; needs `pip install mujoco` in it):
1. `epN/world.py`: the map, block by block. `export.py epN 96` bakes map and light, then `relight.py epN`.
2. `epN/cast.py`: tries many seeds per mob; pick falls that tell a story. **Every mob gets a different ending** (YouTube's "same outcome" rule).
3. `epN/direct.py <mob>` keeps the chosen fall, then `direct.py pack`.
4. `epN/film.js`: timing, camera, hearts, words. Test pictures: `python3 build.py epN && node still.mjs epN <out> 0.2 13.2 ...`; `still.mjs epN info` writes the times.
5. `epN/sound.py`: all music and sounds on the picture times (voice take and 5 small ElevenLabs sounds in `assets/`); copy `build/mix.wav` to `build/final.wav`.
6. `build/timing.json` from `info.json`, then `node ../midnight-breach/engine/render.mjs epN --jobs 4`.

Rules that worked: danger in frame one, each run starts on the mob's face, camera follows with leaves cut away in front of it,
1.2 s from a death to the next start, one near miss, one surprise (the chicken flies), last frame = a question to argue about.

`mobs.py` also has `loose()`: body parts that come off and fly on their own. `../ragdoll/` is an earlier realistic version (parked).
