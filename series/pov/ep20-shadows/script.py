"""The shadow town. Lines: (id, gap before it, who, text). N = the kid telling it (d3, e6 = the kid out loud), M = the man at the theater, W = Mom. Run: writes episode.json and cues.json."""
import json, os
L = [
 ('a1', .20, 'N', "In this town, your shadow stays in the place you were happiest."),
 ('a2', .22, 'N', "If you get happier somewhere else, it gets up, and walks there."),
 ('b1', .35, 'N', "Mister Boone's is at the old dance hall. He visits it on Fridays."),
 ('b2', .75, 'N', "The mayor's is outside the ice cream shop. He says there's been a mistake."),
 ('b3', .45, 'N', "My teacher's is at the train station. It's still waving."),
 ('b4', .80, 'N', "Mine's on the big hill, where I learned to ride my bike. Mom had to work."),
 ('b5', .60, 'N', "And my mom lost hers."),
 ('c1', .60, 'N', "That's what she says. When people ask, she looks at her shoes."),
 ('c2', .55, 'N', "So for her birthday, I went to find it."),
 ('c3', .30, 'N', "I looked everywhere a person could be happy."),
 ('c4', 1.05, 'N', "Then I found a poster, under her bed. My mom used to sing. On a real stage."),
 ('d1', .60, 'N', "The man at the theater remembered her."),
 ('d2', .35, 'M', "Her shadow stood right there, for years. Then one night, it walked out."),
 ('d3', .55, 'N', "When?"),
 ('d4', .75, 'M', "Nine years ago. In March."),
 ('d5', 1.10, 'N', "I'm nine. My birthday's in March."),
 ('e1', 1.30, 'N', "So that's when she stopped being happy. When she got me."),
 ('e2', 1.60, 'N', "I took the poster up to the attic, so she'd never have to look at it."),
 ('e3', .80, 'N', "And somebody was already there. Sitting on the floor, next to my old crib."),
 ('e4', 1.35, 'N', "It was Mom's shadow. It was still singing."),
 ('e5', 2.30, 'W', "You weren't supposed to find that."),
 ('e6', .70, 'N', "You said you lost it."),
 ('e7', 1.10, 'W', "I didn't want you to feel bad for growing up."),
 ('f1', 2.60, 'N', "On Sunday, Mom didn't go to work. I can ride by myself now. She held my bike anyway."),
 ('f2', 1.10, 'N', "On Monday, the crib was empty."),
 ('f3', .55, 'W', "Huh. I lost it again."),
 ('f4', .75, 'N', "But I knew where to look."),
]
if __name__ == '__main__':
    json.dump({"slug": "shadow-town", "title": "In this town, your shadow stays where you were happiest", "size": [1080, 1920], "fps": 30, "tail": 3.6, "js": ["../lib.js", "../shots.js", "../town.js", "lips.js", "cast.js", "world.js", "hud.js", "story.js"], "clips": [{"id": i, "gap": g, "text": t} for i, g, w, t in L], "who": {i: w for i, g, w, t in L}, "key": [], "silence_ok": [], "whisper_ok": ["mister", "Mister", "Boone's", "Huh", "huh", "Mom", "mom"]}, open('episode.json', 'w'), indent=1)
    if os.path.exists('cuelist.py'): from cuelist import CUES; json.dump(CUES, open('cues.json', 'w'), indent=0)
