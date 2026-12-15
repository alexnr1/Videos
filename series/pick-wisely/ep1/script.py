# Pick Wisely, ep 1: "The Power Is Out" (original riddle; the clue is in the first line)
L = [
('l1', "Most people pick the wrong door."),
('l2', "The power just went out, and you're trapped. Pick a door to escape."),
('d1', "Door one. A floor of lava."),
('d2', "Door two. A bear that hasn't eaten in a week."),
('d3', "Door three. An electric floor."),
('d4', "Door four. A room full of angry wasps."),
('c1', "Pick one. Three. Two. One."),
('r1', "Door one? You're toast."),
('r2', "Door two? Bear snack."),
('r4', "Door four? Bad, bad idea."),
('r3', "Door three. The power is out, so the floor is dead. You just walk out."),
('e1', "Did you catch the clue? Comment your door."),
]
import json
json.dump([{'id': i, 'ref': '/home/user/Videos/work/tts/refs/ref_host.wav', 'text': t} for i, t in L], open('lines.json', 'w'))
