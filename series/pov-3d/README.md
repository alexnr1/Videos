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

## User's feedback on episode 1 (26 Dec 2026): "not bad, but it needs more detail, it could have been longer"
Ep 1 stays as it is. For every next one (zombie outbreak first):
- **More before it happens:** still open on the hook (danger in the first 2 s), then 10-12 s of small signs that something is wrong, not one calm view.
- **More POV inside the shelter / hiding place:** the climb down hand over hand, landing, locking the wheel, finding the torch, opening a can, writing on the wall, listening at the door, hands shaking. Your hands do something in nearly every shot.
- **More detail:** props to notice, things moving in the background, clues that pay off later.
- **Length about 80-90 s** if every second has something new happening. Count about 5 hours of rendering.

## People and houses (new for episode 2)
- `human3d.py`: real-looking people from the **MakeHuman CC0** core assets (body shapes, skins, hair, clothes, skeleton), read straight from the data files in `work/mh/` (git-ignored).
  Setup on a new machine: clone `makehumancommunity/makehuman` with `add_repo`, plus the CC0 asset packs from its site. **Never use its `data/animations` (AGPL)**; all movement here is our own code.
- `Human(sex, age, clothes, hair, shoes, tint, dead, shapes, seed)`; `dead=1` = grey blotchy skin and milky eyes; own hands with 5 working fingers; `sick` = dead skin that spreads from the bite.
- `home3d.py`: painted textures (brick, boards, road, paper), street house, car, curtains, candle, screens, two-bone arm reach, run / zombie-run / stand poses.
- Zombies: tilt the head, hang one shoulder, keep the arms different lengths; never let their eyes glow much. A face straight at the lens beats a crowd.
- Through a mirror or a spyhole things look far smaller than you think: move them closer and test.
- `render3d.py <ep> key t t t` renders only those final-quality frames: check them before the long render.
