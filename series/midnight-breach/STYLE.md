# Midnight Breach / Survival Protocol: master look

Approved master look: `gen.py` (Spring-heeled Jack in Cell 13). Shared pieces live in `lib.py`
(defs, the approved Jack head, leap rig, runner rig, captions, ESCAPED stamp, grade); `frames.py` builds test frames.

## Look
- Dark, detailed flat vector art in SVG built from Python: organic Bezier paths, 2–5 px near-black outlines (#040406).
- Layered shading: multi-stop gradients, soft blurred core shadows, rim lights, grain and grime filters on top.
- Moody light only: deep blues and blacks, warm volumetric cones, red alarm light, a vignette on every frame.
- Type: Anton (embedded OFL woff2). Headers white + red (#ff2a2a), thick black outline.

## Format (about 50 s, 9:16)
1. 0–3 s **The Breach**: the vault wheel spins and lands on the cell, with red alarm, the ESCAPED stamp and the "MIDNIGHT BREACH" header.
2. 3–20 s **The Threat**: why it is lethal (with idle breathing, blinks and camera pushes).
3. 20–40 s **Two choices**: A fails fast; B works, based on the real folklore (no invented weaknesses).
4. 40–50 s **Comment hook**: "Would you survive Cell N?" then three cell doors and "comment which cell breaches next".

## Pipeline (100% free)
- Visuals: code-drawn SVG only (`python3 frames.py`, then `node shot.js <abs html> <png>`). Never an image API.
- Voice: local Chatterbox (`work/tts/cbgen.py`), checked with local faster-whisper.
- Test frames (1080x1920 PNG) of the wheel, the choice and the ending are approved before any MP4 render.
- Captions: 1–3 uppercase words, Anton, thick outline, synced to the voice. Camera shake on hits.
