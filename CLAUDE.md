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

## Working files

Keep skill project folders (assets, caches, renders in progress) in `work/` (git-ignored),
outside the installed skill. Only the finished outputs above go into git.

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
- Keep the template: Kokoro `am_fenrir` narrator pacing (until the user supplies their own `voice.mp3`),
  and at 0.0–5.5 s the rapid mechanical ratchet tick-tick-tick scroll SFX with a sub-bass lock-in boom on the stop.
- Captions never show over the title card and never carry across a cut into a different scene.
