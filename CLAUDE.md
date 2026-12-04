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

## Gemini (images and voice)

The Gemini API key is stored as a network secret on the "Videos" environment, for
`generativelanguage.googleapis.com` with header `x-goog-api-key`; the proxy adds it to requests.
The skill's `scripts/gemini-media.mjs` refuses to start without `GEMINI_API_KEY`, so run it with a
placeholder value, never a real key: `GEMINI_API_KEY=proxy-injected node scripts/gemini-media.mjs ...`.
Generation spends the user's Google credits: state the planned calls and get approval first.
