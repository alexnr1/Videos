# THE BLACKOUT, Episode 2: Day 2 (both paths: A go to the school / B stay home). Every tip is a real, checked fact:
#  - dead traffic light = treat as an all-way stop (rule in most US states and many other places)
#  - crowd safety: arms up in front of the chest like a boxer, move sideways/diagonally to the edge, never against the push
#  - toilet: no water pressure, the tank won't refill; pour a bucket quickly into the bowl to flush
#  - food: USDA, discard perishables above 40 F (4 C) for over 2 hours; "When in doubt, throw it out"
#  - candles start thousands of US home fires a year (NFPA ~7,400/yr); use flashlights in outages
#  - Texas, Feb 2021: about 4.5 million homes and businesses lost power, some for days; CO poisonings killed people
# id, scene, caption text, spoken text (None = same)
L = [
('h1','hook',"Day 2. 3 PM. Jay is banging on your door, and you have to choose. Go with him to the school, or stay home.","Day two. Three in the afternoon. Jay is banging on your door, and you have to choose. Go with him to the school, or stay home."),
('h2','split',"Some of you said go. Some of you said stay. So today, you're going to live both.",None),
('h3','title',"The Blackout. Day 2.","The Blackout. Day two."),
('a1','streetA',"Path A. You grab your flashlight, a bottle of water and the last of your cash, and you follow Jay outside.",None),
('a2','streetA',"The traffic lights are dead. Cars creep into the junction, and nobody knows who goes first.",None),
('a3','info_junction',"In many places, the rule is simple. A dead traffic light counts as a stop sign. Everyone stops, then goes one at a time.",None),
('a4','school',"The school is packed. Hundreds of people, one long line, and a single truck of water.",None),
('a5','crowd',"Then someone shouts that the water is running out, and the whole crowd surges forward.",None),
('a6','info_crowd',"In a crowd this tight, the danger isn't getting hit. It's being squeezed so hard you can't breathe.",None),
('a7','info_crowd',"So you keep your arms up in front of your chest, like a boxer, to protect your lungs. And you move sideways, toward the edge. Never against the push.",None),
('a8','crowd',"You lose Jay. But this morning, you both agreed on a plan. If we get split up, meet at the flagpole.",None),
('a9','flagpole',"Twenty minutes later, you find him there. Between you, you've got two packs of water and a wind-up radio a volunteer pushed into your hands.",None),
('a10','dusk',"You walk home as the sun goes down. Behind you, the line is still growing.",None),
('b1','stay',"Path B. You tell Jay no. You lock the door, and the apartment goes very quiet.",None),
('b2','toilet',"An hour later, you need the toilet. You flush, and nothing happens. Without water pressure, the tank never refills.",None),
('b3','toilet',"But you filled the bathtub. You pour a bucket of that water quickly into the bowl, and it flushes. No pressure needed.",None),
('b4','kitchenB',"Next, the fridge. It's been off for almost a whole day.",None),
('b5','info_food',"Food safety experts have one rule. If meat, milk or leftovers sit above 4 degrees Celsius for more than 2 hours, throw them out. When in doubt, throw it out.","Food safety experts have one rule. If meat, milk or leftovers sit above four degrees Celsius for more than two hours, throw them out. When in doubt, throw it out."),
('b6','kitchenB',"So dinner is cold beans, straight from the can. Somehow, it's the best thing you've ever eaten.",None),
('b7','candles',"When it gets dark, you light a candle. Then another. And you fall asleep on the sofa.",None),
('b8','fire',"You wake up to smoke. A candle has tipped over onto a magazine. You smother it with a thick wet towel, and it goes out.",None),
('b9','info_candle',"Candles start thousands of house fires every year. In a blackout, use flashlights. And never fall asleep with a flame still burning.",None),
('b10','handle',"Then, at 2 in the morning, someone tries your door handle.","Then, at two in the morning, someone tries your door handle."),
('b10b','handle',"Slowly. You hold your breath. After a long moment, the footsteps walk away.",None),
('c1','nightsplit',"Two different days. Two different versions of you. But that night, both of you hear the same thing.",None),
('c2','radio',"The radio crackles. The damage is worse than anyone thought. Some areas could be without power for a week.",None),
('c3','real',"This happens for real. In February 2021, a winter storm cut power to about 4.5 million homes and businesses in Texas. Some had no power for days.","This happens for real. In February twenty twenty-one, a winter storm cut power to about four and a half million homes and businesses in Texas. Some had no power for days."),
('c4','real',"To stay warm, some people ran cars and grills indoors, and carbon monoxide killed them. The mistake from Day 1 is real.","To stay warm, some people ran cars and grills indoors, and carbon monoxide killed them. The mistake from day one is real."),
('c5','lesson',"So here's the lesson of Day 2. Going out gets you supplies, but it costs you risk. Staying in keeps you safe, but home has its own dangers.","So here's the lesson of day two. Going out gets you supplies, but it costs you risk. Staying in keeps you safe, but home has its own dangers."),
('c6','choice',"Your Day 1 votes decide which of these paths becomes real in Day 3.","Your day one votes decide which of these paths becomes real in day three."),
('c7','choice',"So comment A if you went, or B if you stayed. And tell me which one you think survives the week.",None),
]
import json
json.dump([{'id': i, 'ref': '/home/user/Videos/work/tts/refs/ref_host.wav', 'text': say or show} for i, sc, show, say in L], open('lines.json', 'w'))
json.dump([[i, sc, show] for i, sc, show, say in L], open('script.json', 'w'))
print(len(L), sum(len((say or show).split()) for i, sc, show, say in L), 'words')
