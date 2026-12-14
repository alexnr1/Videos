"""Episode 04 — THE SKINWALKER (breach). `*word*` = highlighted caption word. Voice: N narrator (Adam).
gap = pause before the line (0.3 s dramatic pauses per CLAUDE.md); min_start pins the hook timing."""
# (id, voice, min_start, gap, text, scene, cam)
LINES = [
 ("l01", "N", 0.15, 0,  "Lights out. Which *menace* broke containment tonight?", "hall", None),
 ("l02", "N", 5.3, 0,   "Oh... lock your *doors.*", "hall", None),
 ("l03", "N", 7.9, 0,   "If you live anywhere near the woods, you've heard the rule: if you hear someone calling your name outside at night... *no you didn't.*",
  "woods", (1.04, 540, 900, 1.16, 560, 820)),
 ("l04", "N", 0, .3,    "In Navajo tradition, a Skinwalker isn't a mindless monster. Many won't even say its *name* out loud.",
  "mesa", (1.04, 540, 940, 1.18, 700, 860)),
 ("l05", "N", 0, .2,    "It's a witch who gave up its humanity for one sick power: wearing the *skin*... and the *voice*... of anything it *kills.*",
  "pelt", (1.04, 540, 900, 1.16, 540, 820)),
 ("l06", "N", 0, .3,    "Coyotes. Deer. Even your own *dog.*", "animals", (1.03, 540, 960, 1.08, 580, 930)),
 ("l07", "N", 0, .2,    "Here's how you spot one before it's *too late.*", "notebook", (1.05, 540, 900, 1.16, 540, 860)),
 ("l08", "N", 0, .2,    "First: the *eyes.* Animal eyes only shine when your flashlight hits them. A Skinwalker's eyes glow on their own... dead *amber*... and they *never blink.*",
  "eyes", (1.04, 540, 900, 1.14, 420, 860)),
 ("l09", "N", 0, .2,    "Second: the *joints.* Watch how it walks. Its legs bend the wrong way for the animal it's pretending to be... or it stands up on *two legs* when it thinks nobody's watching.",
  "joints", (1.04, 540, 920, 1.14, 600, 860)),
 ("l10", "N", 0, .2,    "Third: the *voice.* It doesn't understand words. It just replays sounds it stole. Like a *broken tape recorder.*",
  "tape", (1.05, 540, 900, 1.16, 540, 880)),
 ("l11", "N", 0, .3,    "So tonight, when your dog is already curled up asleep at the foot of your *bed*...",
  "bed", (1.04, 520, 940, 1.12, 470, 1000)),
 ("l12", "N", 0, .3,    "...and you hear your dog scratching and whimpering outside your *front door*...",
  "hallway", (1.06, 540, 900, 1.3, 540, 960)),
 ("l13", "N", 0, .3,    "Do not *open it.*", "window", (1.08, 540, 860, 1.3, 540, 820)),
 ("l14", "N", 0, .3,    "Because whatever is on your porch... just learned how to *bark.*", "climax", (1.1, 540, 920, 1.24, 560, 900)),
]
HOLD = 1.6   # after the last word: beat, the wrong bark, sub-bass boom, 0.5 s dark hold
