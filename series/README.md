# Next series: RED & BLUE vs. ZOMBIES 🧟

A new series in the same hand-drawn look as The Pencil (the channel's best so far).
Same stars (Red and Blue, who are on the channel logo), brand-new story. Comments vote what happens next.

## The rules that made The Pencil work

- **The first frame shows trouble, with a big sound word.** The best Short so far (the cage, "CLANG!") got 15k views; the others got about 1.2k.
- **Each part is 35–45 seconds** and ends on a freeze: sepia, "TO BE CONTINUED…", then "COMMENT A OR B" with two choices.
- **The next part starts on exactly that frame**, then the sepia washes away. Check it with `tools/cont.js`.
- **Nothing appears from nowhere.** Every new character or object has a visible origin on screen.
- **Red and Blue are a team.** End questions must make sense for the story.
- **£0 only.** Everything is drawn in code on a canvas, and all music and sound effects are made in the browser. No Gemini and no ElevenLabs.
- **Kid-friendly zombies.** No blood, no biting: a zombie's *touch* turns you green. They groan "BRAAAINS…" and are slow, clumsy and funny.

## Moving between places (not one background)

The Pencil stayed in one spot. This series travels, with **2–3 locations per part**, and the scene always changes in a way the viewer can follow:

- **Walk or run off the edge.** Red and Blue run off the right side, and the new place slides in with them entering from the left. Use this for chases.
- **Camera pan.** The whole world scrolls sideways or up (`ctx.translate` on everything), for example from the street up to the rooftop. Use this when the places are next to each other.
- **Through a door or window.** They run into the house, the door slams, and the inside of the house appears. Use this for going inside or outside.
- **Zoom or swipe wipe** with a "MEANWHILE…" or "LATER…" card. Use this for a time jump or for cutting to the Zombie King.
- **Sound bridge.** Every change gets a whoosh, or a door slam, and the music keeps going without a gap.
- **Things carry over.** Whatever someone carries, and any zombie chasing them, must appear in the next place too, so the continuity rule still holds.

Locations to draw (code only, same bright cartoon look; dusk or green glow for zombie moments):

- the street with houses and the fountain;
- inside the house (kitchen and front door with a mail slot);
- the back garden and fence;
- the supermarket aisles and car park;
- the rooftop with a city skyline;
- the town square for the finale dance party.

Part 1 should use the street, then inside the house, then the front door. Each background is its own `drawX(t, camX)` function, so it can scroll.

## Characters

- **Red:** brave and acts first. Keeps his crown, which is his signature.
- **Blue:** the clever one. Builds and invents things.
- **Zombies:** green stick figures with arms stretched forward, droopy heads, spiral eyes, and torn clothes or accessories, so you can tell who they used to be (the mailman's cap, the chef's hat, and so on).
- **The Zombie King:** a big green zombie wearing a traffic cone as a crown. He appears around Part 4.

## Season plan (7 parts; votes can bend the middle)

1. **It Begins.** A quiet street; Red is mowing and Blue is reading. A green glowing meteor crashes into the fountain: CRASH! and a green flash (this is the origin). The splash hits the grey neighbour, who turns green: "BRAAAINS…". He touches the mailman, and the mailman turns green too. Red and Blue run into the house, and a green hand comes through the mail slot.
   - Freeze on a crowd of zombies at the door.
   - Vote: **A: BARRICADE THE DOOR / B: RUN OUT THE BACK**.
2. **The Escape.** Play out the winning vote; Blue builds something clever from what is around.
   - Ends on the zombies cutting them off.
   - Vote: **A: SUPERMARKET (food) / B: ROOFTOP (safe)**.
3. **The Rooftop** (made 2026-12-08: the vote was B; remade the same day). They pull the ladder up (a zombie flops), climb the fire escape and see the whole city from the roof: the whole town is zombies, and four of them go in the flats' front door. Blue builds a megaphone from an old radio and a traffic cone to call for help. The zombies burst out of the roof door, Blue's radio plays music, and they *dance* (the clue: music stops them). The battery dies and the zombies close in; Red and Blue are backed to the roof's edge, the supermarket roof just across the gap.
   - Vote: **A: SING TO THEM / B: JUMP TO THE SUPERMARKET ROOF**.
   - (Original plan for Part 3, kept for reference:) **The Supply Run.** A shopping-cart chase and a tin of beans, ending in a big discovery: a zombie stops and *dances* when a radio plays music. That's the clue.
4. **The King** (made 2026-12-09; played both answers: A, Red sings and the zombies sway; then B, the jump). Something big climbs the fire escape: the Zombie King (huge, glowing eyes, ragged purple cape). Singing doesn't work on him. He crushes Blue's radio and puts the traffic cone on as his crown, then points at Red's. They jump the gap; his claw scratches Red's hand and the pan falls. Blue pulls Red up, they drop through the supermarket's roof hatch, Blue jams it with a mop, and the King pounds on it, then leaves. In the dark store Blue finds beans; Red hides his hand, which is turning green. Darker, tenser tone from here on; the title card appears over action, never on frame 1.
   - Cliffhanger: Red's hand starts turning green.
   - Vote: **A: TELL BLUE / B: HIDE IT FROM BLUE**.
5. **Red Turns?** (made 2026-12-09; the vote was A, Red tells Blue). Red shows Blue his arm; Blue drops his beans and panics, then rushes him to the store's pharmacy: a bandage (nope), ice (BRRR), germ spray (worse!). The green reaches Red's face and he lunges, but Blue slips on the spilled beans and lands with the tin on his head; Red bursts out laughing and the green shrinks back (the second clue: laughing slows it). Blue keeps him laughing (tin-hat dance, banana phone, faces) until the zombies hear them and pound on the glass doors, the King's eyes glowing outside. Blue spots the store's PA speakers ("the mic is by the door…"), the green creeps back up, and the glass breaks.
   - Store additions: checkout + PA mic by the doors (x≈2992), ceiling speakers, a pharmacy sign, a fruit crate; the roof hatch (IHATCH) is the way up.
   - Vote: **A: GRAB THE MIC! / B: RUN FOR THE ROOF!**.
6. **The Big Speaker** (made 2026-12-10; no votes came in, so A: Blue grabs the mic). The mic's screech stuns the zombies; Red remembers music makes them dance, and Blue beatboxes ("BOOTS & CATS") through the store speakers: the zombies dance and Red laughs (the green shrinks). The little speakers blow ("we're gonna need a bigger speaker"). "10 MINUTES LATER..." on the supermarket roof Blue builds the BIG SPEAKER (a cart, the three store speakers, an orange horn, a car battery, string lights) while Red sits on the hatch. "TESTING!" reaches the whole town and every zombie looks up. Then the King walks up the street, climbs the supermarket front and roars; Blue holds up the only two tapes he found.
   - Vote: **A: DISCO HITS! / B: ICE CREAM SONG!** (B leads straight into the finale's reveal: the King was the ice-cream man).
7. **Finale: The Cure** (made 2026-12-10; the vote was B, 2 to 1: the ice cream song). Opens with a hook for new viewers ("THE ZOMBIE KING FOUND THEM... YOU PICKED: THE ICE CREAM SONG!"). Blue tosses the disco tape and plays the ice cream song (an original music-box tune); the King stops, cries, and a thought bubble shows him as the town's ice-cream man whose van nobody came to. Red's face goes green; Blue cranks the speaker: a party, the King dances, Red laughs, and a cure wave from the horn turns everyone back (the King turns pink with a paper hat). Sunrise; "sorry about the brains thing"; free ice cream and sprinkles for everyone; group dance, THE END, "What should the next series be? COMMENT BELOW!"

## What we learned (for the next series)

- Views sat at ~1-1.4k per part; one bright standalone Short reached 16k. Numbered parts that open mid-scene lose new viewers.
- Make every video work alone: a 1-2 s hook that says who and what is going on; keep series to 2-3 parts.
- Bright scenes read better in the feed than dark ones.
- Put the choice and its result in the same video (A or B, a pause, then the answer) instead of relying on comments.

## How to build an episode (for the new chat)

- **Starting point:** `series/engine-template.html`, a working copy of The Pencil's engine with the story removed. It already has:
  - the stickman rig (`standPose`, `gaitPose`, `sitPose`, `blendPose`, `runSegs`, `solve`);
  - faces (shock, grin, fear, angry, laugh and more) and `drawFigure`;
  - `popText`, `poof`, `heart`, `lightbulb`, speed lines and the other effects;
  - background (`drawSky`, `drawGround`, `drawWall`), crown, pencil;
  - the browser sound engine (`tone`, `noise`, `music`, `arp`, `battleDrums`, about 60 `SFX`);
  - keyframes (`kf`) and the 540×960 canvas with `window.__frame(t)`.
- **What to write:** replace `frame(T)` and `scheduleSound(T0)`, add new drawing code (zombies, house, meteor and so on), and set `const END, FREEZE`.
- **Full working examples of every feature:**
  - `videos/2026-12-06-the-pencil-part-7/the-pencil-part-7.html` (walks, throws, drawing things, cages, crowds, the polaroid end card);
  - `videos/2026-12-06-the-pencil-part-6/the-pencil-part-6.html` (the A/B freeze card).
- **Tools** (`series/tools/`):
  - `node err.js <page.html>`: prints page errors.
  - `node shootp.js <page.html> 0.5,1.0,1.5 <prefix>`, then `python3 sheetp.py <prefix> sheet.png`: makes contact sheets to review.
  - `node cont.js <prev.html> <prevFREEZE> <next.html> <outdir>`: checks that the seam between parts matches.
  - `node record.js <page.html> <outdir>`: records `video.mp4` (1080×1920, 30 fps) and `audio.wav`.
  - `build-example.py`: shows how Pencil parts were spliced from sections (its `work/` inputs are gone; it is only a pattern).
- **Mix:** `ffmpeg -i video.mp4 -i audio.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-15:TP=-3:LRA=11,alimiter=level_in=1.35:limit=0.6:level=false:attack=2:release=60" -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart final.mp4`
- **QA:** `silencedetect=n=-38dB:d=0.3` should find nothing, and loudness should be about -16 LUFS. Look at contact sheets before recording.
- **Saving:** commit to `videos/<date>-zombies-part-N/zombies-part-N-9x16.mp4` plus its `.html`, as in `CLAUDE.md`.

## Prompt to paste into the new chat

> Make Part 1 of my new series "Red & Blue vs. ZOMBIES". Everything is on branch `claude/dazzling-bardeen-d9bqwt`: run `git fetch origin claude/dazzling-bardeen-d9bqwt && git checkout FETCH_HEAD -- series videos/2026-12-06-the-pencil-part-6 videos/2026-12-06-the-pencil-part-7` first. Read `series/README.md` first; it has the rules, characters, season plan and tools. Start from `series/engine-template.html` and use The Pencil Part 6/7 pages as examples. £0 only (code-drawn, no Gemini/ElevenLabs). Make it look as good as The Pencil, check contact sheets yourself, then record, commit, push and send me the MP4 with its raw link plus a YouTube title, description and pinned comment. Don't ask me questions; just make it.

## 3D videos

- **One Button Saves Blue** (2026-12-10) is the first 3D Short. It uses three.js toon shading with Red & Blue as 3D stickmen and follows the cage formula:
  - Blue is stuck in a cage over slime, and Red has 3 buttons.
  - A "which one would you press?" countdown, then each button plays out.
  - Twist: the cage was never locked; button 3 launches Red into the cage.
  - Loop ending: "ONE BUTTON SAVES RED! Comment 1, 2 or 3".
- The kit and its notes are in `series/3d/` (`README.md`, `build.py`, `cage3d-ep.js`). Frames render in software, so a 30 s video takes about 8 minutes to record.
