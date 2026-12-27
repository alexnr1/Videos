# Dollhouse: handmade-looking scary POVs (new look, 27 Dec 2026, waiting for the user's go)

The user asked for another type of video that looks good, then "the best style for scary videos". Clay puppets, felt clothes and a cut-open house, all code (Blender).
**User's note (27 Dec): do NOT tour the house room by room.** One story, seen through your own eyes (they like the POVs best).

**Ep 1: "POV: You wake up inside a dollhouse. Don't move when she looks."** Main accounts, 61-70 s, made up.
Your hands are clay. A real-looking giant girl looks in through the window. The dolls freeze and smile while she looks and move when she doesn't. Plan:
1. Hook: the eye fills the window, two dolls side-eye you. Whisper: "Don't. Move."
2. She leaves. The dolls drop the smile: "She only takes the ones that move." There is an empty chair: yours, with your name.
3. She comes back; a doll sneezes / drops something; the giant hand lifts the roof and takes it.
4. You make a run for it between looks: stairs, front door, painted shut.
5. Twist: at the window you see her shelf: a row of houses, and in the next one your own street. The dolls push you out; you fall into the real room and wake up at home... your fingertips still have thumb prints in them (or another ending that is not "you die").

- `puppet3d.py`: materials (clay with thumb prints, felt, wool, check), `Puppet` (pose, face, hair, hands), pipes, props. `ep1-eight-neighbours/cast.py` eight puppets, `house.py` the building with eight furnished rooms, snow, roof, `t_house.py` lights and room views, `t_pov.py` the hook with the giant (`Giant` uses `../pov-3d/human3d.py`).
- Quick look: `../../work/b3d/bin/python -W ignore still.py t_pov hook out.png 540 960 14` (about 20 s). 1080x1920 takes about 50 s, 540x960 about 14 s.
- Animate at 12 pictures a second (real stop-motion look, and half the rendering).
- `cast.py` keeps the shaving man out of mirrors (`no_mirror`).
- Earlier idea, not used: "8 people live here, only one is alive" (a room-by-room guess).
