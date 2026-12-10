# 3D stickman videos (three.js)

The first 3D video, *One Button Saves Blue* (2026-12-10), was made this way. Its finished page is
`videos/2026-12-10-one-button-3d/one-button-3d.html`.

## How it works

- `cage3d-ep.js` is the episode. It builds a three.js scene and renders it into a hidden WebGL canvas.
  Each frame, `frame(T)` copies that render onto the usual 2D canvas `cv` and draws the 2D overlays
  (titles, speech bubbles, bursts) on top. Because of that, `series/tools/record.js`, `err.js` and the
  contact-sheet tools work unchanged.
- `build.py` (run it from a `work/<proj>/` folder after `npm i three@0.170.0`) does four things:
  - inlines `three.module.min.js` as a global `THREE`;
  - splices the episode into `series/engine-template.html`, so the template's math, `popText`, `SFX`,
    `music` and the playback UI are reused;
  - puts the code after `//@SOUND` where the template's `scheduleSound` was;
  - takes `END` from the `//@END` line.
- Headless Chromium renders WebGL2 in software (SwiftShader), so recording is slower than in 2D.

## The kit inside `cage3d-ep.js`

- **Look:** a toon material with a 3-step gradient, plus `part(parent, make, color, outline)`, which draws a black
  back-face outline hull. Shape helpers: `box`, `cyl`, `sph`, `cap`, `cone`.
- **Rig:** `makeStick(color)` builds a 3D stickman: capsule limbs and a white head with a colored outline.
  Faces are canvas textures (`happy`, `grin`, `shock`, `scream`, `fear`, `dizzy`, `o`, `focus`, `squint`,
  `angry`, `laugh`, `sly`, `flat`). `addCrown(red)` adds Red's crown.
- **Poses:** objects with these fields:
  - `x,y,z`, `yaw`;
  - `rx,rz`, whole-body flips about the waist;
  - `lean,roll,twist`;
  - `hp,hy,hr`, the head;
  - `a:[[fwd,out,elbow]x2]` and `l:[[fwd,out,knee]x2]` for arms and legs (index 0 is the left side, +x);
  - `ikA:[worldTarget|null x2]` puts a hand exactly on a point;
  - `parent` rides inside a moving group, such as the cage.
  - `mixP` blends two poses, and `walkP` adds a walk cycle.
- **Camera:** `CAMK` keys `[t, pos, target, fov]`. Repeat a time about 0.05 s later to make a hard cut. Impacts add shake.
- **Overlays:**
  - `bigText`: titles with an outline and shadow.
  - `bubble(text, scr(headWorld(c)), ...)`: a speech bubble that follows a character's head on screen.
  - `burst`: an impact word.
  - `wrongX`.

## Lessons from the first one

- The frame is 9:16, so **width** limits close-ups. A head fills half the frame at about 2.5 m.
  Put two-shots at 4.5 m or more.
- Make the cage (or any box someone stands in) taller than the character, plus head room. Otherwise the face hides behind the roof.
- Keep titles at the top in wide shots and at the bottom in close-ups of tall things. Offset speech bubbles sideways (`dx`)
  so they don't cover titles.
- Avoid giving a prop the same color as a character (the red glove vanished against Red, so it became orange).

## Tiny Trouble (series)

Red and Blue get shrunk by Blue's shrink ray; each part is one tiny-scale problem in the kitchen, with the cat as the running villain.
Source in `series/3d/tiny-trouble/`: `kit3d.js` (three.js renderer, toon materials, stick rig, overlays),
`kitsnd.js` (SFX), `build.py` (template + three + kit + episode → HTML; END from the `//@END` line, sound after `//@SOUND`), `ep1.js`.
Build: copy the folder to `work/<proj>/`, symlink `node_modules` to a folder with `three@0.170.0`, rename the episode to `ep.js`, run `python3 build.py`.

- **Part 1: We Shrank!** (71.5 s, `videos/2026-12-10-tiny-trouble-1/`): shrink, stool climb by spoon catapult, cat hunt, Red grows back, battery dies, Blue still tiny.
- **Part 2: The Battery Hunt** (planned): tiny Blue + big Red find a battery (remote / smoke detector / toy car), cat guards it; ends with Blue grown but something else shrunk.
- Lessons: in 9:16 at fov 50 the visible width is ~0.525 × camera distance, so keep tiny characters close together; orbit camera helper `K(t,target,dist,yaw,pitch,fov)` avoids cameras inside props; remove chair backs/occluders rather than fighting them.

## Secret Creatures of Your House (series)

A nature-documentary parody: a hushed British narrator explains a household mystery with a secret creature.
Every episode stands alone (new creature each time), bright 3D toon look, narration + captions, Red as "the human".
Source in `series/3d/secret-creatures/` (`ep.js` = #1 The Sock Goblin; `makeGob` is the creature rig, `makeSock` the prop).

- **#1 The Sock Goblin** (76 s, `videos/2026-12-10-sock-goblin/`): why one sock of every pair vanishes; nest of 412 odd socks;
  it steals a sock off sleeping Red's foot; twist: the socks are sleeping bags for its babies; the goblin steals the narrator's sock.
- Next ideas: The Remote Goblin (hides remotes in the couch), The Tangle Sprite (knots cables), The Hair-Tie Moth, The Key Ferret, The Lego Troll.
- Voice: Gemini `gemini-3.8-flash-tts`, voice `Enceladus`, style prompt in `narration.txt`. This model returns `audio/wav`
  (the skill script only accepts PCM), so use `gm.mjs`, which keeps native audio. It also reads the style prompt aloud:
  cut the take after it (transcribe with Pollinations whisper for timings), then place lines with `clips.py` -> `vo.wav`.
- Mix: narration ducks the music with `sidechaincompress`; loudnorm I=-8.8 + limiter 0.74 gave -15.7 LUFS.
- Camera lessons: keep cameras out of props (a camera inside the basket renders black); keep the human out of the line
  between the camera and the small hero; check every cut on a contact sheet.
