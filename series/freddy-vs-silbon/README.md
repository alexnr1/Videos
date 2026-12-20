# Freddy vs El Silbón (9:16, 88 s)

Sources for `videos/2026-12-20-freddy-vs-silbon/`. Work folder was `work/frsb/` (copied from `work/sbkid`).

- `opener/`: saviour/monster wheel opener (0–9.2 s)
- `sets.py` → `layers.py`: code-drawn sets (porch, yard, boiler room, sky)
- `engine_top.js + helpers.js + story.js + engine_bot.js` → `build.sh` → `ep.html` (via `page.py`)
- `render.sh` renders frames, `sched.js` makes the SFX, `mix.sh` mixes VO (ElevenLabs, Nathaniel)
- Final audio got an extra limiter (limit 0.62) so the AAC peak stays under -2 dBFS
