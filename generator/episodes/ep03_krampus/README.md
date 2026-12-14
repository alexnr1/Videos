# ep03 Krampus (breach format)

Run everything from this folder. Renders, voice clips and audio are git-ignored; only code is committed.

```bash
python3 kscenes.py && python3 scenes2.py hall      # story art + hallway -> art/*.svg
node render_art.cjs 1.5                           # art/*.svg -> art/*.png (hall at 1x)
python3 el_vo.py                                  # ElevenLabs Adam voice -> vo/*.wav + timeline.json (cached in vo_el/)
python3 build.py                                  # index.html + shots.json
python3 audio_mix.py                              # music + SFX + voice -> mix.wav
for w in 0 1 2 3; do node render_frames.cjs $w 4 30 0 66.8 & done; wait
```

Then encode two-pass x264 at the bitrate CLAUDE.md gives for the length (under 20 MB).
