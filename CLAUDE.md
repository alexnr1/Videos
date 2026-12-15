# Videos

Stickman videos made with the `directing-stickman-videos` skill
(installed to `~/.claude/skills/` by the "Videos" cloud environment's setup script).

## Finished videos: always commit them

Cloud sessions are temporary, so every **finished** MP4 must be committed and pushed to this repo
as soon as it is delivered. Do not wait to be asked.

- Put each video in `videos/<YYYY-MM-DD>-<short-slug>/`:
  - the final `.mp4` (`<short-slug>-16x9.mp4` / `<short-slug>-9x16.mp4`)
  - its subtitle sidecars (`.srt`, `.vtt`) when produced
- "Finished" means a delivered full video. Also commit an approved 20-second sample
  (`<short-slug>-sample.mp4`) so it survives too; skip throwaway drafts and failed renders.
- GitHub rejects files over 100 MB. If an MP4 is larger, re-encode it under ~95 MB
  (for example with a higher CRF) and say so; never split it or commit a broken file.
- Commit on the session's development branch and push it right away, then tell the user
  the path and branch.
- **Always give the download link** for every delivered video (and sample), after the push, in this form:
  `https://github.com/alexnr1/Videos/raw/<branch>/videos/<YYYY-MM-DD>-<short-slug>/<file>.mp4`
  (the repo is public, so the link downloads directly). Check it answers 200 before sharing it.

## Working files

Keep skill project folders (assets, caches, renders in progress) in `work/` (git-ignored),
outside the installed skill. Only the finished outputs above go into git.

The Lights Out Files generator itself is committed in `generator/` (see `generator/README.md`): the character
vault in `generator/characters/`, fonts, textures, and one folder per episode under `generator/episodes/`.
Episodes run in place there; their renders, frames and audio are git-ignored by `generator/.gitignore`, but
code, `timeline.json` and the paid ElevenLabs clips (`vo_el/`) are committed. Commit generator changes with
each delivered episode so nothing lives only in a temporary session.

## Images: Pollinations (B4–B8 and A2–A9)

Generate every illustration/still image for B4, B5, B6, B7, B8 and A2–A9 (scene art, character and
style references, first frames) with this repo's `scripts/pollinations-image.mjs`, **not** the skill's
`gemini-media.mjs image`. It spends the user's Pollinations pollen balance instead of Google credits.

- Key: a network secret on the "Videos" environment for `*.pollinations.ai` (`Authorization: Bearer`);
  the proxy adds it. No key variable or placeholder is needed. The script re-runs itself with
  `NODE_USE_ENV_PROXY=1`, because Node's built-in `fetch` otherwise bypasses the proxy and gets 401.
- Endpoint: `https://gen.pollinations.ai/image/{prompt}?model=flux` (`flux` is FLUX.1 schnell,
  about 0.002 pollen an image). `--model` picks another Pollinations image model; list them for free with
  `curl -s https://gen.pollinations.ai/image/models`.
- Usage, run from the repo root with project files under `work/`:
  `node scripts/pollinations-image.mjs --prompt work/<proj>/scene.txt --output work/<proj>/scene.jpg --width 1920 --height 1080 --seed 1 --allow-network`
- One request per call, no automatic retries; a `<output>.request.json` receipt is written beside each
  image, and the script refuses to overwrite an existing output or receipt. Flux returns JPEG. If the
  type differs from your extension, the image is saved under its native extension.
- `--reference` is not supported on the flux route (it is text-to-image only).
- Styles whose rules forbid generated art (for example B7's code-drawn pixel geometry) keep those
  rules: this only changes *which service* makes images where a style calls for generated images.
- State the planned number of images and get approval before generating.

## Pollinations voice (optional narrator)

`scripts/pollinations-audio.mjs` uses the same `*.pollinations.ai` network secret for narration and word timings,
with the same safety rules as the image script (one request per call, `--allow-network`, receipt beside the output,
no overwrite):

- `node scripts/pollinations-audio.mjs speech --text work/<proj>/narration.txt --output work/<proj>/voice.mp3 --voice fable --allow-network`
  (`tts-1-hd`; voices alloy, echo, fable, onyx, nova, shimmer)
- `node scripts/pollinations-audio.mjs transcribe --audio work/<proj>/voice.mp3 --output work/<proj>/words.json --allow-network`
  (`whisper-1`, word timestamps for caption timing)
- State the planned calls and get approval before spending pollen.

## Gemini (voice)

The Gemini API key is stored as a network secret on the "Videos" environment, for
`generativelanguage.googleapis.com` with header `x-goog-api-key`; the proxy adds it to requests.
The skill's `scripts/gemini-media.mjs` refuses to start without `GEMINI_API_KEY`, so run it with a
placeholder value, never a real key, and with `NODE_USE_ENV_PROXY=1` so Node's `fetch` goes through the
proxy (without it the placeholder reaches Google unchanged and fails with "API key not valid"):
`NODE_USE_ENV_PROXY=1 GEMINI_API_KEY=proxy-injected node --no-warnings scripts/gemini-media.mjs ...`.
Use it for `speech` only; images go through Pollinations (above). Generation spends the user's Google
credits: state the planned calls and get approval first.

## Channel branding: Lights Out Files (all episodes)

Every horror episode is branded for the TikTok channel **Lights Out Files**:

- Hallway header sign (top of the scrolling cell hallway): `LIGHTS OUT` (OUT in red, Anton 108px) over a
  red metal bar reading `F I L E S` (Anton 56px, wide spacing), on a dark riveted plaque with a red border
  and warm glow, so the whole name reads LIGHTS OUT FILES. Never `WARD 9 / CONTAINMENT`.
- Cell stencils read `LOF-01`, `LOF-02` … and the end bulkhead `LOF-END`.
- The generator keeps this in one place, `brand.py` (`header_html()`, `CELL_PREFIX`); new episodes copy it.
- Keep the template: at 0.0–5.5 s the rapid mechanical ratchet tick-tick-tick scroll SFX with a sub-bass
  lock-in boom on the stop. The narrator is ElevenLabs Brian (see "ElevenLabs voice" and "Studio Quality Visual &
  Motion Upgrade" below), no longer Kokoro.
- Captions never show over the title card and never carry across a cut into a different scene.

## ElevenLabs voice (all narration)

- Default narrator (from ep06/ep07 on): `Brian` (`nPczCjzI2devNBz1zQrb`), model `eleven_turbo_v2_5`,
  `stability 0.45`, `similarity_boost 0.75`, `speed 1.0` (natural pace; see Master Expansion Upgrade).
  Earlier episodes used `Adam - Radio Announcer` (`wBXNqKUATyqu0RtYt25i`, `stability 0.40`); use Adam only when asked.
- Every line in the narrator's clean natural voice, monster lines included: no pitch-shift, growl or robot FX on the voice.
- Key: a network secret on the "Videos" environment for `api.elevenlabs.io`, header `xi-api-key`, no prefix;
  the proxy adds it, so requests send no key at all. The key is limited to text-to-speech (`/v1/user/*` answers
  401 `missing_permissions`, which is expected). Never put a key in code, chat or `.env` commits.
- Generate one request per script line on `/v1/text-to-speech/{voice}/with-timestamps` (pass `previous_text` /
  `next_text` for flow) and take caption timings from the returned character alignment. Cache each line as
  `vo_el/<id>.mp3` + `.json` and never request a cached line again (every call spends characters).
  Reference implementation: `work/ep03/el_vo.py` (copy it into new episodes).

## Master Expansion Upgrade (all episodes from now on)

Goal: beat our references and feel cinematic, never rushed.

### 1. Flexible 65–95 s runtime, natural pacing
- Never force a story into 60 s. Let it breathe at **65–95 s**: never under **62 s** (TikTok Creator Rewards
  needs over a minute), and use 90–95 s when a creepier story, a slow buildup or a twist earns the time.
- The **0.0–5.0 s hook stays fast and punchy** (hallway scroll, ratchet ticks, boom).
- The story runs at natural **1.0x** narrator speed with **0.25–0.35 s dramatic pauses** after scary reveals and
  punchlines. Set the video length from the voice (speech end + ~1 s dark hold), not the other way round;
  every timed event (music cut, scare hit, black fade) is relative to the final line, never a hard-coded second.

### 2. Monster & character vault: 35+ entries, never the same 16 cells
- Keep the `generator/characters/` vault (`vault.py`, currently 46) at **35+** distinct creatures, cryptids, historical ghosts, SCPs and meme wildcards,
  each drawn in our own original style (one draw function per character plus name tag and subtitle), e.g.:
  The Static Man, The Siren, Bloody Mary, SCP-096, SCP-173, The Skinwalker, Wendigo, Mothman, Krampus,
  Spring-heeled Jack, The Rake, Plague Doctor, Chupacabra, Jersey Devil, Black Shuck, Baba Yaga, Kuchisake-onna,
  La Llorona, Flatwoods Monster, Hopkinsville Goblin, Bell Witch, Headless Horseman, Banshee, Dullahan, Kelpie,
  Bunyip, Nuckelavee, Cheems, Gerald the Printer, Angry Goose, Suspicious Toast, Haunted Furby.
- Every `breach` episode **randomly shuffles 16 different cells** from the vault (seeded per episode, so a
  re-render gives the same hallway), always including **2–3 creatures never shown in an earlier episode**,
  plus the episode's own empty "breached" cell. Record which characters each episode used so the next pick
  can favour fresh ones.

### 3. Living illustrations & three formats
- Keep the hand-drawn vintage grain look (grain, dust, film scratch, gate weave) and the `LIGHTS OUT FILES` header.
- Every scene gets subtle living motion: flickering candlelight, pulsing glowing eyes, drifting dust/snow,
  subtle character breathing, camera shake + punch-in on impacts, and a **flashlight sweep** or **dark blink**
  transition between scenes.
- Three formats, chosen on command:
  - `breach`: 16-cell hallway scroll, then the escaped monster's origin story (the Krampus template).
  - `survival`: 3 AM first-person POV, "3 rules to survive" the monster.
  - `matchup`: one creature that hunts you vs. one that protects you, clash and verdict.
  - `elevator`: the Underground Containment Elevator Drop, then a second-person named-character thriller with a
    live clock HUD (the ep07 template, `generator/episodes/ep07_alternate/`; see the Studio Quality upgrade below).
- Every final MP4 stays **under 20 MB**: pick the two-pass x264 video bitrate from the length,
  about `20 MB × 8 / seconds − 0.2 Mbps` for audio and headroom (≈2.2 Mbps at 66 s, ≈1.45 Mbps at 95 s).

## Studio Quality Visual & Motion Upgrade (all episodes from now on)

Goal: every frame looks like a lit, moving camera inside a real dark space, never cardboard cut-outs sliding about.
These rules come on top of the Master Expansion Upgrade; where they conflict, these win.

### 1. Smooth easing & 3-layer parallax motion (no linear, robotic movement)
- Never use flat `linear` pans or zooms. Every camera move, zoom, punch-in and character entrance uses a cubic
  ease-in-out (moves between two framings) or ease-out (entrances, punch-ins, settles), so motion accelerates and
  settles naturally. Interpolate shot cameras through an eased curve, never `a + (b - a) * u` on raw progress.
- Split every scene into **3 parallax depth layers** and move them at different rates against the camera:
  - background (walls, rooms, skies, maps) at **0.3x**;
  - mid-ground (the characters and monsters) at **1.0x**;
  - foreground (mist, dust, particles, bars, door and window frames, desk edges) at **1.4x**.
  In the ep06/ep07 engines this is the layer `depth` value: background art goes on its own layer so it can move slower.
- Keep a subtle handheld camera micro-sway on every story shot (a few px of eased, low-frequency drift; never jitter).
- On every jumpscare and impact, add a **2°–3° Dutch tilt** (eased in with the hit and settling back) on top of the
  existing shake and punch-in.

### 2. Cinematic lighting, rim light & depth shading (no flat cardboard fills)
- Light every character from a source in the scene: directional **rim light** (glowing edges on hair, shoulders and
  monsters) from the overhead lamp, a phone or monitor screen, a red emergency lamp or a moonbeam, on the side facing
  that source.
- Ground every figure with a soft **contact shadow** where it touches the floor, desk or doorway, and use form shading
  (a shadow side and a light side), not single flat fills.
- Add atmospheric fog/haze between the depth layers and a rich vignette, so the background falls away into the dark
  and characters sit *inside* the space instead of pasted on top of it.
- Never let a background clock, sign, plate or HUD number be partly hidden behind a character's head or body (the ep07
  wall clock `02:14` read as `92:14`). Place such text clear of the figure, or move the figure. Check it in the stills of
  every shot, including after camera moves and parallax.

### 3. Deeper story hooks & audio polish
- Keep the **0.0–9.0 s Underground Elevator Drop** hook for elevator episodes: the `WHICH FLOOR STOPS?` banner,
  the Nixie floor indicator ticking down past vault creatures, brakes, bulb out, grille open, boom on the reveal.
- Keep the narrator `Brian` (`nPczCjzI2devNBz1zQrb`) on `eleven_turbo_v2_5` at 1.0x speed.
- **Before rendering, check every voice line for stutters**: repeated or doubled words, clipped or swallowed syllables,
  odd gaps inside a line. Do this for each `vo_el/<id>.json` alignment against the script text: the spoken
  characters must match the line, no word may appear twice in a row unless the script says so, and no silence inside
  a line may be longer than about 0.6 s unless the script puts a pause there. List any suspect line with its id and
  timestamps. The alignment is built from the text that was sent, so it catches odd timing but not every audible
  stutter: when a line sounds suspect, or before a final render if the user approves the cost, transcribe the clips
  (`scripts/pollinations-audio.mjs transcribe`, one call per clip) and compare the words with the script.
  Re-requesting a line spends characters: ask the user first, save the new take under a new name
  (e.g. `vo_el/<id>_v2.mp3`), and never overwrite or delete the paid original.
- **Also check the audio itself for end-of-clip blips** (free, no requests), because the alignment cannot show them.
  ElevenLabs sometimes ends a file with up to ~0.9 s of silence and then a short noise burst. In ep07 six lines did
  this, and it played as a hiccup: word, dead gap, "tk", hard cut.
  - For each decoded clip, measure the level in 10–20 ms windows from the last spoken letter (the last alphanumeric
    character's end time in the alignment) to the end of the file.
  - Flag the clip if the silence there drops below about −60 dB and then a burst above about −35 dB follows. Also flag
    it if the first or last sample is above ~2% of the clip's peak, which means an audible click.
  - Fix it locally, never with a new request: end every clip 0.22 s after its last spoken letter, with an ~8 ms fade-in
    and an ~90 ms fade-out. The reference implementation is `generator/episodes/ep07_alternate/el_vo.py`.
  - Pin intro lines with `min_start` so that shorter clips don't shift the hook's timing.
  - Duck the music and FX under the voice with a fast attack (~30 ms) and a slow release (~450 ms), so the bed doesn't
    pump in the small gaps between words. The reference is `generator/episodes/ep07_alternate/audio_mix.py`.
