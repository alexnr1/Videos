# ep07 — KUCHISAKE-ONNA / CASE FILE 012 (cold-open story)

103.65 s, 1080x1920, 19.0 MB. Narrated by ElevenLabs **Brian** (`nPczCjzI2devNBz1zQrb`, `eleven_turbo_v2_5`,
stability .45 / similarity .75 / speed 1.0). The name is spoken as "Koochee-sah-keh Onna" (`el_vo.py` `SAY`); captions keep the real spelling.

## Format: no intro
- No corridor or title card: frame 1 is the story (hook → "Ten minutes earlier" with a tape-rewind glitch → encounter → the rumor → the answer → home → twist).
- Live HUD pills (`LIGHTS OUT FILES · CASE 012`, clock, location) and the usual yellow/white Anton captions.
- **One picture per line, built for that line** (`script.py` names the scene, `build.py` `SCENES` lists its layers).
  - One street, drawn in true perspective (`kart.Cam`), so every street shot agrees: lamp, vending machine, poles, walls.
  - Ren and the woman each come from one drawing function, so they look the same in every shot.
  - The rumor is shown as pencil sketches in a classmate's notebook, so it never reads as the real street.
- Ending: Ren tells Mom "yes"; she heard it through the door. A 0.5 s black cut, then the scissors snip and boom with her slit smile in the peephole.

## Files
| file | what |
|---|---|
| `script.py` | lines, scene + camera per line, HUD clock/location |
| `kart.py` | drawing kit: the street, the woman (full + close-up + slit mouth), Ren (bust, back, full), phone hand, scissors |
| `kscenes.py` | every scene's layers → `art/*.svg` |
| `build.py` + `engine.js` + `look.css` | shots, captions, HUD, blink/sweep/rewind transitions → `index.html` with `setTime(t)` |
| `el_vo.py` | one ElevenLabs request per line, cached in `vo_el/` (never re-requested) → `vo/`, `timeline.json` |
| `audio_mix.py` | all SFX + music synthesized in numpy (rewind, phone, scissors, pencil, door, lock...) → `mix.wav` (−14 LUFS) |
| `subs.py` | sentence-level `kuchisake.srt` / `.vtt` |

## Run
```bash
node render_art.cjs 1.5 $(python3 kscenes.py)
python3 el_vo.py            # cached: no requests once vo_el/ holds every line
python3 build.py && python3 audio_mix.py && python3 subs.py
for i in 0 1 2 3 4 5; do node render_frames.cjs $i 6 30 0 103.65 & done; wait
ffmpeg -framerate 30 -i frames/f%05d.jpg -c:v libx264 -preset slow -b:v 1330k -pass 1 -pix_fmt yuv420p -an -f mp4 /dev/null
ffmpeg -framerate 30 -i frames/f%05d.jpg -i mix.wav -c:v libx264 -preset slow -b:v 1330k -pass 2 -pix_fmt yuv420p \
  -c:a aac -b:a 128k -af "lowpass=f=15500,alimiter=limit=0.7:level=false" -movflags +faststart -shortest kuchisake-9x16.mp4
```
