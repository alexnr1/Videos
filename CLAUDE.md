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

## Posting kit: always include a schedule time

Every delivered video's posting kit (title, description, pinned comment) gives **separate TikTok and Instagram
descriptions** (each written for that app, with its own hashtags) and also a **schedule time**,
by default **2:30 AM the user's local time** (they post at 2–3 AM and use each app's scheduler),
with a one-line reminder of where the Schedule option is on YouTube, TikTok and Instagram.
Every kit also includes an **Instagram comment poll** (question + 4 options, pinned): options that make people
reply with their own pick or argue (e.g. "MY month got robbed") work best.

## Quality and "credits"

- When the user says to be careful with credits, they mean **Claude session usage**: plan well, check contact
  sheets once properly, and avoid wasted render/fix loops.
- Paid generation (Pollinations voice/images; ElevenLabs once the user has it) is fine whenever it makes the video
  better. Use whatever the environment offers; still state planned paid calls before making them.
- Every delivered video must be good: check frames before recording, QA loudness and silence after mixing.
