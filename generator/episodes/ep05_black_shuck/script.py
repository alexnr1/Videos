"""Episode 05 -- BLACK SHUCK (survival format, v2: the 4-step retention formula). `*word*` = highlighted caption word.
1. stakes + ticking clock in the first two sentences (YOU, the eyes, the next streetlamp)
2. the big question in the first seconds (one detail tells you if you're already dead), answered at the very end
3. a re-hook after every rule        4. head fake (you made it home) -> snap (you looked into its eyes in your phone)
gap = pause before the line (0.25-0.35 s dramatic pauses per CLAUDE.md); min_start pins the hook timing."""
# (id, voice, min_start, gap, text, scene, cam)
LINES = [
 ("b01", "N", 0.1, 0,   "It's 3 AM, you're alone on this road, and something with burning red eyes is *following you.*",
  "hook", (1.03, 540, 960, 1.14, 430, 900)),
 ("b02", "N", 0, .2,    "You have until the next streetlamp goes *out.*", "lamp", (1.04, 560, 900, 1.2, 600, 760)),
 ("b03", "N", 0, .3,    "And one detail tells you if you're *already dead*... most people miss it.", "phone", (1.04, 540, 960, 1.16, 540, 900)),
 ("b04", "N", 0, .3,    "That's *Black Shuck*, the hellhound of East Anglia.", "reveal", (1.04, 540, 980, 1.18, 540, 880)),
 ("b05", "N", 0, 1.45,  "Rule one: *never look at its eyes.*", "rule1", (1.05, 540, 940, 1.2, 540, 900)),
 ("b06", "N", 0, .25,   "Meet its stare, and you die within the year. Eyes on your shoes. Let it *watch you.*", "shoes", (1.04, 540, 1000, 1.14, 540, 900)),
 ("b07", "N", 0, .3,    "But rule two is where most people *die.*", "rule2", (1.04, 540, 1000, 1.12, 540, 980)),
 ("b08", "N", 0, .25,   "Rule two: *never run.*", "rule2", (1.12, 540, 980, 1.22, 540, 960)),
 ("b09", "N", 0, .25,   "Running tells it you're *prey.* So walk... even when the hedge beside you starts to *breathe.*", "hedge", (1.04, 560, 960, 1.16, 420, 980)),
 ("b10", "N", 0, .3,    "Then the breathing stops. Because now... it's *behind you.*", "shadow", (1.04, 540, 1000, 1.1, 540, 1040)),
 ("b11", "N", 0, .25,   "Rule three: *never turn around.*", "shadow", (1.1, 540, 1040, 1.16, 540, 1080)),
 ("b12", "N", 0, .25,   "Heavy paws match your every step. Behind you, the lamps die one by one. Don't. Look. *Back.*", "paws", (1.04, 540, 1060, 1.16, 600, 1100)),
 ("b13", "N", 0, .3,    "Follow all three, and it *has* to let you walk away... unless you made one *fatal mistake* before you even saw it.",
  "cottage", (1.04, 540, 960, 1.18, 560, 900)),
 ("b14", "N", 0, .3,    "You reach your door. You lock it. The paws stop. You *made it.*", "home", (1.04, 540, 900, 1.14, 600, 900)),
 ("b15", "N", 0, .35,   "But at 3 AM, you checked the time. For one second, your screen went *black*...", "phone", (1.06, 540, 940, 1.2, 540, 860)),
 ("b16", "N", 0, .2,    "...and two red eyes were already in the glass. That's the detail everyone misses.", "phone", (1.2, 540, 860, 1.42, 560, 760)),
 ("b17", "N", 0, .3,    "You broke rule one before you ever saw it... and it's been standing behind you *ever since.*", "mirror", (1.04, 540, 960, 1.2, 600, 860)),
]
RULES = {"b05": 1, "b06": 1, "b08": 2, "b09": 2, "b11": 3, "b12": 3}
HOLD = 1.6   # after the last word: beat, the snarl, sub-bass boom + shatter, 0.5 s dark hold
