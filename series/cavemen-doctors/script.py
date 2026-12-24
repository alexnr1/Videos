#!/usr/bin/env python3
"""The one script. Writes episode.json (clips), cues.json and the lines for the free local voice (work/tts/cb2.py).
L = (id, gap before, text shown, optional text spoken)"""
import json, os
L = [
 # hook
 ('h1', .4, "Thirty one thousand years ago, on the island of Borneo, somebody cut off a child's leg."), ('h2', .45, "On purpose. Probably with a sharp stone."),
 ('h3', .5, "And the strangest part? The child lived."), ('h4', .45, "For at least six more years. No hospital. No soap. No doctor."),
 ('h5', .5, "So how did cavemen survive without doctors? There's only one way to find out."), ('h6', .3, "You're about to be the patient."),
 # 1 the cut
 ('a1', 3.7, "Day one. You've been in the Stone Age for nine seconds, and you've already fallen over."), ('a2', .4, "It's only a cut. At home, you'd get a plaster. Maybe one with a dinosaur on it."),
 ('a3', .5, "But out here, a small cut is a door. And look who's waiting outside."), ('a4', .7, "Without antibiotics, one infected scratch can kill you. So what do you do?"),
 ('a5', .6, "Well, in twenty twenty two, scientists in Sumatra were watching a wild orangutan called Rakus. He had a nasty wound on his face.", "Well, in twenty twenty two, scientists in Sumatra were watching a wild orangutan called Rakoos. He had a nasty wound on his face."),
 ('a6', .4, "He picked the leaves of one particular vine. He chewed them up. And he dabbed the juice on the wound."), ('a7', .4, "Then he covered it with the mush. Like a plaster."),
 ('a8', .5, "Within five days, it had closed. And people who live there use the very same plant as medicine."), ('a9', .5, "He had no doctor, and no book. So some scientists think that treating wounds could be older than humans."),
 ('a10', .5, "Which means cavemen didn't start from nothing. Even an ape has a first aid kit."), ('a11', .6, "So a kind old man chews up a leaf, and spits it on your knee. Say thank you."),
 # 2 the tooth
 ('b1', 2.7, "Day nine. You've got toothache. And the nearest dentist is... him."), ('b2', .7, "In a cave in Siberia, scientists found a Neanderthal tooth with a deep hole in it. It's about fifty nine thousand years old."),
 ('b3', .4, "They think somebody drilled it. By hand. With a tiny stone point, twisted between finger and thumb."), ('b4', .5, "To test the idea, they drilled some modern teeth the same way. One of them came out of the scientist's own mouth."),
 ('b5', .5, "And the marks looked almost the same."), ('b6', .4, "The old tooth was even worn down afterwards. So the patient got up, and kept on chewing."),
 ('b7', .5, "Not everyone is convinced. Some experts think it could just be a very determined toothpick."), ('b8', .6, "But thirteen thousand years ago, in Italy, somebody scraped out two front teeth, and filled them."),
 ('b9', .4, "Filled them with what? Bitumen. That's the black, sticky stuff in roads.", "Filled them with what? Bitchumen. That's the black, sticky stuff in roads."), ('b10', .4, "There were bits of hair in it too. Nobody knows why. Best not to ask."), ('b11', .6, "So open wide. This is going to taste like a car park."),
 # 3 the fever
 ('c1', 2.7, "Day thirty. You ate something. You're not sure what. Neither is your stomach."), ('c2', .5, "There's no chemist. So what did they take? The answer was stuck to their teeth."),
 ('c3', .5, "Neanderthals didn't have toothpaste. And the gunk on their teeth set like concrete, with tiny traces of their food trapped inside."), ('c4', .5, "Almost fifty thousand years later, scientists scraped some off, from a cave in Spain."),
 ('c5', .5, "They found yarrow and camomile. Both are bitter, and there's hardly any food in them. So why eat them? Maybe, because they helped.", "They found yarrow and camomile. Both are bitter, and there's hardly any food in them. So why eat them? Maybe, because they helped."),
 ('c6', .6, "One young Neanderthal seems to have had a rotten tooth and a stomach bug. And in his plaque, there was poplar. It has a natural painkiller in it, from the same family as aspirin."),
 ('c7', .5, "And there were traces of the kind of mould that gives us penicillin."), ('c8', .5, "That doesn't prove he knew. He might just have eaten some mouldy leaves."), ('c9', .4, "But he was ill, and he was chewing painkillers. That's a very good guess."),
 ('c10', .6, "So here's your medicine. It tastes like a lawn. Swallow."),
 # 4 the fall
 ('d1', 2.7, "Day fifty eight. You fell off a cliff. Only a small one. But you hit every part of it."), ('d2', .5, "Now you can't hunt, you can't run, and you can't carry anything. For a wild animal, that's usually the end."),
 ('d3', .7, "But meet Shanidar One. A Neanderthal, from a cave in Iraq.", "But meet Shannidar One. A Neanderthal, from a cave in Iraq."), ('d4', .5, "A blow to the face probably left him blind in one eye. His right arm was gone below the elbow. His leg was damaged."),
 ('d5', .4, "And bone had grown inside his ears, so he could barely hear. In bear country."), ('d6', .7, "He should have been somebody's lunch. Instead, he lived into his forties. For a Neanderthal, that's old."),
 ('d7', .6, "How? Someone brought him food. Someone kept watch. Someone waited for him. For years."), ('d8', .7, "And he wasn't the only one. In Spain, scientists found the ear bone of a Neanderthal child. They named the child Tina."),
 ('d9', .4, "The shape of that ear is linked to Down syndrome. It would have been hard to hear, and hard to keep your balance."), ('d10', .5, "And Tina lived to be at least six. That's six years of somebody saying, hold on to me."),
 ('d11', .7, "That might be the oldest medicine there is. Not a plant. A person."),
 # 5 the head
 ('e1', 2.7, "Day ninety. You've got a headache. And everyone is looking at you very strangely."), ('e2', .5, "Because somebody has had an idea. And the idea... is a hole."),
 ('e3', .6, "This is real. It's called trepanning. More than a thousand Stone Age skulls have been found with a hole made in them on purpose."), ('e4', .4, "Most of them belonged to early farmers, not Ice Age hunters. But they still did it with stone tools."),
 ('e5', .6, "Now look at the edge of the hole. It's smooth. That's new bone, growing back."), ('e6', .5, "And dead people don't grow bone. So a lot of these patients got up, and went home."),
 ('e7', .5, "Why did they do it? Nobody knows. Maybe head injuries. Maybe pain. Maybe bad spirits."), ('e8', .6, "You tell them your headache has gone. It's a miracle. You're cured."),
 # 6 the leg
 ('f1', 2.7, "Which brings us back to Borneo. And the child."), ('f2', .6, "When they dug up the skeleton, the left foot was missing. You might think it was an accident. Or a crocodile."),
 ('f3', .5, "But crocodiles crush. Falling rocks smash. And this was a clean cut."), ('f4', .5, "The bone had healed over, with no sign of infection. In a hot, wet rainforest."),
 ('f5', .6, "So think about what that person had to know. Where the blood runs. How to stop it. How to keep the wound clean, day after day after day."), ('f6', .5, "The scientists think they used plants. If you know what you're looking at, a rainforest is one giant medicine cabinet."),
 ('f7', .6, "Before this, the oldest amputation we knew of was about seven thousand years old. This one beat it... by twenty four thousand years."), ('f8', .7, "And then came the hard part. That child grew up in steep, rocky country, on one leg."),
 ('f9', .5, "Six to nine more years. Somebody helped them climb. Somebody made sure they ate."), ('f10', .7, "And when they died, at around twenty, somebody laid them down carefully. With a stone above their head, and a stone on each arm."),
 # 7 the catch
 ('g1', 1.6, "Now, the honest bit. This was not a golden age."), ('g2', .4, "We can't ask the Ice Age. But scientists have looked at hunter gatherers in modern times. About four in ten children never reached fifteen."),
 ('g3', .6, "That's why people say cavemen died at thirty. It's an average, dragged down by all those children."), ('g4', .5, "If you did grow up, the most common age to die was around seventy."), ('g5', .5, "So there were grandparents. And grandparents know which leaf."),
 # 8 the answer
 ('i1', 1.3, "So how did cavemen survive without doctors?"), ('i2', .6, "They didn't."), ('i3', .7, "They had someone who knew the plants. Someone with very steady hands. And someone who sat up with you all night."),
 ('i4', .6, "The doctor... was everybody."), ('i5', 1.1, "So you've had a cut, a tooth, a fever, a fall, and very nearly a hole in the head. And you're still here."),
 ('j1', .8, "Be honest. Which one would have got you?"),
]



