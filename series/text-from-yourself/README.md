# The Text From Yourself

9:16 horror story (2:53) in the "choice + rules + chat bubbles" format. Everything is code-drawn (SVG, rendered by Playwright).

- `sets.py`: ten house sets (bedroom, wardrobe, desk, landing, bathroom, door, window, roof, street, wardrobe inside), rasterised by `layers.py` + `ras.js`.
- `page.py`: the live page: kid rig, "him" rig (grey hoodie + iPad), scene items, phone/iPad chat UI, choice cards, HUD (battery, police timer, "which one is you" meter).
- `story.js`: ~60 shots synced to the voice (`timeline.json`, built by `seq.py` from the ElevenLabs takes).
- `sched.js`: synth sound layer; `mix.sh` adds the voice and ElevenLabs SFX, ducks, loudness -14.5 LUFS.
- Build: `bash build.sh`, test stills `bash shots.sh <dir> <cols> t...`, render `bash render.sh`, then `bash mix.sh`.

Working folder (with layers, voice and SFX): `work/txt/` (git-ignored).
