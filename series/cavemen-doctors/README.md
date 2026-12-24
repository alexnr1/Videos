# How Did Cavemen Survive Without Doctors? (You'd Never Last, 16:9)
Free local voice, all sounds and music made in code (no ElevenLabs), hand-coded cartoons. E = `../midnight-breach/engine`.
1. `python3 script.py` writes episode.json, cues.json (names in `cuelist.py`) and the voice lists in `work/tts/`.
2. Voice: `cb2.py` (see `../cavemen-winter/voice/README.md`), then `voice.sh [line]` -> `assets/vo/`, then E `words.py`.
3. `world.js` (jungle, steppe, cave clinic, orangutan, croc, skull, chart), `story1.js`, `story2.js`, `sched.js` (score). `fakewords.py` gives rough timings to draw before the voice exists.
4. E `build.py`, `still.mjs`, `sweep.mjs`, `bed.mjs`, `mix.py`, `render.mjs`, `qa.py`, `deliver.py`; then `thumb.mjs` and E `shorts.mjs`.
