# Midnight Breach engine (shared, canvas)

One engine for every new episode. It draws on a 1080x1920 canvas, so a full 2:20 video renders in minutes (the old SVG screenshots took about 45).
An episode folder holds only its own story: `episode.json`, `cues.json`, `sfx.json`, `story.js`, `sched.js`, its sets, and `assets/`.
Example to copy: `series/midnight-breach-thirteenth/`.

## Steps (E = this folder, D = the episode folder)
| Step | Command | Makes |
|---|---|---|
| 1. Word timing | `work/venv/bin/python E/words.py D` (needs `pip install faster-whisper`) | `assets/vo/words.json`; fails if a spoken word is not in the script |
| 2. Clock | `python3 E/timing.py D -v` | `build/timing.json`: cues, captions, sentence lines, END and the frame count |
| 3. Page | `python3 E/build.py D` (runs step 2 too) | `build/ep.html` |
| 4. Test frames | `node E/still.mjs D <out> 0.6 REV+1 EIGHT+0.5` | frames + `sheet.jpg` |
| 5. Sound | `node E/bed.mjs D && python3 E/mix.py D` | `build/final.wav` at -14.5 LUFS |
| 6. Render | `node E/render.mjs D` (`--only 40-52` redoes only those seconds) | `build/<slug>-9x16.mp4` |
| 7. Checks | `python3 E/qa.py D` | pass/fail list + `build/qa_sheet.jpg` |
| 8. Deliver | `python3 E/deliver.py D videos/<date>-<slug> REV+1.4` | mp4, srt, vtt, cover |

## Rules that stop the old mistakes
- **Time lives in one place.** Never type seconds or frame counts. Name a moment in `cues.json` (`"c6:scrapes-0.75"`, `"c6:one#2"`, `"c6.end"`) and use the
  name everywhere: `SH('SCRAPE', ...)`, `cue('SCRAPE')`, `sfx.json`. A word said twice is an error until you pick which one.
- **Misheard words:** `"whisper": "medium.en"` in `episode.json` uses a better model, `whisper_ok` lists accepted sound-alikes, and `word_fix` sets a word's time by hand (names).
- **SFX:** ask for the length and structure the shot needs, look at its loudness over time, then place the good part with `ss`/`len`. Put key moments in
  `loud_at` in `episode.json`; `qa.py` fails if they are too quiet.
- After changing cues, rebuild the bed and the mix, then render.

## Files
- `core.js`: canvas helpers, `actor()` (rim light, shade, tint, blur), camera, shake, mist, motes, grade, film grain, captions, `SH()`.
- `kid.js`: "you". `yaw` 0 front, 45 three-quarter, 90 side, 180 back; `headYaw`; `run`; hand targets `L`/`R`; `over: 'R'` puts a hand in front of the face or a
  prop; `hold` draws a prop under the hands; `stone`; the default face is worried.
- `reel.js`: the cell-wall reel (portraits from `characters/busts.py`, listed under `busts` in `episode.json`). A canvas rig gets a cell with
  `PORT.MAR = ['MARI LWYD', 5, drawFn]`.
- `CAPCOL` (in `core.js`): set it inside a shot to colour that shot's captions, for a monster's own lines.
- Rigs in `../characters/*.js` are canvas rigs; the `.py` ones are SVG rigs for the older episodes.

## Long 16:9 videos and their Shorts
- `"size": [1920, 1080]` in episode.json; `"max_mb": 92` caps the file; `"peak": 0.6` lowers the limiter. `CAPON = false` in the world file turns burned-in captions off.
- Videos over 100 s render their sound in parallel 24 s chunks (12 s of work for 5 minutes).
- **`sweep.mjs <dir>` before every full render**: draws the whole timeline sparsely and lists script errors (30 s). Never pipe render.mjs into `tail`: it hides a crash.
- `shorts.mjs <dir>` cuts the vertical Shorts listed under `"shorts"` (`--still`, `--only part3:34-47`, `--join`), then `qa_shorts.py <dir>`. `window.VSHORT` is true inside them; the sides of the 16:9 frame are cropped 6% each, unless the short has `"fit": 1` (full width; the better default). `--still --dense` shows a frame every 2 s, `--ids part4,part5` picks some.
