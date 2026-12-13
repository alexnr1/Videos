# ONE RULE: series style and pipeline

Second-person folklore horror Shorts (9:16). One legend, one rule, "you" break it. Every visual is drawn in code;
no image APIs (see `CLAUDE.md`).

## Look
- Flat 2D vector shapes, **bold dark outlines 2–4 px** (`#0b0d14`), two-tone shading per shape (base + shadow side),
  rim light from the scene's key light.
- Night palette: navy `#070b1c`→`#22305e` skies, deep shadows, warm lamp pools `#ffc76a`, fog bands, film grain,
  vignette. The legend's colour is the only saturated colour on screen (Jenny: duckweed green + yellow eyes).
- Danger red `#ff3b30` for highlights, rings and key caption words only.

## Rigs (`rigs.js`)
Each character is a rig: `{ parts: head, eyes, mouth, torso, armL, armR, legL, legR }` drawn in that order,
driven by one state object per frame:
`{ x, y, s, facing, breath, blink, look:[x,y], mouth (0–1 open), expr, armL/armR: hand targets (IK),
legPhase (run/walk cycle), lean, shake }`.
- Idle: breathing (torso scale 1±1.5 %), blink every 2–4 s, slight sway.
- Run: 2-bone IK legs on a phase cycle, arms counter-swing, body bob and lean.
- All motion eased (`sm`, `outQ`, `outBack`); no linear moves except camera drift.

## Pacing
- **0–2 s hook:** fast zoom (1.0→1.6 in 0.6 s) onto the danger, red pulse ring on it, top header
  `ONE RULE` + the rule in one line.
- **Captions:** Anton, uppercase, 1–3 words per pop, centred at y≈650/960, 10 px black outline + shadow,
  scale-pop 1.18→1.0 in 0.12 s, keyword in red. Timed from word timestamps of the voice.
- Cuts land on voice-line starts; camera shake (3–9 px, decaying) on grabs, reveals and hits.
- 45–55 s, end card: "WOULD YOU HAVE SURVIVED? COMMENT YES OR NO" + "pick the next legend".

## Pipeline
1. `script.json`: lines, caption chunks, scene per line.
2. Voice: Google TTS (Gemini) per line → `vo/lNN.wav` (paid: state the calls first).
3. Word timings: local `faster-whisper` (free, CPU) on each line → `words.json`.
4. `assemble.py`: trim, place lines with dramatic gaps → `vo_full.wav` + `vt.json`.
5. `build.py`: engine head + `rigs.js` + scene file + sound schedule → `episode.html`.
6. Contact sheet (`shootp.js` + `sheetp.py`) → fix → `record.js` → mix voice + SFX
   (loudnorm −14.5 LUFS, limiter, peak ≤ −2 dBFS) → QA silence/loudness → commit.
