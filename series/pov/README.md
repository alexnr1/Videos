# POV: true stories where it happens to YOU

Format of reference H (`references/H-pov-diabetes/NOTES.md`): first person, your own hands in the shot, place + date + clock on top, one falling or rising number on the left,
one or two short sentences per shot with one key word in a red box, eyelid blinks between days. **No narrator, so no voice credits.** 55-70 s.

- `kit.js`: three.js world with hand-inked outlines (edges found from depth and normals, slightly wobbling), toon shading, `person()` (modular rig: head, face canvas, arms and legs with IK, hats), `myHand()` (your hands, camera space), `eye()` camera, `lidsAt()` blink, the HUD and boxed captions, snow, breath, flying dirt.
- `build.py <episode>`: `beats.json` (id, length, place, clock, number, caption; `*word*` = red box, `|` = new line, `blink`) -> timing + page. Set-up once: `mkdir -p work/pov && cd work/pov && npm init -y && npm i three@0.170.0 @fontsource/baloo-2`.
- Then the shared engine: `still.mjs`, `sweep.mjs`, `bed.mjs` + `mix.py`, `render.mjs`, `qa.py` in `series/midnight-breach/engine/`. A frame takes about 1-1.5 s here (software 3D), so a 67 s video renders in roughly 10-15 minutes.
- The meter: `"meter": {"name", "sub"}` in `episode.json`, its icon with `meterIcon = (t, value, colour) => ...` in `world.js`. In `beats.json`: `md` = delay before the number moves, `nometer` hides it, `clocks` changes the clock inside a beat.
- `lib.js` (since ep 2, put `"../lib.js"` first in `episode.json`): lights, textures, sky, `open3`; `person({civil: 1, live: 1, iris, old, beard, fem, seed})` = expressive white eyes that blink by themselves; `dress()` = suit, coat, apron, shawl, skirt, glasses, caps, beard; `dogRig()`; `virusRig()`, `abRig()`, `cellRig()` with faces for scenes inside the body; `speed()` lines; `whip()` (kit) = smeared fast turn between two shots.
- New in ep 3 (kit): `"inv": 1` in the meter = low is bad (red); `"vals": [[second, value, length], ...]` in a beat = several meter moves in one shot; `bubble(text, x, y, tailX, tailY, pop)` = comic speech bubble with a short tail.
- Spoken lines: kid voice VALF `loY1uopAz31XyhAEhNSa`, `eleven_v4`, straight to the API (at most 3 calls at once on this plan), placed as normal layers in `sfx.json` with `rate` 1.04-1.14 for a small girl and 0.85 for a teenager. Keep the music and effects low under them and check the final mix with whisper.
- Grown-ups crouch with `dn`, not `lean`: lean turns the body round its feet, so more than about 10 degrees pushes the head out of frame. Keep faces right of x = 320 px (the meter) and between y = 300 and 1280 px.
- New in ep 4 (kit): `meterFn = t => ({name, v, col, sub, n})` replaces the % with any text (a countdown, `SAFE`, `???`), so the meter can change owner halfway through. In `sfx.json`, `"voice": true` on a spoken line pushes the music and effects down under it.
- Looking towards the back of a room (+z), +x is on the LEFT of the screen.
- No strobing: a light may dip once or sway slowly (about 1 per second), never jump between two brightnesses. `qa.py` now fails on fast flicker.
- Lamps close to people: intensity 0.3-1.5, more burns the colours out.

## Episodes
1. `ep1-christmas-truce`: the Christmas truce, 1914. The last shot explains the first one (someone out there is aiming high too).