SHORTS = [{'id': 'rakus', 'fit': 1, 'from': 'a5', 'to': 'C2-0.1', 'top': ['THIS APE KNOWS', 'MEDICINE']}, {'id': 'dentist', 'fit': 1, 'from': 'b2', 'to': 'b8-0.1', 'top': ['THE 59,000 YEAR OLD', 'DENTIST']}, {'id': 'filling', 'fit': 1, 'from': 'b8', 'to': 'C3-0.1', 'top': ['A FILLING MADE OF', 'ROAD']}, {'id': 'teeth', 'fit': 1, 'from': 'c2', 'to': 'C4-0.1', 'top': ['THE ANSWER WAS STUCK', 'TO THEIR TEETH']}, {'id': 'lunch', 'fit': 1, 'from': 'd3', 'to': 'd8-0.1', 'top': ['HE SHOULD HAVE BEEN', 'LUNCH']}, {'id': 'tina', 'fit': 1, 'from': 'EARB', 'to': 'C5-0.1', 'top': ['THE KINDEST THING', 'CAVEMEN DID']}, {'id': 'hole', 'fit': 1, 'from': 'e1', 'to': 'C6-0.1', 'top': ['1,000 SKULLS WITH A', 'HOLE IN THE HEAD']}, {'id': 'leg', 'fit': 1, 'from': 'f2', 'to': 'g1-0.1', 'top': ['THE 31,000 YEAR OLD', 'OPERATION']}]
if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    E = json.load(open('episode.json')) if os.path.exists('episode.json') else {}
    E['clips'] = [{'id': x[0], 'gap': x[1], 'text': x[2]} for x in L]
    E.update({'slug': 'how-cavemen-survived-without-doctors', 'title': 'HOW DID CAVEMEN SURVIVE WITHOUT DOCTORS?', 'size': [1920, 1080], 'rigs': [], 'js': ['../inside-your-body/cast.js', '../cavemen-winter/world.js', 'world.js', 'story1.js', 'story2.js'], 'voice_gain': 1.8, 'whisper': 'small.en', 'whisper_ok': [], 'loud_at': {}, 'fps': 30, 'shorts': SHORTS, 'tail': 9, 'preset': 'fast', 'max_mb': 92, 'peak': 0.6, 'key': ['CUT', 'STONE', 'LIVED', 'DOCTOR', 'DOCTORS', 'PATIENT', 'KILL', 'ORANGUTAN', 'LEAVES', 'PLASTER', 'TOOTH', 'DRILLED', 'BITUMEN', 'HAIR', 'TOOTHPICK', 'PENICILLIN', 'ASPIRIN', 'POPLAR', 'TEETH', 'SHANIDAR', 'BLIND', 'BEAR', 'FORTIES', 'TINA', 'PERSON', 'HOLE', 'SKULLS', 'BONE', 'CROCODILE', 'INFECTION', 'BLOOD', 'LEG', 'SEVENTY', 'THIRTY', 'EVERYBODY']})
    import cuelist; json.dump(cuelist.CUES, open('cues.json', 'w'), indent=0)
    json.dump(E, open('episode.json', 'w'), indent=1)
    REF = '/home/user/Videos/work/tts/refs/bm_fable.wav'
    J = [{'id': x[0], 'ref': REF, 'text': x[3] if len(x) > 3 else x[2], 'hear': x[2]} for x in L]
    for k in range(2): json.dump(J[k::2], open(f'/home/user/Videos/work/tts/doc{k}.json', 'w'))
    print(len(L), 'lines', sum(len(x[2].split()) for x in L), 'words', 'gaps', sum(x[1] for x in L))
