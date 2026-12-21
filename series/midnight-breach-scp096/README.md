# Midnight Breach: SCP-096 "The Shy Guy" (sources)

A dark containment corridor. You see it only through a guard's night-vision bodycam. Rule (the burnt sign): don't look at its
face, "not even in a pho—". At "Seven" it crosses behind you in the security mirror, back turned, so you are safe. You
reach daylight, look at the bodycam's last frame, and its face is in the corner, right by the lens. Seeing it triggers it.

SCP-096 by Dr Dan, SCP Wiki, CC BY-SA 3.0. Our own drawing (rig: `series/midnight-breach/characters/scp096.py`).

- `script.json`: narration (Nathaniel C, ElevenLabs eleven_v4); clip c6 was split into c6a/b/c6c for the crying gap.
- `sets.py`: corridor in 4 depths (+ night-vision regrade), wall, sign wall, cell 096, exit door, dawn yard, corridor seen from outside.
- `page.py`: both reels + reveal, beacon, burnt sign, gear, bodycam, NV screen, security mirror, lights-out, floor, motes.
- `story.js`: every shot, timed to the word stamps. `sched.js` + `mix.sh`: synth bed + ElevenLabs SFX.
- Work folder was `work/scp`; build with `build.sh`, stills with `still.js`, render with `render.sh`, then `mix.sh`.
