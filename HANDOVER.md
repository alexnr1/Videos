# HANDOVER: read this first (written 21 Dec 2026)

This file hands the project to a new chat. **Read `CLAUDE.md` next: it holds the rules and it wins over this file if they disagree.**
Your job in the new chat: keep shipping 2 good videos a day, and improve the system (workflow, quality, speed) by fixing
the problems listed in section 6.

---

## 0. FIRST THING TO DO IN THE NEW CHAT (important)

All work lives on branch **`claude/brave-cannon-1mcycq`**, which is **111 commits ahead of `main`**. A new session clones
`main` by default, so it will NOT see the videos, series, rigs or this file until you check out the branch:

```bash
git fetch origin claude/brave-cannon-1mcycq && git checkout claude/brave-cannon-1mcycq
```

Then keep committing on the new session's own development branch, branched from this one (or merge this branch into
`main` first, if the user OKs a pull request).

---

## 1. Who and what

- The user runs faceless horror/story channels and posts **2 videos a day**: a morning slot (10:00 or 11:00) and **18:30**.
  Platforms: YouTube (main channel and a second channel for story series), TikTok, Instagram. See `channel/` for the
  channel notes. On 21 Dec YouTube was past 191 subscribers, and one Midnight Breach video reached about 45k views on Instagram.
- The main series right now is **Midnight Breach**: one monster per episode, a second-person ("you") survival story,
  copied shot for shot in FORMAT from reference A (Mr. Elsewhere "Nightmare Roulette"). See `series/midnight-breach/FORMAT.md`.
- The user's standing demands (verbatim spirit):
  - "We need some good videos every time from now on, we can't mess up."
  - "Get the story and animations closer to the videos I showed you."
  - "Add a lot of detail to every video."
  - "Don't ask me questions; just make it."
  - Keep replies short.
  - Be careful with Claude session usage: plan well, and avoid wasted render or fix loops.

## 2. Where everything is (destinations)

Repo: **`alexnr1/Videos`** (GitHub), cloned at **`/home/user/Videos`**. Branch: `claude/brave-cannon-1mcycq`.

