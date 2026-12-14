# ep05 Black Shuck (SURVIVAL format template, CASE FILE 005)

3 AM first-person POV, three rules, built on the 4-step retention formula (stakes + ticking clock, the big question,
a re-hook after every rule, head fake -> snap). Run everything from this folder. Renders, voice wavs and audio are
git-ignored; code, `timeline.json` and the paid ElevenLabs clips (`vo_el/`) are committed.

```bash
python3 bsscenes2.py                              # v2 art (angular gothic ink) -> art/*.svg
node render_art.cjs 1.5                           # art/*.svg -> art/*.png
python3 el_vo.py                                  # ElevenLabs Adam (1.0x) -> vo/*.wav + timeline.json (cached in vo_el/)
python3 build.py                                  # index.html + shots.json (hook banner 0-5 s, rule banners, sweeps, blinks)
python3 audio_mix.py                              # synthesized SFX + music + voice -> mix.wav
for w in 0 1 2 3; do node render_frames.cjs $w 4 30 0 78.77 & done; wait
python3 subs.py                                   # ep05_black_shuck.srt / .vtt
```

Length comes from the voice: speech ends 77.17 s, END = 78.77 s. Two-pass x264 at 1800k + 128k AAC (~19.1 MB).
`script_v1.py`, `timeline_v1.json`, `bsscenes.py` and the l01-l13 clips are the first draft (kept for reference).
