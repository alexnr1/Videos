# Midnight Breach / Survival Protocol: master look

Approved master look: `gen.py` (Spring-heeled Jack in Cell 13). Shared pieces live in `lib.py`
(defs, the approved Jack head, leap rig, runner rig, captions, ESCAPED stamp, grade); `frames.py` builds test frames.

## Look
- Dark, detailed flat vector art in SVG built from Python: organic Bezier paths, 2–5 px near-black outlines (#040406).
- Layered shading: multi-stop gradients, soft blurred core shadows, rim lights, grain and grime filters on top.
- Moody light only: deep blues and blacks, warm volumetric cones, red alarm light, a vignette on every frame.
- Type: Anton (embedded OFL woff2). Headers white + red (#ff2a2a), thick black outline.

## Characters: one house style, a big cast
- A large rotating cast (monsters, historical figures, guards, survivors, legends), not one mascot.
- Every character matches Jack's look: sharp angular silhouettes and jawlines, desaturated colours, deep shadows,
  dramatic rim light. Never goofy cartoon faces or bright clip-art colours.
- Every character goes into `characters/` (one module each, listed in `characters/README.md`) for reuse.

## Format (60 s, 9:16): no wheel, no single-cell intro
1. 0.0–2.5 s **All-monsters lineup**: every character of the episode on screen at once under storm clouds and
   spotlights (`work/cells/hookgen.py` `lineup()`: 3 or 4 slots, name tag + HUNTER/PROTECTOR role each),
   with a sub boom, a thunder crack and a rapid zoom punch. Small top header only while the lineup is up.
2. 2.5–10 s **Punch-ins**: one 1.5–2 s cut per character (wide, then a closer sub-cut) while the narrator says who
   hunts you, who defends you and what happens if you pick wrong. Ends on the eyes opening in the dark.
3. 10–60 s: the story, cuts at most about 2 s, camera shake on every hit.
- Every rig moves all the time: wings flap, arms and claws rake, jaws snap, breathing and bobbing, eyes blink and
  glow, coats sway. No frozen statues (rig parts are `{P}_{part}` groups posed per frame in `hook.js`).
- Captions: 1–2 words, white with red danger words, centred at y=1300. No permanent banners near them.
- Sound: dark drone bed, a whoosh into every cut, sub booms and thunder on hits, rig foley (flaps, snarls, snaps).

## Pipeline (100% free)
- Visuals: code-drawn SVG only (`python3 frames.py`, then `node shot.js <abs html> <png>`). Never an image API.
- Voice: fast and energetic. edge-tts (`en-US-AndrewNeural`, +18%, -4Hz) when the network allows
  speech.platform.bing.com; otherwise local Kokoro `am_fenrir` at speed 1.18, pitched down slightly
  (`asetrate=23280,aresample=24000,atempo=1.072`). Local Chatterbox for slower episodes. Always checked with faster-whisper.
- Test frames (1080x1920 PNG) of the lineup, a punch-in and the ending are approved before any MP4 render;
  then a 10 s `hook_10s.mp4` is approved before the full 60 s episode.
- Captions: 1–3 uppercase words, Anton, thick outline, synced to the voice. Camera shake on hits.
