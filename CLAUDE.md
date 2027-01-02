# Videos

> New chat? Read `HANDOVER.md` first (where everything is, the pipeline, open problems). Work is on branch `claude/charming-bell-8ywcbx`.
> New Midnight Breach episodes use the shared canvas engine: `series/midnight-breach/engine/README.md`.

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

## Visuals: code-drawn by default, other sources allowed

Visuals do NOT have to be 100% code-drawn (user, Dec 2026). Code-drawn layered 2D (Canvas / SVG / Python) is the default,
mixed with whatever makes the video better: the video skills in `.claude/skills/`, Manim, three.js, real public-domain
or licensed footage/photos. No AI image/video generation (ElevenLabs visuals not wanted, user Dec 2026): credits stay for voice and SFX. Never call Pollinations (key removed). Rules for every episode:

1. **Art style:** clean flat 2D vector art with bold dark outlines (2–4 px), layered shading, and moody lighting
   (dark blues, deep shadows, spotlights, fog), never plain bright backgrounds.
2. **Character rigs:** each character or monster is a reusable, modular rig with separate parts for head, eyes,
   mouth, arms and legs, so it can breathe, blink, run and react with smooth easing.
3. **9:16 pacing and layout:**
   - 0–2 s hook: fast dramatic zoom, a red danger highlight (or roulette spin) and a bold header at the top.
   - Subtitles: large, centred, uppercase impact-style words with a thick black outline and shadow, popping in
     1–3 words at a time, synced to the voiceover timestamps.
   - Camera shake on intense moments, eased motion, scene cuts synced tightly to the voiceover.

The pipeline and the rig list live in `series/one-rule/STYLE.md`.

## Voice: ElevenLabs (approved Dec 2026) or free local Chatterbox

The user has an ElevenLabs Starter plan (about 30k credits a month, roughly 1 credit per 2 characters) and approved it
for narration. Use the ElevenLabs MCP `creative_generate_speech` (model `eleven_v4`, `generations_count: 1`, never retry a
call). ElevenLabs images/video need the user's OK first (credits); see Visuals.
- Midnight Breach roulette horror: narrator "Nathaniel C - Suspense, British calm" (`AeRdCCKzvd23BpJoofzx`, the user's
  pick); the monster's lines in "Lyan - Soft, intimate monologues" (`3YXAuwCx7wB8kSkKCqsu`). Use `[quietly]`,
  `[whispering]` tags and `...` pauses.
- Sound effects: ElevenLabs SFX are approved too (Dec 2026, "if it's not that expensive"): `creative_generate_in_flow`
  with node_type `sfx`, model `eleven_text_to_sound_v3`, one call per sound, about 8 credits each.
- Check every clip word by word with local `faster-whisper`. Check credits with `account_get_usage` before a batch.
- The free local **Chatterbox** voice (`work/tts/cbgen.py`, venv `work/tts/cb`) is still fine for other series.
- Never call Google/Gemini TTS or Pollinations.
- Long 16:9 explainers use the free local voice (set-up: `series/cavemen-winter/voice/README.md`), so credits stay for the short videos **No ElevenLabs at all for long videos, sound effects included** (user, 24 Dec 2026): make the sounds and music in code.

## Detail: a lot of it, every video (user, Dec 2026)
Every scene gets rich detail: textured walls and floors, props, lighting (glows, cast shadows, rim light), weather and
particles (snow, dust, embers), foreground layers, and small motion (flicker, sway, breath). Use the new skills for this
(film-style grain and grading, pixelfx particles, shotcraft camera moves). Never ship a plain or empty-looking scene.

## Test frames before any render

Before any full MP4 render, show the user single 1080x1920 PNG test frames of the key moments (for example the hook,
the main scene and the ending) and wait for approval. The approved master look is `series/midnight-breach/STYLE.md`.

## Posting kit: always include a schedule time

