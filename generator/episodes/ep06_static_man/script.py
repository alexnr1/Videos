"""Episode 06 -- THE STATIC MAN / CASE FILE 011 (thriller format: 3D corridor intro + second-person named-character story).
`*word*` = yellow caption word (stripped before the voice). gap = pause before the line; min_start pins the intro beats.
(id, voice, min_start, gap, text, scene, cam)"""
LINES = [
 # ---- 0-11.5 s: 3D flashlight corridor, lights-out reveal (the corridor is a live 3D world, cam unused)
 ("i01", "N", 0.1, 0,   "Lights *out.*", "corridor", None),
 ("i02", "N", 0, .2,    "Somebody opened a *cage.*", "corridor", None),
 ("i03", "N", 0, .15,   "I wonder who got *loose* this time.", "corridor", None),
 ("i04", "N", 0, .15,   "*Guess* before it stops...", "corridor", None),
 ("i05", "N", 9.55, 0,  "It's...", "corridor", None),
 ("i06", "N", 10.85, 0, "The Static Man.", "reveal", (1.0, 540, 900, 1.08, 540, 860)),
 # ---- 12-32 s: stakes, character, the big question
 ("s01", "N", 12.15, 0, "You're *Marcus.*", "marcus", (1.04, 540, 820, 1.12, 540, 760)),
 ("s02", "N", 0, .2,    "You've worked the graveyard security shift at Sector Four for *six years.*", "desk", (1.04, 540, 960, 1.14, 600, 900)),
 ("s03", "N", 0, .2,    "And there is only one rule written in *red marker* above your desk:", "note_wide", (1.03, 540, 900, 1.12, 540, 640)),
 ("s04", "N", 0, .25,   "If the security monitors ever turn to *white snow*... do not look at the *glass.*", "note", (1.04, 540, 940, 1.16, 540, 900)),
 ("s05", "N", 0, .3,    "Why? Because the Static Man doesn't hunt by *smell,* or *sound.*", "dossier", (1.04, 540, 960, 1.14, 540, 900)),
 ("s06", "N", 0, .2,    "He hunts through *eye contact*... and he doesn't even need to be in the room to *see you.*", "eye", (1.04, 540, 940, 1.2, 540, 880)),
 # ---- 33-55 s: first re-hook, escalation
 ("s07", "N", 0, .35,   "Tonight, at eleven-fifty-one PM, Camera Four goes completely *dead.*", "monitors", (1.03, 540, 960, 1.12, 560, 900)),
 ("s08", "N", 0, .2,    "Just gray *static.*", "cam4", (1.04, 540, 900, 1.16, 540, 880)),
 ("s09", "N", 0, .2,    "You reach for the reboot switch... and notice something standing *inside the snow* on Screen Four.", "reach", (1.04, 540, 1000, 1.14, 520, 940)),
 ("s10", "N", 0, .2,    "Tall. Faceless. Wearing a *pitch-black suit.*", "cam4_man", (1.04, 540, 900, 1.24, 540, 820)),
 ("s11", "N", 0, .3,    "Your hand *freezes.* Because Camera Four isn't aimed at the containment wing.", "freeze", (1.04, 540, 960, 1.14, 560, 920)),
 ("s12", "N", 0, .2,    "It's aimed at the hallway *right outside your door.*", "door_cam", (1.04, 540, 940, 1.18, 540, 900)),
 # ---- 56-82 s: second re-hook, the survival rule
 ("s13", "N", 0, .35,   "Every alarm in the building *dies.* The heavy steel blast door slides open *on its own.*", "blast", (1.03, 540, 960, 1.14, 540, 920)),
 ("s14", "N", 0, .2,    "You know the protocol: turn off every screen, kill the lights, and stare straight down at the *concrete floor.*", "protocol", (1.04, 540, 960, 1.14, 540, 1040)),
 ("s15", "N", 0, .25,   "Footsteps echo down the corridor. Slow. Heavy. Stopping *right behind your chair.*", "floor", (1.04, 540, 1000, 1.16, 540, 1060)),
 ("s16", "N", 0, .2,    "Black tendrils brush against the *back of your neck.*", "neck", (1.04, 540, 900, 1.16, 600, 860)),
 ("s17", "N", 0, .2,    "Static hisses in your ears so loud your *teeth vibrate.*", "hiss", (1.04, 540, 900, 1.18, 540, 860)),
 ("s18", "N", 0, .2,    "As long as you don't look up... he *can't touch you.*", "floor_t", (1.12, 540, 1060, 1.26, 540, 1120)),
 # ---- 83-110 s: head fake, final twist
 ("s19", "N", 0, .35,   "Five minutes *pass.*", "floor_e", (1.26, 540, 1120, 1.3, 540, 1120)),
 ("s20", "N", 0, .2,    "The hissing stops. The emergency lights *flicker back on.*", "lightson", (1.04, 540, 960, 1.14, 540, 900)),
 ("s21", "N", 0, .2,    "You let out a breath. You actually *survived.*", "relief", (1.04, 540, 820, 1.12, 540, 780)),
 ("s22", "N", 0, .3,    "You stand up, walk over to the coffee machine in the break room, and pour yourself a *cup.*", "breakroom", (1.03, 540, 960, 1.14, 600, 940)),
 ("s23", "N", 0, .3,    "Until you glance down at the *black reflection* in your coffee...", "mug", (1.04, 540, 1000, 1.2, 540, 1060)),
 ("s24", "N", 0, .25,   "...and realize you forgot *one thing.*", "reflect", (1.04, 540, 1000, 1.24, 540, 1000)),
 ("s25", "N", 0, .25,   "Reflections still count as *looking.*", "reflect2", (1.24, 540, 1000, 1.42, 540, 960)),
]
# live HUD clock pill: (line id it starts on, minute after 11:00 PM, location pill)
HUD = [
 ("s01", 48, "MARCUS · NIGHT SECURITY"), ("s03", 49, "MARCUS · NIGHT SECURITY"), ("s05", 50, "SECTOR 4"),
 ("s07", 51, "CONTROL ROOM"), ("s10", 52, "CONTROL ROOM"), ("s12", 53, "SECTOR 4 CORRIDOR"),
 ("s13", 54, "SECTOR 4"), ("s15", 55, "CONTROL ROOM"), ("s17", 56, "CONTROL ROOM"), ("s19", 57, "CONTROL ROOM"),
 ("s20", 58, "CONTROL ROOM"), ("s22", 58, "THE BREAK ROOM"),
]
HOLD = 1.6   # after the last word: 0.5 s pitch-black cut, static burst + sub-bass boom, dark hold