2. `ep2-rabies`: Joseph Meister, 9, and Pasteur's rabies vaccine, 1885. The bronze dog in the last shot pushes straight into the first frame.
3. `ep3-snowman`: made up. 42 s, 14 beats, five short spoken lines. The carrot in frame one is thrown in again in the last frame, 22 years later, by her daughter (`carrotIn(t, k)`, k = 0 is the first frame, so the loop matches exactly).
4. `ep4-30-seconds`: made up. 40 s, 15 beats, four short spoken lines. The countdown runs in real time (`T0` = 0:30) and the clock in the music ticks exactly on it. Clue in frame one: the girl looks above your head, at your number. The last frame is the first frame, so it loops.
5. `ep5-titanic`: true, every spoken line is from the 1912 inquiries. 41 s, 15 beats. Meter in metres to the iceberg, then `HIT`, a green `SAFE`, then red hours until it sinks. Clue in frame one: the box marked GLASSES is empty. New tools in its `world.js`: `strip()` (hulls, decks, boats from two edge lines), `rock()` (faceted ice with a random shade per face), point stars, a water `jet`, oars, lifebelts.
6. `ep6-smallpox`: true (James Phipps, Edward Jenner); the jam and the exact words are imagined. 40 s, 15 beats. The meter changes job in every scene (people left, milkmaids who catch it, how you feel, spots on you, % cow, countries). The last shot is the first shot again 39 years earlier, so it loops. New tools: `cowRig()` (tongue, ears, eyelids), `horn()`, `georgian()` (18th-century clothes, real combed hair through `locks`), `bare()` (your own arm across the frame with marks on it), `LAN()` (a blade held between two points), a globe with pins, `ghost()`.
7. `ep7-cholera`: true (Dr John Snow, Broad Street, 1854); the exact words, the washing tub beside the pump and the germs' faces are imagined. 36.5 s, 13 beats, for Sun 27 Dec 20:00. The clue (the washing next to the pump) is on screen in frame one, and the last frame is the first frame, so it loops. New tools in `world.js`: a street of `house()` fronts with shops and shutters that close, `pumpRig()` (handle comes off), `germ()` (comma-shaped germs with faces), `vic()` (Victorian clothes: top hat, bonnet, cape, lace cap), `glassG()` (glass of water), the desk map with 83 bars, brewery, parlour, parish board and the underground cutaway. Placing things with `CAM.localToWorld` needs `eye()` first and `CAM.updateMatrixWorld(true)`, or they land where the camera was one frame ago.
8. `ep8-gravedigger`: a village tradition of Eyam, 1666 (Marshall Howe and Unwin); what is imagined is listed in its SCRIPT.md. 37.4 s, 13 beats, for Mon 28 Dec 20:00. First one that follows ONE other person through the whole story, with people grabbing at you. New shared tools: `real(P, {...})` in `lib.js` (hands with fingers, different heads, noses, bodies), `longHair()`, and `shots.js` (load it after `lib.js`): `grab()` puts somebody's hands on a point in front of your eyes, plus `toCam`, `headP`, `mouthP`, `handW`, `hold`, `between`, `clods`, `muck`, `spark`, `rays`, `motesQ`.
9. `ep9-pompeii`: a made-up baker in the real eruption of 79 AD, 37.8 s, 14 beats, for Tue 29 Dec 20:00. New tools in its `world.js`: `casa()` Roman house fronts, `ves()` erupting Vesuvius, `surge()` rolling burning cloud, `roman()`/`curly()` clothes and hair, `rain()` falling stones, a friendly fang-free dog.
10. `ep10-penicillin`: the first patient treated with penicillin, Oxford 1941 (true), 37.4 s, 13 beats, for Wed 30 Dec 20:00. New tools: `syr()` syringe aimed in camera space, `camAt()` hold any prop in front of your eyes, `ride()` bicycle and rider, germs and penicillin drops with faces (`germ()`, `pen()`), a 1941 ward (night and morning windows), a mould lab, a blackout street with searchlights, a fruit market, a doctor's room today. People at your bedside need `y: -.3` to `-.45`, or their faces are cut off at the top.

