# ep07: THE ALTERNATE / CASE FILE 019 (elevator format)

The final cut is 81.0 s at 1080x1920. ElevenLabs **Brian** narrates it (`nPczCjzI2devNBz1zQrb`, `eleven_turbo_v2_5`, stability .45, similarity .75, speed 1.0).

## Structure
- **0 – 9.9 s: the underground containment elevator drop (the `elevator` format, new in ep07).**
  - You ride first-person inside a rusty iron freight cage. Through the scissor-grille bars you see the concrete shaft fly upward.
  - FLOOR -01 to -13 each show a vault creature behind thick containment glass, under a brass name plate.
  - The order is shuffled from a fixed seed (`floors.json`). 3 creatures appear for the first time: Nuckelavee, Flatwoods Monster and Baba Yaga.
  - The motion is a ratchet: the cage surges between floors and drags as each window passes, so every creature gets a glimpse.
  - A Nixie tube indicator ticks down (`-01` … `-14`) under the `LIGHTS OUT FILES` plaque and the `WHICH FLOOR STOPS?` banner.
  - 6.5 s: the emergency brakes screech and the guide rails throw sparks.
  - 7.4 s: the cage slams to a halt at FLOOR -14.
  - 7.5–7.9 s: the bulb stutters out; the Alternate shows in the flicker frames.
  - 7.95 s: in the dark, only his eyes and phone glow while the grille folds open.
  - 8.64 s: the red emergency light comes on with a sub-bass boom and `THE ALTERNATE / CASE FILE 019`.
- **9.9 s on: "You're Leo."**
  - Leo is a night-shift 911 dispatcher.
  - A live HUD shows `● DEC 15 · 02:14 AM` → `02:23 AM` and the location, with chunky white/yellow captions at y=1400.
  - The red wall clock behind Leo matches the HUD minute. It hangs on the far left wall, clear of his head at every zoom.
- **Ending:** the double knocks on the glass door with Leo's own face and the Alternate's grin. Then a 0.5 s pitch-black cut, a distorted knock-knock and a sub-bass boom.

## Studio Quality pass (re-render, Dec 15)
- **Easing:** every camera move, zoom and fade uses a cubic ease-in-out; punch-ins, the hook banner, the HUD and captions use a cubic ease-out. The drop keeps its cosine velocity profile, so the approved floor timing and the cable clicks stay in sync.
- **3-layer parallax:** every story scene is split into a background at 0.3x, a shared haze at 0.6x, the characters at 1.0x and a foreground at 1.4x (desk lip and mug, slats, banisters, door jambs, closet doors, glass, dust motes).
  - Each shot trucks sideways on an eased curve, alternating direction from shot to shot, so the layers slide against each other.
  - Background layers are overscanned 8% so no edge ever shows.
- **Camera:** smooth handheld micro-sway, plus a 2–3° Dutch tilt that eases in with each hit and settles back. The hits are the cage slam, the reveal, the caller ID, the face, "Heavy", the closet door, "Thanks…", the red sensor, each knock and the final boom. While tilted, the frame scales up just enough to hide the corners.
- **Lighting** (`rim.py`):
  - SVG rim-light filters light the edges that face the scene's light source:
    - Leo: console blue from behind, plus red from the wall clock.
    - The Alternate: emergency red and the green of his phone; moonlight or a warm doorway when he is backlit.
    - The caller: blue from her phone.
    - The double: red all round.
  - Soft contact shadows sit under feet, monitors, the phone and the mug.
  - Fog sits between the layers, with vignettes on every scene.
- **Readability:** no clock, sign, plate or HUD text sits behind a head.
  - The `02:14` wall clock moved left (it used to read `92:14`).
  - The CAD map title sits above head height.
  - The near monitors no longer cover the `911 DISPATCH` patch.
  - The double's keys hang clear of the `LEO` tag.

## Voice clean-up
- Six ElevenLabs takes (i02, s01, s03, s07, s13, s15) ended with up to 0.9 s of silence and then a short noise burst. It played as a hiccup: word, gap, "tk", hard cut.
- `el_vo.py` now ends every clip 0.22 s after its last spoken letter, using the alignment, and fades both edges.
- `i03` is pinned to its old start so the intro keeps its timing.
- The music and FX duck under the voice with a slow release, so the bed no longer pumps in the small gaps between words.
- This used the cached audio only: no new requests.

## Files
| file | what |
|---|---|
| `script.py` | lines (`*word*` = yellow caption word), scenes, cameras, HUD clock/location |
| `el_vo.py` | one ElevenLabs request per line, cached in `vo_el/` (never re-requested) → `vo/`, `timeline.json` |
| `est_timeline.py` | placeholder timing for previews before any voice exists (0 credits) |
| `elev_art.py` | the cage, 13 shaft levels + the FLOOR -14 landing, the Alternate, the bulb → `floors.json` |
| `story_art.py`, `story_art2.py` | Leo (calm/fear/talk/frozen/double), the dispatch center and every story scene, split into bg / mid / fg layers |
| `rim.py` | rim-light filters, figure dimming and contact shadows shared by the art modules |
| `build.py` + `engine.js` + `look.css` | drop physics, grille, Nixie, sparks, shots, captions, HUD → `index.html` with `setTime(t)` |
| `audio_mix.py` | every SFX + music synthesized in numpy, mixed with the voice → `mix.wav` (−14 LUFS) |
| `subs.py` | sentence-level `.srt` / `.vtt` |

## Run
```bash
python3 elev_art.py && node render_art.cjs 1 el_frame el_bulb_on el_bulb_off el_floor14 $(for i in $(seq 1 13); do echo el_floor$i; done)
node render_art.cjs 1.5 $(python3 story_art.py) $(python3 story_art2.py) el_alt el_alt_eyes
python3 el_vo.py            # cached: no requests once vo_el/ holds every line
python3 build.py && python3 audio_mix.py && python3 subs.py
for i in 0 1 2 3 4 5; do node render_frames.cjs $i 6 30 0 82.73 & done; wait
```
Encode: two-pass x264 + AAC 128k, `-movflags +faststart`, video bitrate picked to land under 25 MB.
