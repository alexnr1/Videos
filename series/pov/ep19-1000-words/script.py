"""1,000 words. Lines: (id, gap before it, who, text). N = the boy telling it (you), K = you out loud, P = Pip. Run: writes episode.json and cues.json."""
import json, os
L = [
 ('h1', .25, 'N', "In this town, you get a thousand words. For your whole life."),
 ('h2', .18, 'N', "I'm eleven. I have three left."),
 ('h3', .18, 'N', "That's my best friend. And that's a bus."),
 ('h4', .22, 'N', "Don't worry. Thinking is free."),
 ('a1', .45, 'N', "When you're born, the doctor gives you a counter."),
 ('a2', .16, 'N', "My first word was Mum. She cried. It wasn't the good kind."),
 ('a3', .18, 'N', "My second word was why. I said it four hundred times."),
 ('a4', .85, 'N', "Dad answered every one. Dad has a whiteboard now."),
 ('b1', .45, 'N', "At school, nobody answers the teacher. The teacher doesn't ask."),
 ('b2', .40, 'N', "At football, the crowd goes wild. This is wild."),
 ('b3', .55, 'N', "At weddings, you just say yep."),
 ('b4', .95, 'N', "Rich people buy their words. He bought forty thousand. He mostly talks about parking."),
 ('b5', .40, 'N', "My gran sold hers. It's a very nice sofa."),
 ('b6', .55, 'N', "And um counts as a word. I found that out in the school play."),
 ('c1', 2.5, 'N', "This is Pip. Pip has never said one word. Nobody knows why."),
 ('c2', .45, 'N', "I told Pip about a dream I had. It was a long dream. It had a lot of horses."),
 ('d1', .75, 'N', "So. Three left. And the bus."),
 ('d2', .22, 'N', "I can't get there in time. I tried waving. She waved back."),
 ('d3', .45, 'N', "So I spent them."),
 ('d4', .30, 'K', "Pip! Bus! Move!"),
 ('e1', 2.4, 'N', "And Pip, who has never said a word in her whole life, looked at me, and said"),
 ('e2', .75, 'P', "That's my bus."),
 ('e3', 1.5, 'N', "I have a lot to say about that."),
]
if __name__ == '__main__':
    json.dump({"slug": "1000-words", "title": "In this town, you get 1,000 words for life", "size": [1080, 1920], "fps": 30, "tail": 1.0, "js": ["../lib.js", "../shots.js", "../ep4-30-seconds/world.js", "world.js", "hud.js", "story.js"], "clips": [{"id": i, "gap": g, "text": t} for i, g, w, t in L], "who": {i: w for i, g, w, t in L}, "key": [], "silence_ok": [], "whisper_ok": ["mum", "Mum", "Pip", "pip", "yep", "um", "hers"]}, open('episode.json', 'w'), indent=1)
    if os.path.exists('cuelist.py'): from cuelist import CUES; json.dump(CUES, open('cues.json', 'w'), indent=0)