- `story-christmas`: a 12 s Instagram/TikTok **Story** (25 Dec 2026), no voice, no HUD, everything made in code. It loads `../ep3-snowman/world.js` straight from `episode.json` and adds Father Christmas, a whole snowman (`SNO`), a reindeer dog, gift boxes (`gift()`), fireworks (`fwk()`) and big pop-in words (`word()`). Copy it for the next holiday greeting. Keep words between y = 270 and 1650.

**Long videos (16:9, with a narrator):** `long1-rabies-60` (30 Dec 2026, 3:52) is the pattern to copy: `script.py` (lines, who speaks, gaps) writes `episode.json` with `clips`, `build.py` then times everything from the spoken words, `cuelist.py` names moments, `hud.js` has the wide HUD, captions, chapter stamps and buttons, `voice.py` gives the villain its deeper voice, `stills.sh` draws test frames, `thumb.mjs` the thumbnail. New in its `world.js`: a full bat rig, family of three, bedroom, kitchen, school, brain with switches, nerve railway, globe.

17. `ep17-funeral`: made up, part by part, viewers pick 1 or 2. **First with realistic people:** `real3.js` + `real/export.py` (MakeHuman faces, bones, blinks, tears, inked by the same pass). Part 1 made 28 Dec. `stage.js` (hands anywhere, light set-ups, props), `voices.py` (captions + mouths from one table) and `real/dog3.js` (sculpted dog) are reusable. See its SCRIPT.md.
18. `ep18-smile`: lockjaw, Devon 1894 (true, the doctor's own Lancet paper), 64 s, 22 beats, for Sun 3 Jan 20:00. Ends happy. New tools: mouths `lock` (clenched smile that can't stop) and `tong`, `lids: [left, right]` (one eye half shut), `TEETH(t, gap)` view from inside your own mouth, `mir()` a dressing mirror with your reflection, `hush(P)` finger on the lips, `claw` on `armR` hands, `fill()` soft light from behind the camera for dark rooms, `HTH` hearth with ember.
19. `ep19-1000-words`: made up, **an "In this town..." story told in the drawn POV look** (on test, for Thu 31 Dec 12:00). 62 s, free voices, no credits. `cues.json` + `cuelist.py` cut a new picture about every second; `hud.js` = the "words I have left" counter and word-by-word lime captions; `fc()` in `story.js` aims the camera so a face lands clear of the counter; `voice.py` = the sped-up town voice. Hook = three pictures in 3 s (bus at your face, townspeople, your friend). Clue in frame one: the BUS STOP sign.
20. `ep20-shadows`: made up, **the new standard for town stories** (references/README.md section Q): one kid, one person they love, one secret. 88 s, free voices, no credits, for Wed 30 Dec 20:00. **`../town.js` = the ink-toy people kit:** `doll(o)` with `.pose({...})`, `paintFace` (look, lids, brows, tears, mouths), hair, cloth textures, `gait`. Shadows without owners are invisible dolls (`shade()`: layer 1, they only cast); living people cast nothing. `gobo` plates make a bright circle or window on a wall. Rules learned: a shadow only reads when the sun is low and in front, the wall or street behind it is plain, and houses, flags and trees do not cast on it. Put people on the wall side-on. Score: `sched.js`, one song that comes back (street, dance hall, stage, attic, end), hummed by `hum()`.
21. `ep21-lies`: made up, "In this town, every lie makes you one centimeter shorter" (70.8 s, free voices, no credits, for Thu 7 Jan 20:00). Big and tiny people together: far away, a tiny person is the same doll at `s` .05-.13; close up, `macro(set, x, y, z)` blows the set up 20 times so faces stay sharp. `font.js` = handwriting (Caveat, OFL). The clue is in plain sight (tiny inky footprints under Mom's name). The song is five notes for "Home soon, little bear"; it stops one note short on the desk and only the last picture plays the fifth.

## Results (POV beats every other format so far)
- Ep 2 rabies, about 3 hours after posting (23 Dec): Instagram 8K views, 312 likes, 37 poll answers; TikTok 1,125 views, while the five videos around it had 197-432.
- Same video half an hour later: Instagram 14.5K, 548 likes, 71 poll answers; TikTok 2,680, 93 likes, and viewers debating who invented which vaccine in the comments. YouTube Shorts no lift: 800-1,300, the same as our other Shorts. Still to come: "Stayed to watch" and average watch time.

- After 8 hours: Instagram 66.4K views, 2,503 likes, 120 shares, 514 poll answers; TikTok 12.6K, 512 likes, 71 saves; YouTube 1.5K (others about 985).
- Next morning (24 Dec, 10:15, about 22 hours after posting): Instagram **136K**, TikTok **39.4K**, YouTube 2.5K. Instagram poll 607 answers by the evening before.
- Ep 3 snowman, 14 hours after posting (23 Dec 20:00): TikTok 4,190, Instagram 2,195, YouTube 1K. Beats the old formats (249-868), but well below rabies: a real danger everyone knows, in history, pulls harder than a sweet made-up one. Lead with danger.
- Instagram still had only 149 followers on 136K views, with the old name and picture up: the profile has to match the videos before the next hit.
- 24 Dec, 11:01: Instagram profile now matches (new name, picture, bio, links). Rabies 142K, snowman 2.2K, 150 followers. Watch whether followers per view goes up from here.
- **Who is watching:** a TikTok comment says "there's a bit of GCSE revision", and others argue about Jenner and John Snow. UK school history (medicine through time) is a ready list of subjects these viewers already know: smallpox 1796, cholera 1854, the Black Death, the Great Plague, penicillin.
- About 4 hours in: TikTok 4K. The user's own reading: "the beginning does matter a lot, I mean who doesn't know this, the hook is really good".
- **25 Dec, 16:37, Instagram:** rabies **270K** (142K the day before), the old monster roulette hit (Pennywise vs El Silbón) **97.9K** (61.7K on 22 Dec), still climbing. Others: 30 seconds 3,043 (20 h), Christmas truce 2,712, snowman 2,566, Typhoid Mary 2,252 in about 4 hours (fastest start since rabies). Followers 202 (150 the day before), 397K views in 30 days.
- **Same day, 16:45, TikTok:** rabies **52.7K**, snowman 4,238, Christmas truce 2,492, Typhoid Mary 1,783 (4-5 hours), 30 seconds 1,509 (20 h); 3,076 followers. **YouTube Shorts:** rabies 2.8K, **30 seconds 2.3K**, truce 1.2K, Typhoid Mary 1.2K (4-5 hours), snowman 1K, older formats 1-1.2K. On YouTube the "you can see how long everyone has left" idea did about twice the usual, while it was the weakest POV on TikTok: one video, so test it again with the wheel (26 Dec) and Bitten (31 Dec).
- **YouTube Studio on Typhoid Mary (1:08, first video over a minute since rabies), 4.5 hours in:** people watch 58.8% (40 s); our usual is 46-47%. 12 likes, 0 comments, 0 shares. So a minute is fine, but the pinned comment has to go up straight away.
- **Views, 28 Dec 09:43 (TikTok / Instagram / YouTube):** rabies Instagram 370K; gravedigger 4,035 / 6,192 / 1.1k (posted the evening before); magnets (Inside 3D) 4,181 / 3,055 / 365 (posted the noon before); bee 657 / 2,877 / 1k; wheel 631 / 2,086 / 1.4k; Titanic 650 / 3,079 / 1k; Typhoid Mary 3,301 / 4,975 / 1.8k; bus 3,890 / 3,400 / 3k; Christmas 1914 2,498 / 2,999 / 1.2k; snowman 4,249 / 2,813 / not shown. TikTok gave three in a row about 650, then went back to 4K, so the account is not held back. Bee and wheel open without a person's face; most of the better ones open on one looking at you (Titanic is the exception, so it is a hint, not proof).
- **TikTok, 30 Dec 09:33:** the drawn POVs hold (gravedigger 4,130, bus 3,899, Typhoid Mary 3,361, Christmas 1914 2,502, bee 667, Titanic 651, wheel 631); the last four in newer looks all stopped near the first push: hatch 326, funeral 319, zombies 219 (21 h), giant town 215 (11 h). Magnets (4,239) is the only new look that worked. User: "we should try and stay to the one like rabies". **So: new videos are drawn POVs**, sickness/body danger first (the giant town did better on Instagram and YouTube, 1.1k and 1.7k, so towns stay on test). The next clean test is the operation POV (30 Dec 12:00).
- **YouTube Shorts, last 28 days (25 Dec, 17:03):** 44 Shorts, 67,874 views, 96 new subscribers, 61.29% stayed to watch, 62.45% average watched. The Pencil 16,420 views: 81% stayed, 91.22% watched. Rabies 2,906: 73.20% stayed, 84.06% watched. The ones stuck near 1,400 views: 30-64% stayed. "Part 2" Shorts 30.63%, "Part 7" 46.66%. El Silbón vs 9 Saviours (2:01) held 48.95%.
  **Targets: 75%+ stayed, 85%+ watched.** So: every Short stands alone (never "Part 2" in a title), a face or danger that MOVES in the very first frame, 61-65 s (just over TikTok's minute, not 70), no slow outro, a pinned question every time.
- Checked the first 4 seconds of every waiting POV against this. Weakest was Titanic (a still iceberg for 1.2 s): fixed on 25 Dec, the other lookout now jumps in, scared and pointing, from frame one.
- So the two hits are a sickness POV and a wheel video. The other wheel videos stayed at 3.1-3.3K, so the wheel alone is not proof. That is why POV + wheel (ep 14, Salem) moved up to 26 Dec 12:00.
- Covers: Instagram picked the scrambled-numbers frame for "30 seconds" and it looks broken in the grid. Always remind the user to upload our cover file.

## What the watch-time graphs say (Instagram insights, 24 Dec 11:45)
| | Rabies (62 s) | Snowman (42 s) |
|---|---|---|
| Views / viewers | 147,655 / 87,062 | 2,208 / 1,448 |
| Average watch | 40 s (65%) | 23 s (55%) |
| Still watching at 5 s / 7 s / 14 s / 40 s | 78 / 74 / 64 / 58% | 74 / 63 / 55 / 44% |
| Likes, saves, follows | 5K, 646, 36 | 54, 0, 1 |
- **The first 14 seconds decide it.** After that almost nobody leaves, in either video.
- **Length is not the problem.** More than half were still there a minute into rabies, so 50-60 s is fine when the story needs it (this replaces "try 35-45 s").
- **Second scene = the danger lands, never a calm backstory.** Rabies bites you at 3.6 s and lost 4 points between 5 and 7 s. Snowman had the hug there and lost 11. Rabies itself dips at 10-14 s, where the virus is explained.
- **End on the last hit.** Rabies lost 6 points in its final 2 seconds (the quiet "years later" scene).
- True history gets saved (646 against 0). Follows are tiny (36 from 87K viewers, with the old name and picture up for most of it), so captions now say what tomorrow's video is.
- Only two videos: check these against Titanic, smallpox and cholera before treating them as rules.

## What the first reference still does better (looked at side by side, 27 Dec 2026)
The user: copying one hit with the same title and thumbnail is how people lose monetisation. So: **never the same title pattern, cover or story twice in a row.** Our art is already more detailed than reference H; what it does better is story:
1. **An impossible choice in the first sentence** ("to stay alive, you have to starve"), not just a year and a fact.
2. **Small human moments that hurt** (Mum locks the kitchen, you hear her cry; your little brother weighs more than you). At least two per video.
3. **Your hand does something in every shot** (reaches, eats, opens, holds back), it is never only resting in frame.
4. From reference G: people talk to you, and a new problem lands every 3-5 seconds.
5. No germs with cartoon eyes, no smiling helpers in dangerous scenes.
**Variety:** all the waiting history ones open with "POV: + a year". New ones should mix it up: modern, made-up, no date, different colours and a different cover layout.
Next idea offered: you wake up during your own operation and can only move one finger (real, rare: anaesthesia awareness; check facts, no gore, you survive).

## Stay on this format (user, 25 Dec 2026)
- **No phone-game or "old viral game" videos:** idea offered and turned down twice. Keep improving the POV format instead.
- Looked up on 25 Dec: the biggest animated Shorts channel (Zack D. Films, about 30M subscribers on third-party trackers) lives on 30-45 s 3D videos about the body; its most viewed one is reported to be "How Stitches Work" (about 250M views). Our own best video is also a body story (rabies). So the next new POV should be an **everyday body danger with inside-the-body shots**, not only history. First pick: "POV: You're allergic to bees. You just got stung." (check the medical facts, list sources, you survive).
- Instagram's head has said sends per reach (people DMing it to a friend) is one of its top signals: pick subjects people send to someone ("this is you").

## The hook must also move
The first Titanic cut opened on a perfect frame and then stood still for 3 seconds. Give the hook at least three beats: danger (0 s), a quick look at the clue (about 1.2 s), and back to the danger, now closer (about 2.2 s).

## The hook test (every POV must pass both before the render)
1. **Everyone already knows the subject** (rabies, Titanic, Pompeii, a snowman melting). No explaining needed.
2. **The danger fills frame one**: the dog in your face, the rifle barrel pointed at you. Never a far-away or calm first picture. Ep 1's first second was redone on 23 Dec for this reason (barrel pointed at you instead of a distant soldier).

## Upgrades from 23 Dec (all four first used in ep 3; keep them if its % watched beats ep 1 and 2)
- Danger already happening in frame one; a twist at the end that changes how you see the start (gives a reason to rewatch).
- Length: 61-70 s from ep 11 on (user, 24 Dec; TikTok Creator Rewards needs over 1 minute). About 20-22 beats, with something new every 2-3 s. Eps 3-10 (37-42 s) stay as they are.
- Two or three short spoken lines from the characters (reference G; costs a few voice credits), your hands grabbing and using things more.
- The meter is the story: a new one each time, and it must do something surprising once.

## Made-up ideas (allowed since 23 Dec; never label them true)
- You're an imaginary friend and he's growing up (meter: how well he remembers you).
- You're a dog home alone (meter: how sure you are they're coming back).

## True ideas (check the facts first)
The Titanic lookout (ep 5), smallpox 1796 (ep 6) and cholera 1854 (ep 7) are made. The plague (Eyam 1666, ep 8) Pompeii (ep 9) and the first penicillin patient (ep 10) are made too, and so are Bitten on New Year's Eve (ep 11, made up), Typhoid Mary (ep 12) Tutankhamun's tomb (ep 13) **waking up during your operation (ep 16, made up, very rare in real life; all its effects are made in code by `ep16-awake/sounds.py`)** and **the wheel, spin 1: Salem 1692 (ep 14, made up)**, the start of the POV + wheel format (`ep14-wheel-1692/SCRIPT.md`). Ep 15 is the bee sting (`ep15-bee-sting/SCRIPT.md`: less "kid style", new hands `armR`, inside-the-body cells, throat and heart to reuse). Next: scurvy, Phineas Gage, or a made-up one. After several sad or historical ones in a row, make the next one funny or made-up, and don't end it in "you die".
The last hour of Pompeii; the Halifax explosion telegraph operator (1917); a ship's cook on Shackleton's *Endurance*; scurvy at sea; Phineas Gage; the first person to get insulin is reference H's story, so not that one.
