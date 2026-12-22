#!/usr/bin/env python3
"""The one script. Writes episode.json (clips) and lines.json for the free local voice (work/tts/cb2.py).
L = (id, gap before, text shown, optional text spoken)"""
import json, os
L = [
 # hook
 ('h1', .5, "It's minus twenty. You're wearing pyjamas."), ('h2', .35, "And the nearest radiator is eighteen thousand years away."),
 ('h3', .7, "You have no coat, no lighter, and no idea."), ('h4', .4, "But the people who live here do this every single winter."), ('h5', .35, "So how do they survive it? And how long would you last?"),
 # 1 home
 ('a1', 2.7, "Your first idea is a good one. Find a cave. They're cavemen. It's in the name."), ('a2', .5, "Bad news. Deep caves are dark, damp, and sometimes... already taken."),
 ('a3', 1.3, "Most people didn't live deep inside caves at all."), ('a4', .3, "They used rock shelters. A big overhang with a view, like a balcony with no landlord."), ('a5', .4, "And they improved them, blocking out the wind to keep the warm air in."),
 ('a6', .6, "And where there was no rock? They built houses. Out of mammoths."), ('a7', .8, "In Ukraine, there are rings of mammoth bones about eighteen thousand years old."), ('a8', .3, "Skulls, jaws and leg bones, stacked up like the world's worst flat pack furniture."),
 ('a9', .5, "Many of those bones were probably collected from animals that were already dead. Which is still a very heavy hobby."), ('a10', .5, "And one of them may have been used, on and off, for up to four hundred years."), ('a11', .4, "Your sofa has a two year guarantee."),
 # 2 fire
 ('b1', 2.7, "So you've got walls. You're still freezing. You need fire."), ('b2', .4, "You rub two sticks together. You get... a blister."),
 ('b3', .8, "Here's how old this trick is."), ('b4', .3, "In an old clay pit in England, scientists found burnt earth, cracked flint, and two little pieces of a mineral called pyrite."), ('b5', .4, "Hit pyrite with flint, and it makes sparks."),
 ('b6', .6, "But pyrite is rare around there. So somebody went and got it. On purpose."), ('b7', .4, "Four hundred thousand years ago."), ('b8', .6, "It's the oldest proof of fire making ever found. And it probably wasn't even our species."), ('b9', .3, "It was probably early Neanderthals."),
 ('b10', .6, "So while you're crying at two sticks, remember. That was already an old trick."),
 # 3 clothes
 ('c1', 2.7, "Now you're toasty at the front. Your back is an ice lolly."), ('c2', .3, "Fire doesn't follow you around. Clothes do."),
 ('c3', .5, "And we know roughly how old clothes are, thanks to the most disgusting clock in science. Lice."), ('c4', .5, "Head lice live in hair. Clothing lice live in clothes. So when did they split up?"), ('c5', .4, "Their DNA says about a hundred and seventy thousand years ago. No clothes, no clothing lice."),
 ('c6', .6, "But a loose fur is just a blanket with ambitions. The wind walks straight in."), ('c7', .7, "The fix was tiny. A needle... with an eye."), ('c8', .4, "The oldest ones we know come from Siberia, about forty thousand years ago."),
 ('c9', .4, "Now you can sew clothes that actually fit. Layers. Hoods. Trousers with no draught."), ('c10', .5, "You're not just surviving any more. You're wearing the winter collection."),
 # 4 food
 ('d1', 2.7, "But now you're hungry. So you catch a rabbit. And another. And another."), ('d2', .5, "And you start to feel... terrible."), ('d3', .5, "It's called rabbit starvation. Eat nothing but very lean meat, and your body can't cope."), ('d4', .3, "You can be completely stuffed, and still be in trouble."),
 ('d5', .4, "What you need in winter is the bit you cut off your bacon. Fat."), ('d6', .6, "And they knew it. By a lake in Germany, a hundred and twenty five thousand years ago, Neanderthals smashed up the bones of at least a hundred and seventy two big animals."), ('d7', .3, "Then they heated them in water to get the grease out. Scientists call it a fat factory."),
 ('d8', .7, "They may even have had tins. In a cave in Israel, people seem to have saved deer leg bones with the skin still on."), ('d9', .3, "So scientists tried it. In autumn weather, the marrow inside kept for up to nine weeks."), ('d10', .5, "So your cupboard is a pile of legs. Congratulations! You have a pantry."),
 ('d11', .7, "And when it ran out, you went hunting. In the coldest part of the Ice Age, people in Austria hunted reindeer mostly in winter."), ('d12', .3, "They didn't hide from the cold. They went to work in it."),
 # 5 bed
 ('e1', 2.7, "Now it's night. It's long, it's dark, and your bed is a rock."), ('e2', .4, "So make a better one. In South Africa, people were laying down thick grass at least two hundred thousand years ago. On top of ash."), ('e3', .4, "Why ash? Because it helps keep crawling insects out."),
 ('e4', .5, "They burned camphor bush too, and people still use that to keep bugs away."), ('e5', .4, "So your average caveman had a mattress, a bug barrier, and a scented candle."), ('e6', .3, "You have a phone that falls on your face."),
 # 6 the real answer
 ('f1', 1.6, "But there's one more thing. And without it, none of this works."), ('f2', .7, "Because you can have the walls, the fire, the furs, the fat and the bed... and on your own, you're still finished."),
 ('f3', 1.0, "Someone sewed your hood. Someone found that pyrite."), ('f4', .3, "And someone taught someone, who taught someone, for thousands of winters."),
 ('f5', .7, "We can't hear what they said around those fires. But one scientist listened to hunter gatherers in the Kalahari."), ('f6', .4, "In the daytime, they talked about work, and moaned about each other."), ('f7', .4, "But at night, by the fire, eighty one percent of the talk... was stories."),
 ('f8', 1.6, "So how did cavemen survive winter?"), ('f9', .4, "They weren't tougher than you. Most of them weren't even in caves."), ('f10', .4, "They had a very good coat, a very old fire... and each other."),
 ('g1', 1.3, "So be honest. Dropped into the Ice Age tonight, in what you're wearing right now... how long do you last?"),
]

