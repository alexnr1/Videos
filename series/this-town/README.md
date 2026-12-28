# In this town... (new format, 28 Dec 2026, on test)

The user's pick from a reel they sent ("same format and style we just change the idea"). Blocky toy people in a bright 3D world, one absurd
rule a whole town lives by, a calm kid narrator, a new shot every 1-3 seconds, **one joke per sentence and you see every joke**.
Full breakdown of the format: `references/README.md`, reference J.

- `town3d.py`: `Doll` (blocky person: faces, hair, hats, beards, `.pose()`, `.tip()` tiptoe, `.say()` mouth), `Dog`, `Giant`, `cottage`, `puff` trees, `cloud`,
  `board` / `card` signs, `Fluff` (feathers always drifting), `sdf` sculpting. The same shape twice shares one mesh, so a town builds in seconds.
- `cap.py`: one-word captions (lime, thick black edge, Fredoka font, OFL licence in `font/`).
- `ep1-giant/scenes.py`: every shot is `f() -> up(u, k)` with u = seconds into the shot and k = 0..1. `SHOTS` sets the lengths; retime it to the voice.
- Render: `cd ../inside-3d; ../../work/b3d/bin/python render3d.py ../this-town/ep1-giant key t t` (final-quality single frames) or `run all`.
  It keeps finished frames in `build/f`: delete that folder after changing a scene.
- Own characters, own jokes, own world every time. Never the Roblox name or logo, never the reference's story, town, animals or lines.
- Every episode needs a different rule, a different giant thing and a different ending.
- AI label: YouTube No, TikTok No, Instagram Yes (cartoon look, AI voice).
