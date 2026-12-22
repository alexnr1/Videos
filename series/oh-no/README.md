# "Oh No" (main accounts, all three apps, 11:00 slot): short stories where a disaster turns into a win
Format reference: `references/F/NOTES.md` (beats and timing only). Our own characters, stories and look. Characters speak, no narrator, about 45 words,
a cut every ~1.1 s, and the last frame leads into the first (loop).

- `cast.js`: the kid (series rig + beanie, scarf), `man()` = one modular adult (OWN shopkeeper, BAK baker, MOB crowd), the street, the window whose cracks are the stag, brush hand.
- Voices (ElevenLabs v4, about 220 credits an episode with 3 sounds): kid = VALF `loY1uopAz31XyhAEhNSa`, angry adult = Angry AL `KLZOWyG48RjZkAAjuM89`, warm old lady = Dolly `nyQ6Ftl3gFwx4EgtQvN1`.
  ElevenLabs returns exact word times ("words") with each clip: put them in `assets/vo/words.json` instead of whisper's.
- Captions: one colour per speaker (`VOX`), hidden when the picture has moved on to another speaker (`cy()` in story.js).
- Keep the music level up in the silent make (about -18 dB): the reference never goes quiet.

| Ep | Title | Status |
|---|---|---|
| 1 | The Cracked Window: a smashed shop window becomes a golden stag, then he smashes it again | delivered 22 Dec, `videos/2026-12-23-oh-no-the-cracked-window/` |
