"""Episode 07 -- THE ALTERNATE / CASE FILE 019 (elevator format: underground containment elevator drop intro +
second-person named-character thriller). Narrator: ElevenLabs Brian at 1.0x.
`*word*` = yellow caption word (stripped before the voice). gap = pause before the line; min_start pins the intro beats.
(id, voice, min_start, gap, text, scene, cam)"""
LINES = [
 # ---- 0-10 s: the elevator drop (a live 2D engine, cam unused), brakes at 6.5 s, stop at FLOOR -14, grille opens
 ("i01", "N", 0.1, 0,   "Lights *out.*", "elevator", None),
 ("i02", "N", 0, .2,    "The elevator won't stop until something wants *out.*", "elevator", None),
 ("i03", "N", 4.577, .15,   "Guess which floor before the brakes *lock...*", "elevator", None),
 ("i04", "N", 7.9, 0,   "it's...", "elevator", None),
 ("i05", "N", 8.6, 0,  "The Alternate.", "elevator", None),
 # ---- 10 s on: you're Leo
 ("s01", "N", 10.0, 0,  "You're *Leo.*", "leo", (1.04, 540, 820, 1.12, 540, 760)),
 ("s02", "N", 0, .2,    "Night-shift emergency services *dispatcher.*", "leo", (1.03, 540, 960, 1.12, 560, 900)),
 ("s03", "N", 0, 0.35,   "At two-fourteen AM, a call comes in from a woman whispering from inside her *bedroom closet.*", "call", (1.04, 540, 960, 1.14, 540, 900)),
 ("s04", "N", 0, .2,    "She says someone broke into her house... and it sounds exactly like her *husband* downstairs.", "downstairs", (1.04, 540, 900, 1.14, 540, 860)),
 ("s05", "N", 0, 0.5,    "You check the *caller ID* on your screen.", "callerid", (1.04, 540, 960, 1.12, 540, 920)),
 ("s06", "N", 0, .25,   "*Her husband's phone* is the one calling you.", "callerid2", (1.08, 540, 900, 1.22, 540, 880)),
 ("s07", "N", 0, 0.5,    "Then a *second line* rings.", "lines", (1.04, 540, 960, 1.14, 540, 920)),
 ("s08", "N", 0, .2,    "Same number. Same voice. Same exact words... *word for word,* like a recording.", "wave", (1.03, 540, 960, 1.12, 540, 940)),
 ("s09", "N", 0, 0.45,    "You tell her: do not make a *sound,*", "leo_talk", (1.04, 540, 840, 1.12, 540, 800)),
 ("s10", "N", 0, .15,   "and whatever you do, *do not look* through the closet slats.", "slats", (1.04, 540, 960, 1.18, 540, 920)),
 ("s11", "N", 0, 0.5,    "Why? Because Alternates don't break down *doors...*", "dossier", (1.04, 540, 960, 1.14, 540, 900)),
 ("s12", "N", 0, .2,    "they wait for you to *see their face* so they can *steal yours.*", "face", (1.04, 540, 900, 1.2, 540, 860)),
 ("s13", "N", 0, 0.55,   "You hear footsteps coming up her stairs on *speakerphone.*", "stairs", (1.03, 540, 960, 1.14, 540, 900)),
 ("s14", "N", 0, .2,    "Slow. *Heavy.*", "stairs2", (1.1, 540, 1000, 1.22, 540, 980)),
 ("s15", "N", 0, 0.4,   "The closet door *creaks open.*", "closet_open", (1.04, 540, 960, 1.16, 540, 920)),
 ("s16", "N", 0, 0.55,   "*Silence.*", "silence", (1.06, 540, 840, 1.12, 540, 820)),
 ("s17", "N", 0, 0.55,   "Then a calm voice whispers into the *receiver:*", "receiver", (1.04, 540, 900, 1.16, 540, 860)),
 ("s18", "N", 0, 0.35,   "\"Thanks for keeping her *quiet,* Leo.", "receiver2", (1.12, 540, 880, 1.24, 540, 860)),
 ("s19", "N", 0, .2,    "I'm heading to *your building* next.\"", "map", (1.04, 540, 960, 1.16, 540, 920)),
 ("s20", "N", 0, 0.55,    "The dispatcher line goes *dead.*", "dead", (1.04, 540, 960, 1.12, 540, 940)),
 ("s21", "N", 0, 0.5,    "Your office hallway motion sensor turns *red...*", "sensor", (1.04, 540, 960, 1.16, 540, 920)),
 ("s22", "N", 0, 0.3,    "and a voice that sounds exactly like your own knocks on your *glass door:*", "glassdoor", (1.03, 540, 960, 1.14, 540, 920)),
 ("s23", "N", 0, 0.6,    "\"Hey Leo... you forgot your *keys.*\"", "keys", (1.06, 540, 900, 1.3, 540, 820)),
]
# live HUD clock pill: (line id it starts on, minute after 2:00 AM, location pill)
HUD = [
 ("s01", 14, "LEO · NIGHT DISPATCH"), ("s02", 14, "DISPATCH CENTER"), ("s05", 15, "DISPATCH CENTER"),
 ("s07", 16, "DISPATCH CENTER"), ("s09", 17, "LINE 1 · ACTIVE CALL"), ("s11", 17, "DISPATCH CENTER"),
 ("s13", 18, "LINE 1 · ACTIVE CALL"), ("s15", 19, "LINE 1 · ACTIVE CALL"), ("s17", 20, "DISPATCH CENTER"),
 ("s20", 21, "DISPATCH CENTER"), ("s21", 22, "DISPATCH CENTER"), ("s22", 23, "DISPATCH CENTER"),
]
HUD_DATE = "DEC 15"
HOLD = 1.6   # after the last word: 0.5 s pitch-black cut, distorted knock + sub-bass boom, dark hold
