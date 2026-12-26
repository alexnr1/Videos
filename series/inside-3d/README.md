# Inside 3D: realistic 3D body shorts (new format, 25 Dec 2026)

The user asked for a style we had never tried, with the best chance to go viral. This is it: real 3D (Blender Cycles, all from code),
inside the body, a calm narrator, 30-45 seconds, one "what happens if" question. Not the cartoon POV style, and not a kids' look.

- `kit3d.py`: camera, lights, flesh, metal, x-ray skin, tubes. `tex.py` paints the vein texture once (live noise was ten times slower).
- `epN/scenes.py`: every scene is `f() -> update(t)`; `CUT` lists when each is on screen. `epN/sound.py`: effects and score in code.
- Set-up: Python 3.13 venv in `work/b3d` with `bpy==5.2.6 numpy scipy scikit-image pillow`.
- Order: `voice.py` (narration to words), `tex.py epN/build/flesh.png` (full path), `render3d.py epN small <dir> t t t` for quick looks,
  `render3d.py epN still <dir> t t` for proper looks, `render3d.py epN run all` (about 12-17 s a frame on 4 cores, so 36 s of video is
  about 3 hours; it carries on where it stopped), `sound.py`, `finish.py epN test t t`, `finish.py epN`, `qa3d.py epN` and `wordcheck.py` on the result.
- Run one render at a time: it uses every core.
- What makes it look real: something big and wet close to the lens, metal that mirrors the scene, shallow focus, veins, strong side light.
- Keep it honest and not gory: facts checked, "get medical help" in the text, dark tissue but no blood.
- Under a minute, so TikTok does not pay for these; they are for reach. If the first one does well, make the next ones 61 seconds.
