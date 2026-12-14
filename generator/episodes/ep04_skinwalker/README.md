# ep04 The Skinwalker (breach format, CASE FILE 004)

Run everything from this folder. Renders, voice clips and audio are git-ignored; code, `timeline.json`
and the paid ElevenLabs clips (`vo_el/`) are committed.

```bash
python3 swscenes.py && python3 scenes2.py hall    # story art + 16-cell hallway (vault pick ep04) -> art/*.svg
node render_art.cjs 1.5                           # art/*.svg -> art/*.png (hall at 1x)
python3 el_vo.py                                  # ElevenLabs Adam voice (1.0x) -> vo/*.wav + timeline.json (cached in vo_el/)
python3 build.py                                  # index.html + shots.json (cuts, sweeps, dark blinks, captions)
python3 audio_mix.py                              # music + SFX + voice -> mix.wav
for w in 0 1 2 3; do node render_frames.cjs $w 4 30 0 79.53 & done; wait
python3 subs.py                                   # ep04_skinwalker.srt / .vtt
```

Length comes from the voice: speech ends 77.93 s, END = 79.53 s (`HOLD` in `script.py`).
Encode two-pass x264 at 1800k video + 128k AAC (about 19.3 MB, under the 20 MB rule).