Every delivered video's posting kit (title, description, pinned comment) gives **separate TikTok and Instagram
descriptions** (each written for that app, with its own hashtags) and also a **schedule time**,
never 2:30 AM (the user does not post then): the evening slot is **20:00 UK time** on all apps (changed from 18:30 on 23 Dec 2026: 15:00 in New York, 21:00 in most of Europe), the daytime slot is **12:00 UK time** (user, 24 Dec 2026: no longer 11:00)
and let them adjust it in each app's scheduler,
with a one-line reminder of where the Schedule option is on YouTube, TikTok and Instagram.
**Keep kits short (user's preference):** YouTube gets a title plus a short description (the Sources list stays); TikTok is just a title,
one quick line and hashtags; Instagram is mainly the poll.
Every kit also includes an **Instagram comment poll** (question + 4 options, pinned): options that make people
reply with their own pick or argue (e.g. "MY month got robbed") work best.
**Pinned comment on TikTok and Instagram too, every post** (user, 31 Dec 2026): a reason to reply plus a reason to follow (what comes next, or a joke from the video), different every time, never a bare "follow for more".

**Exception: explainers** (long 16:9 videos such as Black Hole and Earth, and their Shorts) go on **YouTube, and maybe Instagram, never TikTok**. Their kit is YouTube (long video and Short) plus Instagram text and poll, with no TikTok text.

**Second YouTube channel = "You'd Never Last"** (rebranded 22 Dec 2026, was Nobody Saw It Coming; see `channel/youd-never-last/CHANNEL.md`):
cavemen / ancient humans, Inside Your Body, and new long explainers with their Shorts go there. Horror, riddles and battles stay on the main channel.
Never upload the same file to both YouTube channels. Every kit names the channel.

**Exception: The Quiet Kid** (and other story series for the second YouTube channel) is posted **only on the second
YouTube channel**. Its kit is YouTube-only: title, description, pinned comment, a schedule time and a YouTube
Community-post poll for the next part's A/B choice. No TikTok or Instagram text for it.

## Scripts: research like a professional

Every script is checked before any voice is made: facts researched and true (no invented stats such as
"only 3% get this right"), riddle and choice logic airtight (one fair answer, the clue given early), a hook in the first
line, a payoff at the end, and a reason to comment. Fix weak lines before recording, not after.

## Main accounts: "Now It's You" (@nowitsyoutv, renamed 23 Dec 2026)

TikTok, Instagram and the main YouTube channel share one name, picture and bio: `channel/now-its-you/PROFILES.md`. Older notes call them Pick Wisely, Light Out Files or stickchoice.
**Only POV stories are posted there now (since 23 Dec 2026);** the older formats (Midnight Breach, SPIN, Oh No, riddles) are on hold, never offer them to fill a gap. **Pick Wisely** is only the name of the riddle series: interactive choice riddles (4 options, a 3-2-1 countdown, the fails, then a
twist that rewards people who caught the clue). Sources live in `series/pick-wisely/`. Its kit has TikTok text
(plus Instagram text when it is also posted there), a pinned "which did you pick?" comment and a 7-8 PM schedule.

## Quality and "credits"

- When the user says to be careful with credits, they mean **Claude session usage**: plan well, check contact
  sheets once properly, and avoid wasted render/fix loops.
- Paid calls: ElevenLabs voice and SFX (one take per line/sound); images/video only with the user's OK.
- Every delivered video must be good: check frames before recording, QA loudness and silence after mixing.

## Series format: long episode + "Full episode on YouTube" Shorts

Story/survival series (e.g. The Blackout, `series/the-blackout/`) ship as one 16:9 YouTube episode plus 3 vertical parts
cut from it (letterboxed, red chip + bold title on top, big pop captions, "FULL EPISODE ON YOUTUBE" at the bottom;
see `series/the-blackout/ep1/shorts.sh`). The user liked this format. Next upgrade: richer scene textures and detail.

## YouTube monetization safety (checked against YouTube Help on 24 Dec 2026)

- **Getting paid (YouTube's own post):** until 31 Jan 2027 ads need 1,000 subs plus 10M Shorts views in 90 days or 4,000 watch hours in a year.
  **From 1 Feb 2027 new channels need 20M Shorts views in 90 days or 8,000 watch hours**, and Shorts ad money is only paid in months where the
  last 90 days had 10M+ Shorts views. The 500-sub tier (fan funding, Shopping: 3 uploads in 90 days plus 3M Shorts views or 3,000 hours) stays.
  Hours from the Shorts feed don't count, so the realistic ad route is **long videos** (You'd Never Last).
- Not allowed to monetize: characters "put in the same situation over and over again with the same outcome", and content that "repeatedly uses disturbing
  themes (such as violence or loss) without building a cohesive narrative". **So vary the POV endings: not every one ends in "you die";** each needs a real story.
- YouTube allows using AI to visualise "a unique character and narrative you invented", and says ticking the AI label does not cut reach or earnings.
- Never present an AI voice as a doctor, lawyer or finance expert giving advice. Before applying: tidy up old look-alike uploads first, then change nothing during the review (about a month).

- **Instagram (read on Instagram's own policy page, 25 Dec 2026):** the account shows "unable to monetise: established presence" with 202 followers. That only means too small/new ("an authentic, established presence ... a sufficient follower base", no number given); Content policies and Community Standards both show 0 problems.
  "Request a review" works once every 90 days: don't use it until the account is much bigger. Real risks there: fake followers or views, and "repetitive mass-posting" (content made to a template). AI tools are allowed if the video shows our own creative vision.

- "Generic or repetitive content" (mass-produced, templated, near-identical uploads) is the main demonetization risk.
  Keep every video's script, scenes and hook distinct; never re-upload anyone else's clips.
- Cutting our own long episodes into Shorts is fine.
- Visuals are cartoon (not realistic), so the AI-disclosure toggle stays "No" on **YouTube and TikTok**; the narrator must never imitate a real person.
  **Instagram: turn the AI label ON** (checked 22 Dec 2026: Meta requires it for realistic-sounding AI audio, and unlabelled posts can lose reach).
  Every posting kit says which answer to pick per app.
- Survival/health tips: every YouTube description ends with a short "Sources" list (CDC, USDA, NFPA, news reports).
- Keep thumbnails and titles honest, with no gore and no misleading claims, and tragic real events told factually.

## Reference videos: copy the format exactly
The videos the user showed as targets are saved as contact sheets + transcripts in `references/` (see its README).
**Midnight Breach copies reference A (Mr. Elsewhere "Nightmare Roulette") shot for shot**: cell-wall reel opener,
second-person slow-burn story, one half-worn rule, captions 1–3 words with one orange keyword, no HUD/meters/choice cards,
twist ending, next episode's reel straight after. Breakdown: `series/midnight-breach/FORMAT.md`. Before building an episode,
write its shot list against the reference and get the user's OK.

**POV stories** (`series/pov/`, reference H) are the newest format and the user loves the look (23 Dec 2026: "this might be our new type of format").
Use its kit for new POV episodes: inked 3D, your own hands in frame, no narrator.
**Length: 61-70 seconds** (user, 24 Dec 2026: "shouldn't we make them 1 minute"): TikTok only pays for videos over 1 minute, and rabies (62 s) is our best one. Fill the extra time with real story (one more danger, choice or twist), never slower scenes.
**YouTube targets (Studio, 25 Dec 2026): 75%+ stayed to watch, 85%+ watched.** New ones: 61-65 s, a scared face or danger moving in frame one, no "Part 2" titles, no slow outro.
**They do NOT have to be true** (user, 23 Dec 2026): made-up stories are welcome. Only call a video true, or put real names and dates in it, when it is researched and sourced; a made-up one never claims to be real.

**Stay on the drawn POV (user, 30 Dec 2026: "we should try and stay to the one like rabies with that format"):** on TikTok the hatch, funeral, zombies and giant town all stopped at 215-326 views while drawn POVs get 600-4,100 (rabies 52K, 370K on Instagram).
New videos for Now It's You are drawn POVs about a danger to your body that everyone knows, coming at your face in frame one. Pov-3D and realistic-ink are paused. **Town videos stay on test:** the giant town got 215 on TikTok but 1.1k and 1.7k on Instagram and YouTube in about half a day; decide after the counting town (30 Dec 20:00).

**Inside 3D** (`series/inside-3d/`, new 26 Dec 2026, on test): realistic 3D body shorts rendered in Blender Cycles from code, calm ElevenLabs narrator, sounds in code,
main accounts. Read its README before making one (a render takes about 3 hours). First one: two magnets, Sun 27 Dec 12:00; decide on more after its numbers.

**POV 3D** (`series/pov-3d/`, new 26 Dec 2026, on test): realistic first-person 3D stories (your own gloves, no narrator, 61-70 s) for the main accounts.
Read its README first. It looks realistic, so the **AI label is Yes on every app** and no real places are named. No light flicker faster than 3 times a second.
User's notes after ep 1: more build-up before it happens, more first-person moments inside the shelter, more detail, longer is fine (80-90 s).

**What if** (`series/what-if/`, new 30 Dec 2026, on test): first-person simulations where one silly thing keeps getting bigger (reference N). Fast three.js, real car physics, 60 fps, for Now It's You. Read its README first.
Popular scenarios are fine (user: "there is no copying ... its gotta be a good one"); car, town, jokes and ending are always ours. AI label: YouTube No, TikTok No, Instagram Yes (AI voice).

**What if works** (31 Dec 2026): the speed bumps got 376K on Instagram (our record, past rabies) and 125.5K on TikTok in under seven hours (903K and 204K after 22 hours, **1M on Instagram by 1 Jan 2027, 13:26; 122K on YouTube by 2 Jan, our record there**; potholes 90.6K TikTok and 18K YouTube), while the TikToks around it sit at 229-351. Keep going with it, one every few days, never two in a row; the duck in the red helmet is its mascot. User: people must "feel it" in their stomach.

**Blocks** (`series/blocks/`, new 27 Dec 2026, on test): our own block-world physics videos ("Which mob survives?") for their **own accounts, "Last Mob Alive"** (`channel/last-mob-alive/PROFILES.md`, user 27 Dec), never on Now It's You. Read its README first.
Own textures, mobs and names only, never the Minecraft name or logo as if official; every mob gets a different ending; renders in about 5 minutes. AI label: YouTube No, TikTok No, Instagram Yes.

**Clips** (`series/clips/`, 28 Dec 2026, **PARKED by the user the same day: "we just focus on our videos for now"; don't offer or make more until asked**): real rescue stories cut from public-domain US Coast Guard footage, with our own narration, map and captions, for their **own new accounts** (`channel/clips/CHANNEL.md`, read it first).
We pick the stories. Only footage marked public domain on its source page; never other people's clips.

**In this town** (`series/this-town/`, new 28 Dec 2026, on test): blocky toy-3D story shorts with a deadpan kid narrator, one absurd rule per town, one visible joke per sentence, one-word lime captions
(user: "exactly like how everyone's is, same format and style, we just change the idea"). For Now It's You. Read its README first. Own characters and stories only, never the Roblox name or logo.
**Town stories, two looks on test (30 Dec 2026):** `series/pov/ep19-1000-words/` tells one in the drawn first-person look. The user loves the 1.9M sad town story they sent: next blocky one is one kid, one person they love, one secret (`series/this-town/README.md`), not a joke list.
**The town standard (user, 30 Dec 2026: "this is what we have to get from now on"):** read `references/README.md` section Q before any town video, and build it with the ink-toy people kit `series/pov/town.js` (first one: `series/pov/ep20-shadows/`).
**Frame rate** (user, 28 Dec 2026): toy 3D and block videos are 60 fps; drawn POVs 30; realistic ones 24 to 30.

**Forgotten toys** (`series/forgotten-toys/`, 1 Jan 2027, one test): AI video clips the user makes on their phone (CapCut, Seedance 2.6) from our prompts; we add voice, sound and captions. This is the one exception to "no AI video", at the user's own wish. Games everybody knows (the train-track runner first), but no company's character, AI label Yes on every app. Read its README first.

**Style is a free choice** (user, 28 Dec 2026): "Doesn't have to be ours ... use the best style/format": use whatever format performs best for the idea, not only our own looks. Never copy another creator's shots, characters or story.

## Extra video skills (added Dec 2026, in `.claude/skills/`)
Project skills that load in every session from this repo. Our rules above still win: no Pollinations, paid image/video
generation only with the user's OK, voice from ElevenLabs/Chatterbox, test frames first.
- **lemo-opuscar**: 99 code-made film styles (grain, watercolour, ukiyo-e, etc.); on first use its `scripts/setup.sh`
  fetches the style library into `~/lemo-opuscar`. ✦ styles need an image generator (ask before paid generation).
- **video-shotcraft**: 124 Remotion shot cards (camera moves, transitions, beat sync, sound design). Third-party BGM
  and sample videos were left out. Never use its `publish/` uploader.
- **pixelfx**: 244 code-drawn pixel-art effects (fire, lightning, impacts, spawns) to drop into scenes; MIT.
- **hallmark**: anti-"AI slop" design rules for title cards, end cards, thumbnails and pages; MIT.
- Libraries to install on demand in `work/` (not skills): `pip install librosa` (beat detection to cut on the beat),
  `pip install manim` (math/explainer animation), `npm i @react-three/rapier` (3D physics with three.js).
- Not added: anything2explainer (PolyForm Noncommercial: not allowed on monetised channels without the author's OK)
  and Blender MCP (needs the Blender desktop app on the user's computer).
