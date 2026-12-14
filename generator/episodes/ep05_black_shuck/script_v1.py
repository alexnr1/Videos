"""Episode 05 -- BLACK SHUCK (survival format: 3 AM first-person POV, three rules). `*word*` = highlighted caption word.
gap = pause before the line (0.25-0.35 s dramatic pauses per CLAUDE.md); min_start pins the hook timing.
rule = which survival rule banner is up during the line."""
# (id, voice, min_start, gap, text, scene, cam)
LINES = [
 ("l01", "N", 0.1, 0,   "Lights out. If you're walking down an empty road at 3 AM and see two burning red eyes in the fog... *freeze.*",
  "hook", (1.03, 540, 960, 1.16, 470, 980)),
 ("l02", "N", 0, .25,   "That is *Black Shuck.* Follow these three rules, or you don't make it *home.*",
  "reveal", (1.04, 540, 980, 1.18, 540, 900)),
 ("l03", "N", 0, 1.45,  "For centuries, people in East Anglia have met it on lonely roads: a black dog as big as a calf... with eyes like *burning coals.*",
  "lore", (1.04, 540, 960, 1.14, 620, 980)),
 ("l04", "N", 0, .25,   "In 1577, during a storm, it burst into two churches and killed people at prayer. Its *scorch marks* are still on Blythburgh's church door *today.*",
  "church", (1.04, 540, 900, 1.16, 540, 980)),
 ("l05", "N", 0, .35,   "Rule one: *never look into its eyes.*", "rule1", (1.05, 540, 940, 1.2, 540, 900)),
 ("l06", "N", 0, .25,   "The old stories say anyone who meets its stare dies within the *year.* So look down at your shoes. Count your breaths. Let it *watch you.*",
  "shoes", (1.04, 540, 1000, 1.14, 540, 1100)),
 ("l07", "N", 0, .35,   "Rule two: *never run.*", "rule2", (1.05, 540, 1000, 1.2, 540, 960)),
 ("l08", "N", 0, .25,   "Running tells it you're *prey.* So you walk. Slow. Steady... even when the hedge beside you starts to *breathe.*",
  "hedge", (1.04, 560, 960, 1.16, 420, 980)),
 ("l09", "N", 0, .35,   "Rule three: *never turn around* when you hear heavy paws behind you.", "shadow", (1.04, 540, 1000, 1.12, 540, 1060)),
 ("l10", "N", 0, .25,   "It follows lonely travellers home. Heavy paws, matching your every step... getting *closer.* Whatever you do... don't look *back.*",
  "paws", (1.04, 540, 1060, 1.16, 600, 1100)),
 ("l11", "N", 0, .35,   "Then you reach your front door. You get inside. You lock it... and the paws *stop.*", "home", (1.04, 540, 900, 1.14, 600, 900)),
 ("l12", "N", 0, .3,    "You did everything right. You didn't look. You didn't run. You never turned around...", "hall2", (1.04, 540, 940, 1.22, 540, 860)),
 ("l13", "N", 0, .25,   "...so you never saw it follow you *inside.*", "mirror", (1.08, 540, 940, 1.22, 540, 980)),
]
RULES = {"l05": 1, "l06": 1, "l07": 2, "l08": 2, "l09": 3, "l10": 3}
HOLD = 1.6   # after the last word: beat, the snarl, sub-bass boom, 0.5 s dark hold
