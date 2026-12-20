# Midnight Breach: Samara

9:16 roulette horror (1:46) in the reference-A format: a containment-cell reel spins through 57 code-drawn monsters,
nearly stops on EMPTY, lands on SAMARA, tilts up her height chart, then one long second-person story with a twist.

Story: you clear out Grandma's attic, find an unlabelled tape, watch it, the phone rings ("Seven days").
Days 1–7 (static, wet footprints from the TV, your photos blur while Grandma's stay sharp), midnight: she crawls out
of the TV. Twist: Grandma watched it first and left it for you; she holds the copy, Samara passes her by.

- `page.py`: live SVG page (reel cells from `series/midnight-breach/characters/busts.py`, reveal, TV, items, overlays).
- `sets.py`: attic, living room and dark sets. Rigs: kid (`helpers.js`), Samara standing/crawling and Grandma
  (`series/midnight-breach/characters/samara.py`).
- `story.js`: every shot, timed to the narration words (`words.py` -> `wt.json`, `caps.py` -> captions).
- `sched.js`: synth sound (reel clacks, drone, heartbeats, stingers, music box); `mix.sh` adds the ElevenLabs voice
  (Nathaniel C narrator, Lyan for "Seven days") and ElevenLabs SFX (CRT static, phone, VHS, water, crawling, attic).
- Build `bash build.sh`, stills `node still.js <dir> t...`, render `bash render.sh` (after `node rec.js audio out/sfx1.wav` and `bash mix.sh`).

Working folder (layers, voice, SFX): `work/rsam/` (git-ignored).
