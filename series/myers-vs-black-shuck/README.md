# Michael Myers vs Black Shuck (wheel episode, 9:16, ~84 s)

Two reels pick a saviour (Michael Myers) and a monster (Black Shuck); "you" (the recurring kid) are in
St Mary's, Bungay, in the storm of 4 August 1577. Three rules set up the payoff: Shuck only comes with a storm,
looking into his red eyes is fatal, Myers never runs. Shuck can't catch the eyes of a mask with black holes.

- Visuals: 100% code-drawn SVG. Church sets in `sets.py` (nave, altar, Bungay town, scorched Blythburgh door, rain),
  rigs from `series/midnight-breach/characters` (plains_cast Myers, kid, black_shuck). Shots in `story.js`.
- Voice: ElevenLabs Nathaniel (narrator). SFX: synth layer in `sched.js`, plus 5 ElevenLabs sound effects
  (thunder, rain, church doors, dog growl/bark, footsteps; about 42 credits) mixed in `mix.sh`.
- Build: `bash build.sh` → `ep.html`; `bash render.sh`; `bash mix.sh`; then mux with the final limiter.
