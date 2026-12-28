# POV: You wake up at your own funeral (made up; part 1 made 28 Dec 2026: `videos/2026-12-28-pov-funeral/`, 64 s)
User: "a full story part by part, being buried alive, it doesn't start already there ... it should start with people being at his burial". Format of reference L (`references/README.md`). **Our own story:** never use theirs (forged letter, phone at 1%, 911 call, a stranger's voice, the officer).

**Idea:** you are Ben. Everyone is crying for your twin brother, Adam. But Adam is standing there in your jacket, holding your wife's hand. He owed bad people money, so "Adam" had to die.
**Clues in frame one:** the child's card says BYE BYE UNCLE ADAM; the man on the right has your face; your daughter's eyes are on him, not on you.

## Part 1 (61-66 s)
0-4 hook: rain, the faces lean over you. Mum: "My poor Adam." You (thinking): "I'm not Adam."
4-9 the man on the right: your face. "That's Adam. That's my jacket."  You try to move. Nothing.
9-15 daughter: "Daddy, why is your watch on the wrong hand?" Adam: "Not now, sweetheart." (he is left-handed, you are not)
15-20 your dog growls at him and lies down next to the coffin.
20-27 he leans in to "say goodbye", and only you see the smile: "You always had the better life, Ben. My turn." The lid shuts.
27-35 cut-away: the coffin goes down, everyone above, you inside. Thud, thud: soil.
35-45 one finger moves. Your hands. You push. In his suit pocket: a note, "PAY BY SUNDAY, ADAM."
45-54 cut-away: they all leave. Quiet. Then scratching: the dog is digging. A small voice: "Daddy?"
54-63 second footsteps: "Lily. Come away from there." **CHOICE: 1 SHOUT / 2 STAY QUIET. "Comment 1 or 2."**
Part 2 opens on what most people picked, shows YOU CHOSE ..., and has its own hook title (never "Part 2"). Decide the later parts from the comments; plan four, you live, and Adam is caught by the watch.

About 14 short spoken lines, roughly 300 ElevenLabs credits. AI label: YouTube No, TikTok No, Instagram Yes. Caption: made up.

## As built (part 1)
Changes from the plan above: Mum says "Goodbye, Adam... my sweet boy."; the note adds "OR WE BURY YOU" and is read by **Adam's lighter** (it eats your air: use it in part 2); Adam comes back with a spade. The cut-open grave is used only twice, because a copy of reference L that is the same shot for shot got 23.6K on its part 1 and 6.9K on its part 2.
**Loose ends for the next part:** why you can't move at first (nobody has said), who wrote the note, the watch on the wrong hand, the lighter using up your air, your wife saying "He never growls at you, Ben".
Voices (one take each, 494 credits): Ben and Adam = Ken `UwYZo61f8CUbJDbL8gb3` (twins, same voice), Lily = VALF, Mum = Harriet `aAsWcN5jdLdiYG7Hq0YL`, wife = Grace `LZAcK8Cx5QjdQhfBsJQZ`.

## Tools (new)
Build order: `real/export.py` and `real/dog.py` (once), `voices.py` (one table: where each line sits -> captions, mouths, subtitles, `sfx.json`), `sounds.py`, then `../build.py`.
`stage.js` = reusable for the next parts: `HND` (put a palm anywhere, facing any way), `hands`, `crowd`, light set-ups `day / inn / mef / cutv / eve`, lid, lighter, note, watch, mound, stone, spade. `../real/dog3.js` = a sculpted dog on the old dog's `pose()`.
`people.py` (who) -> `../real/export.py` -> `build/people.js`; `../real3.js` = `Real3` people with real faces, bones, blinks, tears, ink. `world.js`: open coffin, umbrellas, rain from below, the sliced-open grave (`X_`, `COX`, `ME`). About 1 s a frame.
Set-up: `work/b3d/bin/python series/pov/real/export.py series/pov/ep17-funeral`, then `build.py`.
Lessons: skin weights must add up to exactly 255, or faces tear; skin gets its own softer ink (`skinInk`), or lips look stitched.
