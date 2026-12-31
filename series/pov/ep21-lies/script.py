"""The lies town. Lines: (id, gap before it, who, text). N = Otis telling it (e4, g2 = Otis out loud), G = Grandpa, Y = the mayor. Run: writes episode.json and cues.json."""
import json, os
L = [
 ('a1', .15, 'N', "In this town, every lie makes you one centimeter shorter."),
 ('b1', .45, 'N', "The mayor needs a ladder to get into bed."),
 ('b2', .30, 'N', "The man who sells used cars lives in a teacup."),
 ('b3', .35, 'N', "And nobody ever likes your haircut."),
 ('c1', .70, 'N', "My grandpa is the smallest man in town."),
 ('c2', .45, 'N', "The kids at school say he must be the biggest liar who ever lived."),
 ('c3', .45, 'N', "I asked him what he lied about."),
 ('c4', .55, 'G', "Eat your toast."),
 ('c5', .75, 'N', "So I stopped carrying him on my shoulder. I put him in my pocket."),
 ('d1', .80, 'N', "The best day was Sunday. On Sunday, I got a letter from my mom."),
 ('d2', .35, 'N', "She's on a ship, very far away. She always ends it the same way."),
 ('d3', .40, 'N', "Home soon, little bear."),
 ('d4', .90, 'N', "And every Monday, Grandpa was a little harder to find."),
 ('e1', .95, 'N', "Then one Sunday, there was no letter."),
 ('e2', .70, 'N', "I went to ask Grandpa."),
 ('e3', .60, 'N', "He was asleep on his desk. Next to a pen that was taller than he was."),
 ('e4', 1.0, 'N', "Home soon, little..."),
 ('f1', 2.2, 'N', "A hundred and sixty-one letters."),
 ('f2', 1.1, 'N', "A hundred and sixty-one centimeters."),
 ('g1', 2.2, 'N', "On Monday, I didn't put him in my pocket. I held him up, as high as I could."),
 ('g2', .70, 'N', "This is my grandpa. He's the biggest man in this town."),
 ('g3', .80, 'N', "Everybody looked at my feet."),
 ('g4', 2.4, 'N', "I didn't shrink."),
]
if __name__ == '__main__':
    json.dump({"slug": "lies-town", "title": "In this town, every lie makes you one centimeter shorter", "size": [1080, 1920], "fps": 30, "tail": 5.9, "js": ["font.js", "../lib.js", "../shots.js", "../town.js", "lips.js", "cast.js", "world.js", "hud.js", "story.js"], "clips": [{"id": i, "gap": g, "text": t} for i, g, w, t in L], "who": {i: w for i, g, w, t in L}, "key": [], "silence_ok": [], "whisper_ok": ["Mom", "mom", "161", "a"]}, open('episode.json', 'w'), indent=1)
    if os.path.exists('cuelist.py'): from cuelist import CUES; json.dump(CUES, open('cues.json', 'w'), indent=0)
