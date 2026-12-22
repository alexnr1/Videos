# How Did Cavemen Survive Winter? (niche: How Ancient Humans Lived)
16:9 YouTube explainer (5:04) + 3 vertical Shorts. Look: firelit Ice Age nights, and facts that come alive as ochre paintings on the cave wall.

- `script.py` is the one script: writes `episode.json`, `cues.json` and the voice lines. `RESEARCH.md` = checked facts.
- **Voice is free and local** (no ElevenLabs credits): Chatterbox-Turbo ONNX. `voice/README.md` has the set-up.
- `world.js` = the look and cast: `wall()` + `pMam pDeer pMan pFire pHand pTxt br pf` (cave paint), `land() shelter() blaze() stone() hide()`,
  `F_()` people (`UG OONA ELD NEO NEA`), `K_()` the kid (`fur:1` = warm outfit), `mammoth bear rabbit louse windy bhouse`, `board()` (the "you'd last" gag), `card()` chapter cards.
- `story1.js`, `story2.js` = the shots. `sched.js` = the whole score in code (frame drums, kalimba, bone flute). `sfx.json` = 2 ElevenLabs effects (10 credits).
- Build: `script.py` -> engine `words.py` -> `build.py` -> `still.mjs` -> `bed.mjs` + `mix.py` -> `render.mjs` -> `qa.py` -> `deliver.py`; then `thumb.mjs` and engine `shorts.mjs`.
