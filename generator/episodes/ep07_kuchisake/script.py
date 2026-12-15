"""Episode 07 -- KUCHISAKE-ONNA / CASE FILE 012 (cold open: no corridor, no title card; straight into the story).
`*word*` = yellow caption word (stripped before the voice). gap = pause before the line.
Every line has ONE picture that shows exactly what the line says (see README.md for the shot list).
(id, voice, min_start, gap, text, scene, cam)"""
LINES = [
 # ---- cold open: the hook (11:30 PM, the shortcut)
 ("k01", "N", 0.15, 0,  "It's eleven-thirty at night. A woman in a white mask is standing under the only *streetlight* on your way home.", "street_far", (1.0, 540, 960, 1.38, 600, 900)),
 ("k02", "N", 0, .2,    "She leans in close... and whispers: *Am I pretty?*", "woman_close", (1.04, 540, 860, 1.2, 540, 780)),
 ("k03", "N", 0, .3,    "Give the wrong answer... and you never make it *home.*", "ren_scared", (1.04, 540, 860, 1.16, 540, 800)),
 # ---- ten minutes earlier
 ("k04", "N", 0, .35,   "Ten minutes earlier. You're *Ren,* sixteen, walking home alone from cram school.", "cram", (1.03, 540, 960, 1.14, 540, 1080)),
 ("k05", "N", 0, .2,    "Your phone buzzes. It's Mom: *Take the main road. NOT the shortcut.*", "phone_msg", (1.03, 540, 960, 1.14, 540, 900)),
 ("k06", "N", 0, .2,    "Because all week, every school in town has posted the same *warning.*", "notice", (1.03, 540, 960, 1.14, 540, 900)),
 ("k07", "N", 0, .2,    "Kids say it's *Kuchisake-onna*... the *Slit-Mouthed Woman.*", "notebook", (1.03, 540, 960, 1.13, 540, 900)),
 ("k08", "N", 0, .25,   "The main road takes *twenty minutes.* The shortcut takes *five.*", "fork", (1.12, 380, 960, 1.12, 720, 960)),
 ("k09", "N", 0, .2,    "You're tired. You take the *shortcut.*", "alley_in", (1.0, 540, 960, 1.12, 540, 900)),
 # ---- the encounter
 ("k10", "N", 0, .35,   "Halfway down, the streetlight *flickers*... and someone is standing under it.", "street_flick", (1.0, 540, 960, 1.3, 600, 920)),
 ("k11", "N", 0, .25,   "Long black hair. A long red coat. A white surgical *mask.*", "woman_full", (1.3, 540, 620, 1.12, 540, 900)),
 ("k12", "N", 0, .2,    "And in her right hand... a pair of rusty *scissors.*", "scissors", (1.03, 540, 960, 1.16, 540, 1000)),
 ("k13", "N", 0, .25,   "She steps into your path... and asks: *Am I pretty?*", "woman_close", (1.0, 540, 960, 1.18, 540, 800)),
 # ---- the rumor (a classmate's notebook: pencil sketches, never the real street)
 ("k14", "N", 0, .35,   "Every kid at your school knows how this goes.", "rumor_title", (1.03, 540, 960, 1.1, 540, 900)),
 ("k15", "N", 0, .2,    "Say *no*... and the scissors come out.", "rumor_no", (1.03, 540, 960, 1.12, 540, 900)),
 ("k16", "N", 0, .2,    "Say *yes*... and she pulls down her mask. Her mouth is slit from *ear to ear.*", "rumor_yes", (1.03, 540, 900, 1.2, 540, 820)),
 ("k17", "N", 0, .2,    "Then she asks again: *How about now?*", "rumor_again", (1.03, 540, 960, 1.14, 540, 900)),
 ("k18", "N", 0, .25,   "The only way out? Don't say yes. Don't say no. Tell her she looks... *average.*", "rumor_avg", (1.03, 540, 900, 1.12, 540, 1000)),
 # ---- back on the street
 ("k19", "N", 0, .35,   "You swallow hard... and say it. *You look... average.*", "ren_speak", (1.04, 540, 860, 1.16, 540, 800)),
 ("k20", "N", 0, .25,   "She tilts her head. For a long second... *nothing.*", "woman_tilt", (1.06, 540, 820, 1.2, 540, 780)),
 ("k21", "N", 0, .3,    "Then she steps *aside.*", "woman_aside", (1.0, 540, 960, 1.1, 540, 960)),
 ("k22", "N", 0, .2,    "You walk past her. Don't run. Don't *look back.*", "walk_past", (1.04, 540, 900, 1.14, 540, 860)),
 # ---- home
 ("k23", "N", 0, .35,   "You make it home, lock the door, and finally *breathe.*", "genkan", (1.03, 540, 900, 1.12, 540, 860)),
 ("k24", "N", 0, .25,   "Your phone buzzes. It's *Mom.*", "phone_call", (1.03, 540, 960, 1.12, 540, 920)),
 ("k25", "N", 0, .2,    "Did you take the *main road,* like I told you?", "ren_phone", (1.03, 540, 900, 1.1, 540, 860)),
 ("k26", "N", 0, .25,   "You lie. *Yes.*", "ren_lie", (1.16, 540, 820, 1.26, 540, 800)),
 ("k27", "N", 0, .45,   "And right outside your front door... a soft voice whispers: *I heard you say yes.*", "door_glass", (1.03, 540, 960, 1.16, 540, 880)),
 ("k28", "N", 0, .35,   "So... how about *now?*", "peephole", (1.04, 540, 940, 1.3, 540, 1000)),
]
# live HUD clock pill: (line id it starts on, minute after 11:00 PM, location pill)
HUD = [
 ("k01", 30, "THE SHORTCUT"), ("k04", 20, "CRAM SCHOOL"), ("k08", 22, "THE FORK"), ("k09", 23, "THE SHORTCUT"),
 ("k10", 30, "THE SHORTCUT"), ("k14", 30, "THE RUMOR"), ("k19", 31, "THE SHORTCUT"), ("k23", 41, "HOME"),
 ("k27", 42, "THE FRONT DOOR"),
]
DATE = "DEC 15"
CASE = "CASE 012"
HOLD = 1.6   # after the last word: 0.5 s pitch-black cut, scissors snip + sub-bass boom, the face, dark hold
