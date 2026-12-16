# Midnight Breach: Roulette, ep 1: The Slit-Mouthed Woman (Kuchisake-onna)

Second-person folklore horror, native 9:16, under 3:00 so it fits YouTube Shorts and Instagram Reels.

Format:
1. Roulette hook (0–5 s): the camera whips past containment cells and lands on the open one (red brackets, ESCAPED stamp).
2. The real legend's rule is planted as a clue early (scratched into the bus-stop timetable).
3. A counting device builds tension (nine streetlights home, going out behind you).
4. A freeze-frame choice card (A, B, C, D, then a 3-2-1 countdown), with each wrong answer shown and stamped.
5. The clue saves you, then a twist ending (a loop: the handwriting was yours), and an end card asking for comments.

Pipeline:
- Voice: ElevenLabs `eleven_v4`. Narrator Nathaniel (`AeRdCCKzvd23BpJoofzx`); her lines are Lyan (`3YXAuwCx7wB8kSkKCqsu`).
  `script.json` holds the clips; `words.json` holds the word timings.
- `assemble.py`: atempo 1.045, places the clips, and writes `vo.wav` and `timeline.js`. Every shot, caption and sound cue is
  keyed to word times through `wt(clip, wordIndex)`.
- `build.py ep.html`: the months `head.html` shell, the Anton font and `rl_rigs.js` / `rl_scenes.js` / `sched.js`.
- `node rec.js <abs ep.html> out`, then `bash mix.sh` (SFX ducked under the voice, -14.9 LUFS, -2.5 dBTP).
- The spin uses true motion blur (shutter blending), not `ctx.filter` blur, which costs 4–5 s a frame.
