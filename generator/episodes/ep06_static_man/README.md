# ep06 — THE STATIC MAN / CASE FILE 011 (thriller format)

108.8 s, 1080x1920, narrated by ElevenLabs **Brian** (`nPczCjzI2devNBz1zQrb`, `eleven_turbo_v2_5`, stability .45 /
similarity .75 / speed 1.0), the user's choice for this episode: a calm late-night storyteller.

## Structure
- **0 – 10.9 s: live 3D flashlight corridor.**
  - A CSS-3D world (`engine.js`): the camera walks down a yellow-striped containment hall.
  - 16 cells: 15 vault creatures as camera-facing billboards, plus the burned-out, redacted plate of the empty cell.
  - A gloved flashlight hand sweeps the cells while the LIGHTS OUT FILES plaque stays on top.
  - About 5.4 s: a 2 s ratchet buildup, then the lights cut to black at 7.5 s.
  - 9.0 s: static tendrils grow across the floor in the beam.
- **10.9 s: THE STATIC MAN / CASE FILE 011.** Sting and bass drop; the face is cycling TV snow; no caption over the card.
- **12.1 s on: "You're Marcus."**
  - A live HUD pill (`LIGHTS OUT FILES · CASE 011`, `● DEC 14 · 11:48 PM`, location) ticks minute by minute (`script.HUD`).
  - Chunky white/yellow Anton all-caps captions at y=1400.
  - A new picture every ~2–3.5 s: long lines cut on a sentence break to an ALT shot.
- **Ending: the head fake, then the twist.** A 0.5 s black cut, a static burst + sub-boom with his face, then black.

## Files
| file | what |
|---|---|
| `script.py` | lines (`*word*` = yellow caption word), scenes, cameras, HUD clock/location |
| `el_vo.py` | one ElevenLabs request per line, cached in `vo_el/` (never re-requested) → `vo/`, `timeline.json` |
| `est_timeline.py` | placeholder timing for previews before any voice exists (0 credits) |
| `cells.json` | the corridor lineup (left/right walls, breached cell, fresh creatures) |
| `corridor_art.py` | floor/ceiling/cell/bay/end-wall textures, vault billboards, the flashlight hand |
| `story_art.py`, `story_art2.py` | the reveal, Marcus (calm/fear/hiss/relief) and every story scene |
| `build.py` + `engine.js` + `look.css` | shots, captions, HUD, transitions → `index.html` with `setTime(t)` |
| `audio_mix.py` | every SFX + music synthesized in numpy, mixed with the voice → `mix.wav` (−14 LUFS) |
| `subs.py` | sentence-level `.srt` / `.vtt` |

## Run
```bash
python3 corridor_art.py && node render_art.cjs 2 c_floor c_ceil c_ceil_off c_front c_front_open c_back c_back_static c_end hand
node render_art.cjs 1 $(cd art && ls cell_*.svg | sed 's/.svg//')
node render_art.cjs 1.5 $(python3 story_art.py) $(python3 story_art2.py)
python3 el_vo.py            # cached: no requests once vo_el/ holds every line
python3 build.py && python3 audio_mix.py && python3 subs.py
for i in 0 1 2 3 4 5; do node render_frames.cjs $i 6 30 0 108.83 & done; wait
```
Encode: two-pass x264 `-b:v 1600k` + AAC 128k, `-movflags +faststart` (≈ 23 MB for 108.8 s; the user allowed up to 25 MB).