| Path | What it is | In git? |
|---|---|---|
| `CLAUDE.md` | All rules (voice, visuals, QA, posting kits, monetization safety). **Master rules.** | yes |
| `HANDOVER.md` | This file. | yes |
| `README.md` | Short repo intro. | yes |
| `videos/<YYYY-MM-DD>-<slug>/` | **Finished deliverables**: `.mp4`, `.srt`, `.vtt`, `POSTING.md` (posting kit), cover `.png`. 15 dated folders so far. | yes |
| `series/<name>/` | Source code of each finished video, plus a README (how it was built). | yes |
| `series/midnight-breach/` | Shared Midnight Breach base: `FORMAT.md` (shot-for-shot breakdown of reference A), `STYLE.md` (approved master look), `lib.py` (SVG defs, filters, gradients), `layers.py`, `gen.py`. | yes |
| `series/midnight-breach/characters/` | **Reusable rigs**: `kid.py` ("you", the hero), `scp096.py`, `wendigo.py`, `samara.py`, `jack.py`, `black_shuck.py`, `constable.py`, `plains_cast.py`, `busts.py` (the 44 reel portraits). README inside. | yes |
| `series/midnight-breach/audio/` | `sound.js` (WebAudio synth: `tone`, `noise`, `SFX.*`) and `fsched.js` (`drone`, `heart`, `beat`...). Episode pages read these. | yes (moved here 21 Dec) |
| `series/midnight-breach-scp096/` | Latest episode's sources. `assets/` has its paid ElevenLabs voice (`vo/*.mp3`, `vo/words.json`) and SFX (`sfx/*.mp3`), so it can be re-cut without spending credits. | yes |
| `series/midnight-breach-wendigo/`, `-samara/`, ... | Earlier episodes' sources. | yes |
| `series/pick-wisely/`, `the-quiet-kid/`, `the-blackout/`, `one-rule/`, `explainers/`, ... | Other series (see `CLAUDE.md` for each one's posting rules). | yes |
| `references/` | Reference videos the user showed: contact sheets, transcripts and notes, folders A–E. **A = the Midnight Breach template.** The original recordings are NOT in the repo. | yes |
| `.claude/skills/` | Project skills: `lemo-opuscar`, `video-shotcraft`, `pixelfx`, `hallmark`. | yes |
| `~/.claude/skills/directing-stickman-videos` | Main video skill, installed by the "Videos" cloud environment's setup script. It also has the Anton font: `assets/fonts/Anton.ttf`. | no (environment) |
| `work/` | **Git-ignored scratch**: renders, rasterised layers, voice WAVs, caches. One folder per project (`work/scp` = SCP-096). **Lost when the container is reclaimed.** | **no** |
| `work/tts/` | Free local Chatterbox voice (`cbgen.py`, venv `work/tts/cb`), also used for `faster-whisper` word timing. | no |

## 3. How a Midnight Breach episode is built (current pipeline)

Run it from a work folder, e.g. `work/scp/` (copy the sources back from `series/midnight-breach-scp096/` if `work/` is gone).

1. **Script** in `script.json`, checked per `CLAUDE.md`:
   - facts true
   - a clue early
   - a fair twist
   - a hook in line 1
   - a comment question at the end
2. **Voice**: ElevenLabs `creative_generate_speech`, model `eleven_v4`, narrator Nathaniel C `AeRdCCKzvd23BpJoofzx`, one call per clip, never retry. Save to `vo/`.
3. **Word timing**: `words.py` (faster-whisper) writes `vo/words.json`. Check every word against the script.
4. **SFX**: ElevenLabs `creative_generate_in_flow` (node `sfx`, model `eleven_text_to_sound_v3`, about 8 credits each). Poll the run status, then curl the media URL into `sfx/`.
5. **Sets**:
   - `sets.py` draws the backgrounds.
   - `layers.py` writes the SVG layers.
   - `node ras.js name[:scale]` rasterises them to `layers/*.png` (the corridor plates at 2x).
   - The night-vision versions were regraded with PIL.
6. **Captions**: `caps.py` writes `caps.json` (1–3 words, one orange keyword), `subs.json` (a small sentence line) and `wt.json` (absolute word times). It holds `AT`, the start time of every clip.
7. **Page**: `build.sh` concatenates `engine_top.js + helpers.js + story.js + engine_bot.js` into `ep.js`, then `page.py` builds `ep.html` (one live SVG; `window.__frame(t)` draws time t).
8. **Test stills**: `node still.js tf 12.5 31 80.5 ...`. Contact sheet: `python3 sheet.py out.png files...`. Send key 1080x1920 frames to the user (don't wait for an answer).
9. **Sound bed**: `node rec.js audio out/sfx1.wav` (`sched.js`, synth), then `bash mix.sh`:
   - voice + ElevenLabs layers
   - ducking
   - loudnorm to -14.5 LUFS
   - limiter `aresample=192000,alimiter=limit=0.62:level=false:attack=0.3:release=30,aresample=48000`
10. **Render**: `bash render.sh` (4 parallel Playwright chunks at 30 fps, about 45 min for 2 minutes of video), muxed with `out/final.wav`.
11. **QA**:
    - `ebur128` loudness (target about -14.5 LUFS, peak at or below -2 dBFS)
    - `silencedetect`
    - a 1 fps contact sheet checked against the script
    - Files over 100 MB: re-encode (CRF 20 gave 82 MB for 2:05).
12. **Deliver**:
    - Copy to `videos/<date>-<slug>/`. Write the `.srt`/`.vtt` from `subs.json`, `POSTING.md` and a cover PNG.
    - Copy the sources to `series/<slug>/` with a README.
    - Commit, push, and send the file plus the raw GitHub link.

Engine API (in `engine_top.js` / `helpers.js` / `story.js`):

- **Rigs and placement:**
  - `put/stand/face(P,x,y,s,flip,o,rot)`, `moveInto(P,parent,...)`, `item(id,x,y,s,rot,o)`
  - `kid(x,footY,s,opts,t)` with face and arm options: `m`, `brow`, `look`, `lid`, `pup`, `sweat`, `shiver`, `L`/`R` IK targets
  - `T(id,rot,sx,sy,tx,ty)` (uses `data-px`/`data-py` pivots), `op(id,v)`
- **Camera and effects:** `cam(x,y,z)`, `dark(v)`, `SHAKES`/`REDS`/`FLASHES`, `setBG(name, opacity)`
- **Shots and timing:**
  - `SH(t0, (lt,t,d)=>{...})` defines a shot.
  - `w(clip, word, n)` gives a word's absolute time. It matches the **first** occurrence, so pass `n` for repeated words.
  - `CAPY` = caption height; set it to 5000 to hide captions.

## 4. Status on 21 Dec 2026

- **Delivered and pushed:** `videos/2026-12-22-midnight-breach-scp096/`, SCP-096 "The Shy Guy" (2:05). Scheduled by the
  user for **Tue 22 Dec 10:00** on all apps. Its POSTING.md has the CC BY-SA 3.0 credit line ("SCP-096 by Dr Dan, SCP Wiki"),
  which **must stay in every caption**.
- **Next episode already teased:** the SCP-096 video ends on the reel landing on **SCP-173**, so make SCP-173 next (also
  CC BY-SA 3.0, from the SCP Wiki: credit its author). Fans asked for SCP in the comments.
- Earlier Midnight Breach episodes: El Silbón, Full Night, Samara, Wendigo. Others: Pick Wisely riddles, versus videos,
  The Quiet Kid (second YouTube channel only), The Blackout, explainers (YouTube/Instagram only, never TikTok).
- **ElevenLabs credits:** about 14.9k of the ~30k/month Starter plan left after this episode (check with `account_get_usage`).
  No AI image/video generation. Never call Pollinations or Google TTS.

## 5. Posting kit format (every video)

The kit is short:
- **YouTube:** title plus a short description, with the Sources/credits list.
- **TikTok:** title, one line and hashtags.
- **Instagram:** caption plus a pinned poll (a question and 4 options that make people argue).

Also include:
- a schedule time (10:00/11:00 or 18:30, never 2:30 AM)
- where the Schedule option is in each app
- the cover upload path:
  - TikTok: Edit cover → Upload
  - Instagram: Edit cover → Add from camera roll
  - YouTube Shorts: pick a frame

## 6. Problems found, and what to improve (do these)

**Fragile system**
1. **`work/` is git-ignored, so work in progress dies with the container.** Episode pages used to read `work/fullnight/fsched.js`
   and `work/months/sound.js`. I copied them to `series/midnight-breach/audio/` on 21 Dec. Older `series/*/page.py` copies
   still point at `work/`, so fix those paths if you rebuild an old episode. Also commit the paid voice and SFX MP3s of every
   new episode into `series/<slug>/assets/` (small, and saves credits).
2. **Every episode copies the whole engine** (`engine_top.js`, `engine_bot.js`, `helpers.js`, `rec.js`, `still.js`,
   `render.sh` and so on) and edits it. Make one shared engine package in `series/midnight-breach/engine/`, so an episode
   is only `script.json` + `sets.py` + `page.py` items + `story.js` + `sched.js` + `mix.sh` settings. Use one config value
   for END and the frame count instead of hand-editing `render.sh`.
3. **`w()` word lookup matches the first occurrence**, which caused several wrong cut times ("You", "The", "Not" repeat).
   Key shots by word index, or have `caps.py` export labelled cue points.

**Slow or wasteful**

4. **Rendering is slow** (Playwright screenshot per frame: about 45 min per 2 minutes), and CRF 17 overshot 100 MB.
   Options:
   - pre-composite static layers
   - use CDP screencast or canvas rendering
   - move to Remotion (the `video-shotcraft` skill already uses it)
   - encode at CRF 20 with `+faststart` from the start
5. **QA is manual.** Write one `qa.sh` that does `ebur128`, `silencedetect`, a 1 fps contact sheet, the file size limit and a
   check that every caption word matches the script.

**Visual quality (the user wants it closer to reference A)**

6. **The kid rig is front-view only.** Add 3/4, side and back views, a walking cycle seen from behind, and hands that can
   sit in front of props. In SCP-096 the hand over the mouth did not read, and held props hide the hands. The default mouth
   is a smile: in horror shots `story.js` now defaults to `mF`; move that into the rig.
7. **The SCP-096 rig** shows puppet-like joints (knee bolts) in the reveal, and its legs cross when walking fast. Smooth
   the joints and limit the leg swing.
8. **Scenes are mostly still plates with a camera push.** Reference A has more character acting, more cuts per sentence,
   more parallax layers in front and behind, and more motion inside each shot. Use `pixelfx` (particles, flicker), film grain
   from `lemo-opuscar`, and camera moves from `video-shotcraft`.
9. **Weak spots in SCP-096:**
   - The top-down "wake up on the floor" shot reads as standing.
   - The figure behind the kid at "You don't turn around" is too faint.
   - The lights-out sequence could show the lights going out more clearly.

**Sound and captions**

10. **Sound:** the crying SFX file has only 3 sobs, so the "crying alone" gap was quieter than planned. Generate SFX with
    the exact length and structure the shot needs, and check per-second loudness in key moments.
11. **Captions:** the sentence line sometimes breaks awkwardly ("cold concrete / floor."). Split at commas or phrases
    instead of at a character count.

**Process**

12. **The story check** worked well: a written shot list against reference A, then test stills, then a render. Keep that,
    and do one proper contact-sheet pass before the full render to avoid re-render loops.

## 7. Workflow rules that must not be lost (short list; full list in `CLAUDE.md`)

- **Before rendering:** send test frames first, then render in the background.
- **After mixing:** QA the loudness, silences and a contact sheet.
- **After delivery:** commit and push every finished video right away, then send the file and the raw link.
- **Commits:** messages end with the Co-Authored-By and Claude-Session lines. Never put a model ID in commits or files.
- **Repo and environment:** don't change environment settings or the repo setup unless the user asks.
- **Monetisation:** keep each video distinct (no templated re-uploads), use cartoon visuals, tell real events factually,
  and add Sources lists for survival or health tips.
