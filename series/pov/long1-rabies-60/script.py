#!/usr/bin/env python3
"""The one script (made-up story, true facts: see SCRIPT.md). Writes episode.json, cues.json and the lines for the free local voice.
L = (id, gap before, text, who).  V = the virus tells the story, M = Mia (little sister), U = Mum, O = doctor"""
import json, os
L = [
 # hook
 ('h1', .5, "This bat is about to bite you. And you won't feel a thing.", 'V'), ('h2', .5, "That's how I get in.", 'V'),
 ('h3', .5, "I'm rabies. And once I reach your brain, almost nobody on Earth can save you.", 'V'),
 ('h4', .5, "But I'm slow. I need sixty days. So you have sixty days, to stop me.", 'V'),
 # 1 the bite
 ('a1', 2.2, "Night one. It's hot, so you left the window open.", 'V'), ('a2', .7, "Is that a bat?", 'M'), ('a3', .4, "You wave a towel. It flies out. You both laugh.", 'V'),
 ('a4', .9, "And then you see this. Two tiny dots. They don't even hurt.", 'V'), ('a5', .6, "Should we tell Mum?", 'M'), ('a6', .6, "That is the most important question of your life.", 'V'),
 ('a7', .5, "And you say, no, it's fine. Go back to bed.", 'V'), ('a8', .9, "Thank you.", 'V'),
 # 2 in the finger
 ('b1', 3.1, "Day five. This is me. I look like a bullet. And I'm in your finger.", 'V'), ('b2', .5, "I sit in the muscle, and I make copies of myself. Very quietly. Your guards walk straight past me.", 'V'),
 ('b3', .5, "You have no fever. No pain. Even the dots are gone.", 'V'), ('b4', .6, "Right now, a few injections would finish me. So please, don't look me up.", 'V'),
 # 3 the poster
 ('c1', 2.2, "Day nineteen. There's a poster at your school.", 'V'), ('c2', .8, "Been touched by a bat? Tell someone today. You look right at it.", 'V'), ('c3', .7, "And then the bell rings. I love that bell.", 'V'),
 # 4 the nerve
 ('d1', 2.2, "Day thirty one. I found a nerve. Think of it as a railway line, with only one stop.", 'V'), ('d2', .5, "I climb a few centimetres a day. Your wrist. Your elbow. Your shoulder.", 'V'),
 # 5 the news
 ('e1', 2.2, "Day forty four. It's on the news. A bat with rabies, two streets from your house.", 'V'), ('e2', .5, "Mia looks at you.", 'V'), ('e3', .4, "Tell her.", 'M'),
 ('e4', .5, "One sentence, and I lose. You still have time.", 'V'), ('e5', .7, "You change the channel.", 'V'),
 # 6 the tingle
 ('f1', 2.2, "Day fifty eight. Your finger starts to tingle. Exactly where the dots were.", 'V'), ('f2', .5, "You're hot. Your head hurts. Everyone says it's just the flu.", 'V'),
 ('f3', .7, "It's not the flu. And now, it's too late.", 'V'),
 # 7 the brain
 ('g1', 2.4, "Day sixty. Hello, brain.", 'V'), ('g2', .8, "Look at all these lights. And I only need a few switches.", 'V'), ('g3', .6, "First, I turn off sleep.", 'V'), ('g4', .8, "Then, I make the shadows move.", 'V'),
 ('g5', 1.3, "Then I go to your mouth. Because that's how I get out. I'm in your spit now.", 'V'), ('g6', .5, "Just one sip, love.", 'U'), ('g7', .5, "And if you try to drink, your throat slams shut.", 'V'),
 ('g8', .9, "Now even the sound of water scares you. Even the wind.", 'V'),
 # 8 the hospital
 ('i1', 2.2, "Day sixty two. Mia finally tells them. The bat. The towel. The two dots.", 'V'), ('i2', .5, "When was this?", 'O'), ('i3', .4, "Two months ago.", 'M'), ('i4', .7, "The doctor goes very quiet.", 'V'),
 ('i5', .7, "In two thousand and four, in Wisconsin, doctors put a girl with rabies into a deep sleep, and waited. She lived.", 'V'), ('i6', .5, "They have tried it many times since. It almost never works.", 'V'),
 ('i7', .7, "So Mum holds your hand. The same hand I came in through.", 'V'), ('i8', .8, "And I win.", 'V'),
 # 9 the rewind
 ('j1', 1.85, "Wait. What are you doing?", 'V'), ('j2', .5, "No. No, no, no. Not back there.", 'V'), ('j3', 1.6, "Should we tell Mum?", 'M'), ('j4', .5, "Say it's fine. Go on. Say it's fine.", 'V'), ('j6', 1.6, "Oh no.", 'V'),
 # 10 you win
 ('k1', .8, "She washes it. With soap. For fifteen whole minutes.", 'V'), ('k2', .5, "Then, a doctor. One needle around the bite. And one in your arm.", 'V'), ('k3', .5, "Day three, another one. Day seven. Day fourteen.", 'V'),
 ('k4', .6, "And now, your guards know exactly what I look like.", 'V'), ('k5', 1.2, "I never even got out of your finger.", 'V'),
 # 11 the end
 ('l1', 1.8, "Day sixty. This was supposed to be my day. And you're drinking a glass of water.", 'V'), ('l2', .6, "Well done. You beat me with one word.", 'V'),
 ('l3', .8, "But somewhere in the world, I still win, about every twelve minutes.", 'V'), ('l4', .7, "So if you ever wake up, and there's a bat in your room...", 'V'), ('l5', .9, "just say it's fine.", 'V'),
 ('m1', 1.4, "The most famous boy who ever beat me was nine years old. His story is right here.", 'V'),
]
if __name__ == '__main__':
    from cuelist import CUES as Q
    D = os.path.dirname(os.path.abspath(__file__)); json.dump({'slug': 'rabies-60-days', 'title': '60 Days Before Rabies Reaches Your Brain', 'size': [1920, 1080], 'fps': 30, 'tail': 7.5, 'js': ['../lib.js', '../shots.js', '../ep16-awake/world.js', 'inside.js', 'world.js', *[f for f in ('hud.js', 'story1.js', 'story2.js', 'test.js') if os.path.exists(f'{D}/{f}')]],
        'clips': [{'id': i, 'gap': g, 'text': t} for i, g, t, w in L], 'who': {i: w for i, g, t, w in L}, 'key': [], 'silence_ok': [], 'whisper_ok': ['mum', 'Mum', 'sixty', 'nineteen', 'thirty', 'forty', 'fifty', 'two', 'Mia', 'fifteen', 'twelve', 'four', 'spit', 'centimetres']}, open(f'{D}/episode.json', 'w'), indent=1); json.dump(Q, open(f'{D}/cues.json', 'w'), indent=0)
    R = {'V': 'refs/bm_lewis.wav', 'M': 'refs/bf_lily.wav', 'U': 'refs/bf_emma.wav', 'O': 'refs/bm_daniel.wav'}; ls = [{'id': i, 'ref': R[w], 'text': t} for i, g, t, w in L]
    W = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../work/tts'); json.dump(ls[::2], open(W + '/rb0.json', 'w')); json.dump(ls[1::2], open(W + '/rb1.json', 'w')); print(len(L), 'lines', sum(len(x[2].split()) for x in L), 'words')