CUES = {'PYJ': "h1:you're-0.08", 'LONG': 'h5:and-0.1', 'TAKEN': 'a2:already-0.12', 'OUT': 'a2.end+0.55', 'BALC': 'a4:like-0.1', 'MAMM': 'a6:out-0.1', 'Y18': 'a7:about-0.05', 'HOBBY': 'a9:which-0.1', 'GUAR': 'a11:two-0.05',
 'FREEZ': 'b1:still', 'NEEDF': 'b1:you-0.1', 'BLIST': 'b2:a-0.05', 'BURNT': 'b4:burnt-0.1', 'CRACK': 'b4:cracked-0.1', 'PYR': 'b4:pyrite-0.15', 'SPARK': 'b5:sparks-0.1', 'PURP': 'b6:on-0.1', 'SPEC': 'b8:and-0.05', 'OLDT': 'b10:that-0.1',
 'LOLLY': 'c1:your-0.1', 'CLOTH': 'c2:clothes-0.1', 'LICE': 'c3:lice-0.12', 'SPLIT': 'c4:so-0.1', 'Y170': 'c5:about-0.05', 'NOCL': 'c5:no#1-0.1', 'WINDW': 'c6:the-0.1', 'EYE': 'c7:eye-0.1', 'SIB': 'c8:siberia-0.1', 'Y40': 'c8:about-0.05',
 'LAYER': 'c9:layers-0.1', 'HOODS': 'c9:hoods-0.1', 'TROUS': 'c9:trousers-0.1', 'WINTC': "c10:you're#2-0.1", 'ANO1': 'd1:and#1-0.05', 'ANO2': 'd1:and#2-0.05', 'TERR': 'd2:terrible-0.1', 'LEAN': 'd3:lean-0.3', 'TROUB': 'd4:still-0.1',
 'FATW': 'd5:fat-0.12', 'Y125': 'd6:hundred#1-0.1', 'SMASH': 'd6:neanderthals-0.1', 'N172': 'd6:hundred#2-0.15', 'FACT': 'd7:scientists-0.1', 'ISR': 'd8:israel-0.4', 'KEPTM': 'd9:marrow-0.1', 'CONG': 'd10:congratulations-0.1', 'AUST': 'd11:people-0.1',
 'WORK': 'd12:they#2-0.05', 'ROCKB': 'e1:your-0.05', 'SAF': 'e2:south-0.1', 'GRAS': 'e2:grass-0.4', 'Y200': 'e2:two-0.1', 'ASHW': 'e2:thick-0.5', 'CRAWL': 'e3:because+0.1', 'MATT': 'e5:mattress-0.1', 'BUGB': 'e5:bug-0.1', 'CAND': 'e5:scented-0.1', 'FACE': 'e6:falls+0.25',
 'WALLS': 'f2:walls-0.1', 'FIREW': 'f2:fire-0.1', 'FURS': 'f2:furs-0.1', 'FATI': 'f2:fat-0.1', 'BEDI': 'f2:bed-0.1', 'OWN': 'f2:on-0.1', 'FIN': 'f2:still-0.05', 'PYRF': 'f3:someone#2-0.1', 'KALA': 'f5:kalahari-0.3', 'MOAN': 'f6:and-0.05',
 'STOR': 'f7:stories-0.1', 'N81': 'f7:eighty-0.1', 'NOTC': 'f9:most-0.1', 'OLDF': 'f10:a#2-0.05', 'EACH': 'f10:each-0.25', 'HOWL': 'g1:how-0.15', 'END1': 'g1.end+0.5'}
