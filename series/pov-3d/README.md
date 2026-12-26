# POV 3D: realistic first-person films (Blender Cycles, made in code)

Seen through your own eyes: gloves in frame, handheld camera, real light. Main accounts. No narrator, only voices inside the story.
Uses the pipeline of `series/inside-3d/` (render3d.py, finish.py, qa3d.py); `world3d.py` here adds the outdoor kit:
painted skies, grass, trees, terrain, gloves with poses, running person, hatch, phone.

## Run (from `series/inside-3d/`, Blender venv = `work/b3d`)
```bash
../../work/b3d/bin/python -W ignore render3d.py ../pov-3d/ep1-hatch small /tmp/out 1 23 45   # quick looks, ~4 s each
../../work/b3d/bin/python -W ignore render3d.py ../pov-3d/ep1-hatch run all                  # every frame, resumes
../../work/b3d/bin/python ../pov-3d/ep1-hatch/sound.py && python3 finish.py ../pov-3d/ep1-hatch && python3 qa3d.py ../pov-3d/ep1-hatch
```

## Learned on episode 1
- Never call a mesh attribute `heat` (or density, flame, temperature): Cycles keeps those names for smoke and reads 0.
- Fast denoise prefilter and no light tree: same look, half the render time.
- Hands must grip along the object; test every hand moment on its own frame.
- Tiny dark eyes only on far people; a dark mouth looks like a skull.
- `episode.json` can hold `texts` (timed story text), `timer` (countdown) and slow flashes `[time, strength, decay]`.
- No real place names and no real alert tones. AI label = Yes on every app (it looks realistic).
- No flicker faster than 3 a second (qa3d.py checks it). `zoom`, `lift`, `cap_move` and `maxrate` in `episode.json` fix shots without a re-render; 65 s needs `maxrate` 10700k to stay under 95 MB.
- A background run stops after 2 hours: start the same command again, it carries on.
