# Krampus vs The Yule Cat (Christmas Eve special, 9:16, 57 s)

"Two known names, one winner" test: both faces and names in frame one, one folklore rule each, and an ending the rules make fair
(the cat eats anyone with nothing new to wear; Krampus has worn the same fur for ever; the kid is saved by new socks).

- `cast.js` rigs: Krampus (`kr`, `krHead`, lit `KRA`, `KRH`), Yule Cat (`catHead`, `catSit`, lit `CATH`, `CATS`), `KID`, cabin outside/inside (`cabin`, `rm` with a roof that tears off), `gut`.
  `lib.js` = stone, wood and fire helpers from Mari Lwyd. `story.js` shots, `sched.js` score, `sfx.json` sound layers.
- Backdrops drawn with `drop(name)` are defined once in `SETS` (frames render out of order).
- Voices: narrator Nathaniel, kid VALF, Krampus Malyx. Narrator sped up 4%, pauses trimmed in `episode.json`; `assets/vo/words.json` is hand-made (do not run words.py).
- The ElevenLabs MCP was down on 22 Dec (error 411 on every generate call, nothing charged). The direct API worked on the same plan and price:
  `POST api.elevenlabs.io/v1/text-to-speech/{voice}/with-timestamps` (`eleven_v4`, also returns exact letter times) and `/v1/sound-generation`; the environment adds the key. At most 4 calls at once.