CUES.update({x[0]: x[0] + '-0.12' for x in L}); CUES['h1'] = 'h1-0.5'; CUES.update({f'C{i + 1}': f'{q}1-2.5' for i, q in enumerate('abcde')})
if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    E = json.load(open('episode.json')) if os.path.exists('episode.json') else {}
    E['clips'] = [{'id': x[0], 'gap': x[1], 'text': x[2]} for x in L]; E.update({'slug': 'how-cavemen-survived-winter', 'title': 'HOW DID CAVEMEN SURVIVE WINTER?', 'size': [1920, 1080], 'rigs': [], 'js': ['../inside-your-body/cast.js', 'world.js', 'story1.js', 'story2.js'], 'voice_gain': 1.8, 'whisper': 'small.en', 'whisper_ok': ['20.', 'pajamas', '000', '400', 'firemaking', 'draft', 'anymore', '172', 'Marow', '81 %'], 'loud_at': {}, 'fps': 30, 'tail': 6.5, 'preset': 'fast', 'max_mb': 92, 'peak': 0.6, 'key': 'MAMMOTHS MAMMOTH HOUSES SKULLS HEAVY YEARS SOFA LICE DISGUSTING HAIR CLOTHES NEEDLE EYE WIND SIBERIA WINTER FAT BACON GERMANY BONES GREASE FACTORY TINS LEG LEGS SKIN MARROW NINE PANTRY REINDEER WORK UKRAINE HUNDRED THOUSAND HOODS LAYERS'.split(),
     'shorts': [{'id': 'part1', 'from': 43.62, 'to': 'C2-0.1', 'top': ['THEY BUILT HOUSES', 'OUT OF MAMMOTHS']}, {'id': 'part2', 'from': 'c3', 'to': 'C4-0.1', 'top': ['THE MOST DISGUSTING', 'CLOCK IN SCIENCE']}, {'id': 'part3', 'from': 'd5', 'to': 'C5-0.1', 'top': ['A CUPBOARD', 'FULL OF LEGS']}, {'id': 'part4', 'fit': 1, 'from': 18.5, 'to': 'a6-0.1', 'top': ['THE CAVE IS', 'ALREADY TAKEN']}, {'id': 'part5', 'fit': 1, 'from': 72.12, 'to': 'C3-0.1', 'top': ['THIS TRICK IS', '400,000 YEARS OLD']},
                {'id': 'part6', 'fit': 1, 'from': 158.32, 'to': 'd5-0.1', 'top': ['COMPLETELY STUFFED', 'STILL IN TROUBLE']}, {'id': 'part7', 'fit': 1, 'from': 'e1', 'to': 'f1-1.4', 'top': ['A 200,000 YEAR OLD', 'BUG-PROOF BED']}, {'id': 'part8', 'fit': 1, 'from': 'f5', 'to': 280.75, 'top': ['WHAT PEOPLE SAY', 'AROUND A FIRE']}]})
    json.dump(E, open('episode.json', 'w'), indent=1); json.dump(dict(sorted({}.items())) or CUES, open('cues.json', 'w'), indent=0)
    REF = '/home/user/Videos/work/tts/refs/bm_VOICE.wav'.replace('VOICE', os.environ.get('VOICE', 'fable'))
    J = [{'id': x[0], 'ref': REF, 'text': x[3] if len(x) > 3 else x[2], 'hear': x[2]} for x in L]
    for k in range(2): json.dump(J[k::2], open(f'/home/user/Videos/work/tts/cave{k}.json', 'w'))
    t = ' '.join(x[2] for x in L); print(len(L), 'lines', len(t.split()), 'words', len(t), 'chars')
